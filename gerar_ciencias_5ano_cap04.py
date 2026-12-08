# -*- coding: utf-8 -*-
import os
import subprocess
import sys

def main():
    dest = r"content/fundamental-1/5-ano/ciencias/cap-04-agua-consumo-reciclagem/ebooks/ef05ci04-ef05ci05-exercicios.md"
    tmp = "temp_draft.md"
    
    lines = [
        "---",
        'série: "5º Ano"',
        'disciplina: "Ciências"',
        'objeto_de_conhecimento: "Consumo consciente, sustentabilidade e reciclagem"',
        'ebook_fonte: "ef05ci04-ef05ci05.md"',
        'habilidades: "EF05CI04, EF05CI05"',
        'total_exercicios: 60',
        'distribuicao:',
        '  basico: 20',
        '  intermediario: 20',
        '  dificil: 20',
        "---",
        "",
        "# Exercícios — Usos da Água, Consumo Consciente e Reciclagem",
        "",
        "## Nível Básico (Questões 1-20)",
        ""
    ]
    
    # 20 Questões Básicas (q01-q20)
    basicas = [
        (
            "O modelo tradicional de produção que segue a lógica 'extrair recursos da natureza, fabricar produtos, consumir e descartar lixo' é denominado:",
            [
                "Economia linear.",
                "Economia circular regenerativa.",
                "Sustentabilidade ecológica pura.",
                "Compostagem biológica contínua.",
                "Logística reversa industrial."
            ],
            "A",
            "A economia linear opera no fluxo unidirecional de extração, manufatura, consumo e descarte imediato, gerando rápido esgotamento de recursos e acúmulo de rejeitos."
        ),
        (
            "Qual setor da atividade humana responde pelo maior consumo individual de água doce no Brasil e no mundo (cerca de 70% do total retirado)?",
            [
                "A agropecuária (irrigação de lavouras e dessedentação de animais).",
                "As residências urbanas para banho e lavagem de louça.",
                "As escolas e universidades públicas.",
                "As indústrias farmacêuticas de remédios.",
                "O comércio de shopping centers e lojas."
            ],
            "A",
            "A agricultura irrigada e as criações animais demandam aproximadamente 70% de toda a água doce captada na biosfera, sendo o setor de maior consumo hídrico planetário."
        ),
        (
            "O conceito ambiental de 'Água Virtual' refere-se ao volume de água doce que:",
            [
                "Existe apenas dentro de jogos de videogame e simulações de computador.",
                "É utilizado direta e indiretamente em todas as etapas de produção de um alimento ou mercadoria industrial.",
                "Evapora da boca das pessoas enquanto elas conversam pela internet.",
                "Cai em chuvas virtuais que não molham o solo.",
                "Foi destruído quimicamente e não existe mais no planeta Terra."
            ],
            "B",
            "Água virtual é a água 'oculta' incorporada no processo produtivo dos bens (ex.: a água gasta para plantar o algodão, tingir o tecido e costurar uma camiseta)."
        ),
        (
            "Na metodologia da Pegada Hídrica, a fração correspondente à água de chuva armazenada no solo e absorvida pelas plantas em lavouras de sequeiro é chamada de:",
            [
                "Pegada hídrica verde.",
                "Pegada hídrica azul.",
                "Pegada hídrica cinza.",
                "Pegada hídrica vermelha.",
                "Pegada hídrica salgada."
            ],
            "A",
            "A pegada hídrica verde quantifica o volume de água das precipitações pluviais que é retido no solo e consumido pela transpiração vegetal."
        ),
        (
            "Em relação ao descarte de resíduos urbanos, por que os chamados 'Lixões a Céu Aberto' são considerados crimes ambientais perigosos?",
            [
                "Porque o lixo acumulado sem proteção gera chorume que contamina o lençol freático, atrai animais transmissores de doenças e emite gás metano.",
                "Porque o lixo atrai extraterrestres que pousam nas cidades à noite.",
                "Porque o lixo queima espontaneamente em menos de dez segundos virando gelo.",
                "Porque os lixões são muito limpos e impedem a reciclagem industrial de latinhas.",
                "Apenas por razões estéticas de pintura das calçadas da cidade."
            ],
            "A",
            "Lixões não possuem impermeabilização, drenagem de gases nem tratamento de chorume, contaminando o solo, aquíferos e disseminando patógenos e vetores infecciosos."
        ),
        (
            "O chorume produzido pela decomposição de matéria orgânica no lixo é caracterizado por ser um líquido:",
            [
                "Transparente, potável e rico em vitaminas para beber.",
                "Escuro, de odor fétido e altamente tóxico, rico em poluentes e metais pesados.",
                "Azul brilhante que cura feridas da pele humana.",
                "Sólido e congelado a cem graus negativos.",
                "Gasoso que serve como combustível puro para carros elétricos."
            ],
            "B",
            "O chorume é um líquido perigoso e poluente originado da umidade natural e decomposição de restos orgânicos misturados a produtos descartados no lixo."
        ),
        (
            "Qual é a obra de engenharia sanitária projetada com mantas plásticas impermeabilizantes no solo, drenos de chorume tratado e captação de biogás para disposição segura de lixo?",
            [
                "Aterro sanitário.",
                "Lixão clandestino da mata.",
                "Bacia de decantação de petróleo.",
                "Cratera de mineração abandonada.",
                "Piscina pública desativada."
            ],
            "A",
            "O aterro sanitário é uma instalação de engenharia ambientalmente segura, dotada de geomembranas de PEAD, drenagem de chorume para tratamento e queima/aproveitamento do biogás."
        ),
        (
            "A hierarquia sustentável dos '5 Rs' estabelece que, antes de pensar em reciclar um material descartado, o cidadão consciente deve primeiramente:",
            [
                "Repensar suas reais necessidades de consumo e recusar produtos descartáveis desnecessários.",
                "Queimar todo o lixo no quintal de casa para economizar espaço.",
                "Comprar o dobro de mercadorias plásticas para ajudar as fábricas.",
                "Jogar os restos nos rios para que a correnteza leve embora.",
                "Enterrar pilhas e baterias no jardim da residência."
            ],
            "A",
            "A pirâmide dos 5 Rs prioriza a não geração de resíduos: Repensar o estilo de vida, Recusar descartáveis e Reduzir o volume de consumo antes de Reutilizar e Reciclar."
        ),
        (
            "Qual é a diferença fundamental entre as ações de 'Reutilizar' e 'Reciclar' um determinado objeto descartado?",
            [
                "Reutilizar é usar o objeto novamente sem alterar sua estrutura material; reciclar envolve um processo industrial de transformação físico-química da matéria-prima.",
                "Reutilizar e reciclar são palavras exatamente idênticas sem qualquer diferença técnica.",
                "Reutilizar é queimar o produto no fogo e reciclar é jogar na água do mar.",
                "Reciclar é usar um pote para guardar botões e reutilizar é fundir plástico na fábrica.",
                "Reutilizar serve apenas para papéis e reciclar serve exclusivamente para restos de comida."
            ],
            "A",
            "Reutilizar preserva a integridade física do objeto dando-lhe novo uso funcional; reciclar reprocessa industrialmente a matéria-prima em novos bens de consumo."
        ),
        (
            "Na padronização internacional das cores das lixeiras de coleta seletiva, a lixeira de cor AMARELA é destinada ao descarte de:",
            [
                "Metais (como latinhas de alumínio e pregos).",
                "Papéis secos e caixas de papelão.",
                "Plásticos descartáveis e garrafas PET.",
                "Vidros de garrafas e potes de conserva.",
                "Restos orgânicos de comida e cascas de frutas."
            ],
            "A",
            "Conforme a Resolução CONAMA nº 275/2001, a cor amarela é destinada à segregação de materiais metálicos (alumínio, ferro, aço)."
        ),
        (
            "O processo biológico controlado no qual bactérias e fungos transformam cascas de frutas, sobras de verduras e podas de jardim em adubo orgânico fértil é chamado de:",
            [
                "Compostagem.",
                "Polimerização plástica.",
                "Fusão nuclear caseira.",
                "Lixiviação ácida.",
                "Destilação fracionada."
            ],
            "A",
            "A compostagem é a reciclagem biológica da fração orgânica dos resíduos, transformando matéria putrescível em húmus rico em nutrientes agrícolas."
        ),
        (
            "A reciclagem de latinhas de alumínio no Brasil apresenta índices superiores a 98%. Em relação à extração primária a partir da bauxita, a reciclagem de alumínio economiza cerca de:",
            [
                "95% da energia elétrica necessária para produzir o metal virgem.",
                "Zero porcento, pois gasta exatamente a mesma quantidade de energia.",
                "Apenas 2% da energia elétrica do forno industrial.",
                "Toda a água de todos os oceanos do planeta Terra.",
                "Nenhuma energia, pois o alumínio derrete a frio sem eletricidade."
            ],
            "A",
            "A refusão da sucata de alumínio consome apenas 5% da colossal energia elétrica demandada pelo processo eletrolítico primário de redução da bauxita (economia de 95%)."
        ),
        (
            "Por que pilhas, baterias de celulares e lâmpadas fluorescentes jamais devem ser jogadas no lixo comum doméstico?",
            [
                "Porque contêm metais pesados tóxicos (como mercúrio, chumbo e cádmio) que contaminam o solo e a água e causam graves doenças no ser humano.",
                "Porque esses objetos explodem espontaneamente virando gás oxigênio puro.",
                "Porque o lixeiro pode usar a carga da pilha para carregar o caminhão de graça.",
                "Porque pilhas velhas se transformam em barras de chocolate no aterro.",
                "Porque esses materiais derretem os sacos plásticos de lixo em menos de um minuto."
            ],
            "A",
            "Pilhas e baterias contêm substâncias bioacumulativas e cancerígenas que exigem logística reversa e descontaminação em instalações especializadas."
        ),
        (
            "O sistema no qual fabricantes, importadores e comerciantes são legalmente obrigados a coletar de volta produtos e embalagens após o uso pelo consumidor é chamado de:",
            [
                "Logística reversa.",
                "Erosão acelerada.",
                "Consumo passivo compulsório.",
                "Descarte linear aleatório.",
                "Eutrofização sanitária."
            ],
            "A",
            "A logística reversa é um instrumento da Política Nacional de Resíduos Sólidos que viabiliza o retorno de produtos pós-consumo ao setor empresarial para reciclagem ou descarte seguro."
        ),
        (
            "Ao separar materiais para a coleta seletiva na escola, qual cuidado básico deve ser tomado com garrafas plásticas de iogurte e latinhas de refrigerante antes do descarte?",
            [
                "Passar um enxágue rápido com água de reuso para retirar o excesso de resíduos de alimento e evitar odores e proliferação de insetos.",
                "Encher as garrafas com terra de jardim para deixá-las mais pesadas.",
                "Pintar todas as embalagens com tinta azul para indicar que são recicláveis.",
                "Ferver as embalagens por cinco horas em óleo de cozinha quente.",
                "Não tomar nenhum cuidado, pois materiais recicláveis devem ser enviados com bastante comida estragada."
            ],
            "A",
            "A remoção de restos orgânicos com água de reuso impede a contaminação de outros recicláveis secos (como papel), evita vetores de doenças e garante dignidade aos trabalhadores de cooperativas."
        ),
        (
            "Por que uma caixa de papelão manchada de gordura de pizza não pode ser colocada na lixeira de reciclagem de papéis limpos?",
            [
                "Porque o óleo e a gordura não se misturam com a água nos tanques industriais de polpação, estragando o papel reciclado resultante.",
                "Porque a gordura atrai ímãs que rasgam as esteiras de reciclagem.",
                "Porque as caixas de pizza são feitas de metal ferromagnético disfarçado.",
                "Porque o calor da pizza queima as fibras do papelão tornando-o plástico.",
                "Porque a lei brasileira proíbe o descarte de papelão sob qualquer hipótese."
            ],
            "A",
            "A gordura contamina os banhos aquosos de desfibramento e polpação celulósica, impedindo a ligação de hidrogênio entre as fibras e inviabilizando a reciclagem daquele lote."
        ),
        (
            "O vidro é considerado um material ambientalmente nobre para embalagens recicláveis porque ele:",
            [
                "Pode ser 100% reciclado infinitas vezes sem perder suas propriedades de pureza e transparência.",
                "Desaparece na natureza por evaporação em menos de vinte minutos.",
                "Conduz eletricidade melhor do que os fios de cobre da rede pública.",
                "É um alimento nutritivo para peixes e tartarugas marinhas.",
                "Derrete sob a luz do sol sem precisar de fornos industriais."
            ],
            "A",
            "O vidro é composto por minerais inertes (sílica, calcário, barrilha) que podem ser fundidos e moldados em novas garrafas inúmeras vezes sem degradação molecular."
        ),
        (
            "Ao escovar os dentes, fechar a torneira enquanto se faz a escovação é uma medida de consumo consciente simples que economiza cerca de:",
            [
                "Mais de 10 litros de água tratada a cada escovação residencial.",
                "Apenas um mililitro de água ao longo de um mês inteiro.",
                "Nenhuma quantidade, pois torneiras abertas não gastam água.",
                "Cem mil litros de água por minuto de escovação caseira.",
                "A quantidade exata de água existente no Rio Amazonas."
            ],
            "A",
            "Uma torneira aberta despeja em média de 12 a 15 litros por minuto; mantê-la fechada durante a escovação economiza de 10 a 20 litros por turno."
        ),
        (
            "O biogás gerado pela decomposição do lixo orgânico confinado no interior dos aterros sanitários é composto predominantemente por:",
            [
                "Gás metano ($CH_4$) e dióxido de carbono ($CO_2$).",
                "Gás oxigênio puro e vapor de mercúrio metálico.",
                "Hélio gasoso medicinal e gás mostarda.",
                "Nitrogênio líquido congelado e ozônio puro.",
                "Vapor de água do mar destilada com açúcar."
            ],
            "A",
            "A metanogênese anaeróbia da matéria orgânica confinada produz biogás constituído por cerca de 50% a 60% de metano ($CH_4$) e 40% a 50% de gás carbônico ($CO_2$)."
        ),
        (
            "Quando um consumidor escolhe comprar uma fruta em feira livre a granel em vez de comprar a mesma fruta embalada em uma bandeja de isopor enrolada em plástico filme, ele está praticando o R de:",
            [
                "Recusar (e Reduzir) embalagens descartáveis e plásticos de uso único desnecessários.",
                "Reciclar o isopor em fornos nucleares caseiros.",
                "Reutilizar a bandeja para alimentar pássaros silvestres na calçada.",
                "Repensar como transformar plástico em combustível de avião.",
                "Rejeitar o consumo de frutas e verduras na alimentação diária."
            ],
            "A",
            "Recusar embalagens supérfluas de uso único (como bandejas de isopor e filmes plásticos) evita a geração de resíduos descartáveis na raiz do problema."
        )
    ]
    
    # 20 Questões Intermediárias (q21-q40)
    intermediarias = [
        (
            "Para produzir um único quilo de carne bovina comercializada em açougues, estudos globais de pegada hídrica apontam que são necessários cerca de 15.000 litros de água doce. Como se justifica um volume de água tão gigantesco para apenas um quilo de carne?",
            [
                "O gado consome uma fração mínima bebendo; o grosso do volume provém de toda a água consumida na irrigação dos grãos (soja e milho) e pastagens que alimentaram o boi ao longo de anos de vida.",
                "O boi bebe quinze mil litros de água de uma só vez antes de ser abatido.",
                "A carne é congelada dentro de piscinas de água doce mineral no frigorífico.",
                "A água evapora do corpo do animal transformando-se em fumaça na fazenda.",
                "Os veterinários injetam água nos ossos do gado para aumentar o peso nas balanças."
            ],
            "A",
            "Mais de 95% da pegada hídrica da carne bovina é água virtual consumida na produção da ração (grãos irrigados e forragem) necessária para manter o animal durante seu ciclo de crescimento."
        ),
        (
            "Uma indústria têxtil consome cerca de 10.000 litros de água para fabricar uma única calça jeans de algodão, incluindo a irrigação da lavoura de algodoeiro, a lavagem do fio e os banhos químicos de tingimento com índigo. Na metodologia da pegada hídrica, a água potável necessária para diluir os efluentes com corantes até níveis seguros nos rios corresponde à:",
            [
                "Pegada hídrica cinza.",
                "Pegada hídrica verde.",
                "Pegada hídrica azul.",
                "Pegada hídrica invisível.",
                "Pegada hídrica transparente."
            ],
            "A",
            "A pegada hídrica cinza é o indicador que mensura o volume de água limpa requerido para assimilar e diluir cargas poluidoras lançadas em corpos hídricos até atingir os padrões legais de qualidade."
        ),
        (
            "Em uma escola pública com 600 alunos, realizou-se uma auditoria gravimétrica nos resíduos sólidos e descobriu-se que 50% do peso do lixo era composto por restos orgânicos da cozinha (cascas de frutas, sobras de verduras). A escola implantou caixas de compostagem termofílica com minhocas californianas. Qual foi o benefício prático direto obtido pela comunidade escolar?",
            [
                "Eliminou o envio de centenas de quilos de lixo semanal para o aterro da cidade e produziu adubo orgânico fértil de alta qualidade para a horta escolar.",
                "A escola passou a vender energia nuclear para a rede elétrica da cidade.",
                "O pátio da escola foi transformado em um lixão a céu aberto com esgoto correndo nas salas.",
                "As crianças pararam de comer frutas e passaram a se alimentar de folhas de papelão.",
                "A compostagem consumiu todo o oxigênio da escola impedindo as aulas de educação física."
            ],
            "A",
            "A compostagem in loco desvia a fração orgânica dos aterros municipais, reduz custos de frete e emissão de metano e gera adubo natural sem químicos para a horta educativa."
        ),
        (
            "Em grandes aterros sanitários modernos no Brasil, o biogás metano gerado pela decomposição profunda dos resíduos orgânicos é captado por dutos e encaminhado a usinas termelétricas instaladas no próprio aterro. Essa tecnologia de valorização energética produz como vantagens:",
            [
                "A geração de eletricidade limpa a partir de um passivo ambiental e a queima do metano ($CH_4$), transformando-o em $CO_2$ com redução expressiva do impacto no aquecimento global.",
                "A transformação do lixo em petróleo cru que é vendido diretamente nos postos de gasolina da estrada.",
                "A eliminação da gravidade ao redor do aterro sanitário para facilitar a triagem manual.",
                "A destruição total de todos os plásticos do mundo através de magnetismo térmico.",
                "A produção de água salgada aquecida para abastecer indústrias farmacêuticas da região."
            ],
            "A",
            "A queima do metano em motogeradores aproveita o potencial calorífico do biogás para produzir energia elétrica e mitiga o efeito estufa, convertendo um gás de alto GWP ($CH_4$) em $CO_2$ e vapor d'água."
        ),
        (
            "A presença descontrolada de sacolas plásticas, garrafas PET e redes de pesca nos oceanos resulta na fragmentação desses polímeros pela luz solar ultravioleta e ondas marinhas, gerando os 'Microplásticos'. Qual é a grave ameaça ambiental provocada pelos microplásticos na cadeia alimentar aquática?",
            [
                "São ingeridos por peixes, moluscos e aves marinhas, causando obstrução intestinal, adsorvendo substâncias químicas tóxicas e bioacumulando venenos até os seres humanos que consomem frutos do mar.",
                "Os microplásticos alimentam as baleias fazendo-as crescer até o tamanho da Lua.",
                "As partículas plásticas congelam os oceanos transformando a água salgada em pedras de gelo doce.",
                "Os pedaços de plástico afundam e extinguem o calor do manto magmático do planeta Terra.",
                "Microplásticos transformam a água do mar em água mineral potável sem necessidade de tratamento."
            ],
            "A",
            "Microplásticos são engolidos por organismos marinhos que os confundem com plâncton, transferindo toxinas, pesticidas adsorvidos e desreguladores endócrinos ao longo de toda a teia trófica."
        ),
        (
            "Muitos aparelhos eletrônicos (como televisores, computadores e micro-ondas) continuam consumindo eletricidade mesmo quando desligados pelo controle remoto, mantendo luzes vermelhas ou relógios acesos no chamado modo 'Stand-by' (espera). Em termos de consumo consciente de energia elétrica, recomenda-se:",
            [
                "Desconectar os aparelhos da tomada ou utilizar filtros de linha com chave liga-desliga quando não estiverem em uso prolongado, reduzindo o consumo fantasma de energia.",
                "Deixar todos os televisores da casa ligados no volume máximo para gastar menos pilha.",
                "Mergulhar os aparelhos eletrônicos em bacias com água fria antes de dormir.",
                "Cobrir as luzes vermelhas dos aparelhos com fita isolante escura para que eles não gastem eletricidade.",
                "O modo stand-by não consome nenhuma energia elétrica, sendo um mito urbano sem base científica."
            ],
            "A",
            "O consumo em modo de espera (stand-by ou consumo vampiro) pode representar de 8% a 12% da conta residencial de luz; desligar da tomada economiza dinheiro e poupa água em reservatórios hidrelétricos."
        ),
        (
            "Por qual razão técnica os copos descartáveis de café fabricados em poliestireno expandido (isopor) e os canudos plásticos convencionais de polipropileno têm reciclabilidade economicamente quase nula na prática das cooperativas de catadores?",
            [
                "São materiais com baixíssimo peso e densidade associados a um volume gigantesco, tornando o custo do frete e triagem muito mais caro do que o valor irrisório da matéria-prima recuperada.",
                "O isopor e o canudo são feitos de chumbo tóxico que derrete as esteiras de reciclagem.",
                "Porque a lei brasileira manda queimar todos os canudos em praça pública.",
                "Porque o plástico de canudo atrai ímãs e quebra os trituradores industriais da fábrica.",
                "Os catadores não reciclam canudos porque eles são feitos de vidro temperado indestrutível."
            ],
            "A",
            "A viabilidade da reciclagem depende do valor por tonelada transportada. Itens ultraleves e volumosos como canudos e isopor ocupam caminhões inteiros com poucos quilos, gerando prejuízo logístico."
        ),
        (
            "Na indústria automobilística moderna, diversos componentes internos de veículos (como forros de portas, carpetes e painéis acústicos) passaram a ser fabricados com feltro derivado de garrafas PET pós-consumo recicladas. Essa solução de ecodesign constitui um exemplo de:",
            [
                "Economia circular e valorização de resíduos através da simbiose industrial entre o setor de embalagens e o setor automotivo.",
                "Desperdício de recursos públicos que enfraquece a estrutura mecânica dos veículos.",
                "Tentativa de fazer os carros flutuarem na água dos rios durante inundações urbanas.",
                "Economia linear clássica de consumo descartável acelerado.",
                "Prática perigosa proibida pelas leis sanitárias de trânsito em todo o mundo."
            ],
            "A",
            "Transformar embalagens plásticas descartadas em fibras técnicas automotivas fecha o ciclo do polímero, poupa petróleo virgem e retira milhões de garrafas dos aterros e rios."
        ),
        (
            "Um produtor de hortaliças substituiu seu antigo sistema de irrigação por aspersores aéreos de alta pressão por mangueiras de irrigação por gotejamento instaladas no solo sob cobertura morta de palha. Essa modernização tecnológica permitiu:",
            [
                "Reduzir o consumo de água doce em mais de 60%, entregando a gota diretamente na zona de raízes sem perdas por evaporação prematura provocada pelo sol e vento.",
                "Fazer as hortaliças crescerem de cabeça para baixo dentro da terra.",
                "Gastar o triplo de água para tentar esfriar as mangueiras de plástico pretas.",
                "Eliminar a necessidade de sementes e adubos na horta comunitária da fazenda.",
                "Transformar a alface em uma árvore gigante com madeira de reflorestamento."
            ],
            "A",
            "O gotejamento atinge eficiências de aplicação superiores a 90%, aplicando água em vazão controlada direto no colo radicular e minimizando a evaporação de lâminas superficiais."
        ),
        (
            "Em muitos condomínios residenciais modernos, os prédios contam com sistemas de captação e tratamento de 'Águas Cinzas' (provenientes de lavatórios, chuveiros e tanques de lavar roupa). Essa água tratada é reutilizada para:",
            [
                "Descarga de vasos sanitários, lavagem de pisos de garagens e irrigação de jardins externos condominiais.",
                "Preparo de alimentos, sopas e café na cozinha dos apartamentos.",
                "Abastecimento das mamadeiras de recém-nascidos sem ferver.",
                "Consumo como água mineral potável em copos descartáveis na portaria.",
                "Injeção em motores de automóveis para substituir a gasolina comum."
            ],
            "A",
            "Águas cinzas não possuem contaminação fecal grave; após tratamento físico-químico brando, são perfeitamente seguras para fins não potáveis nobres como descargas e limpeza geral."
        ),
        (
            "Em uma residência com quatro pessoas que tomam banhos de chuveiro elétrico de 15 minutos cada por dia, a família decide reduzir o tempo do banho para 5 minutos por pessoa. Além da imensa economia na conta de luz, o volume mensal de água potável poupado nessa casa gira em torno de:",
            [
                "Mais de 10.000 litros de água tratada por mês (cerca de dez caixas d'água padrão cheias).",
                "Apenas dez gotas de água ao longo de um ano hidrológico completo.",
                "Cem milhões de metros cúbicos de água dos rios da bacia.",
                "Nenhum litro de água, pois o chuveiro elétrico funciona com vento quente seco.",
                "Exatamente meio copo descartável de café por semana."
            ],
            "A",
            "Um chuveiro gasta em média 10 a 12 L/min. Reduzir 10 min por banho x 4 pessoas = 400 L/dia de economia. Em 30 dias, são 12.000 L poupados diretamente no hidrômetro."
        ),
        (
            "O fenômeno da 'Obsolescência Programada' praticado por muitas indústrias de bens de consumo consiste em:",
            [
                "Projetar intencionalmente produtos com vida útil curta ou peças difíceis de consertar, forçando o consumidor a descartar o produto antigo e comprar um modelo novo com frequência.",
                "Fabricar produtos eternos e indestrutíveis que duram duzentos anos sem manutenção.",
                "Distribuir eletrônicos gratuitos nas escolas para erradicar a pobreza digital.",
                "Obrigar as fábricas a recolherem todos os eletrodomésticos velhos para conserto grátis.",
                "Programar computadores para que eles se desliguem sozinhos quando a pessoa vai dormir."
            ],
            "A",
            "A obsolescência programada visa acelerar o ciclo de compras do modelo linear, induzindo a substituição precoce de bens funcionais e explodindo a geração de lixo eletroeletrônico tóxico."
        ),
        (
            "A reciclagem mecânica de garrafas plásticas do tipo PET (Politereftalato de Etileno) envolve etapas industriais sequenciais rigorosas. Qual é a sequência técnica correta realizada em uma recicladora de polímeros?",
            [
                "Triagem e separação por cor, remoção de tampas e rótulos, moagem em pequenos flocos (*flakes*), lavagem alcalina a quente, secagem e extrusão em pellets plásticos limpos.",
                "Queima das garrafas em fogueira aberta e recolhimento das cinzas para fabricar brinquedos de bebês.",
                "Mergulho das garrafas em ácido clorídrico concentrado até virarem água mineral com gás.",
                "Congelamento das garrafas no Polo Sul para que o plástico se transforme em madeira maciça.",
                "Pintura das garrafas com esmalte automotivo sem lavar para vender em supermercados."
            ],
            "A",
            "A cadeia de reciclagem de PET exige separação rigorosa de contaminantes, moagem, descontaminação em banhos tensoativos a quente e secagem antes da fusão em grânulos de resina recuperada."
        ),
        (
            "Em relação ao descarte correto de remédios vencidos ou em desuso, as diretrizes da Agência Nacional de Vigilância Sanitária (ANVISA) recomendam aos cidadãos:",
            [
                "Levar os medicamentos aos pontos de coleta em farmácias e postos de saúde, jamais descartando em pias, vasos sanitários ou no lixo comum.",
                "Jogar todos os comprimidos no vaso sanitário e dar descarga rápida para diluir na rede de esgoto.",
                "Enterrar os frascos de xarope no canteiro de flores do jardim da residência.",
                "Queimar os remédios velhos na churrasqueira da casa junto com o carvão.",
                "Guardar os remédios para dar aos animais de estimação quando ficarem idosos."
            ],
            "A",
            "Medicamentos descartados no esgoto não são removidos por ETAs convencionais, contaminando rios com antibióticos e hormônios que criam superbactérias e alteram peixes."
        ),
        (
            "Em feiras ecológicas e cooperativas de agroecologia, os produtores estimulam os consumidores a levarem suas próprias sacolas reutilizáveis de tecido (ecobags) e embalagens retornáveis. O impacto ambiental positivo dessa prática reside em:",
            [
                "Eliminar a extração de petróleo virgem para sacolas plásticas descartáveis de uso único que levariam séculos para se decompor e poluíriam a drenagem urbana.",
                "Aumentar o consumo de sacos plásticos na cidade para gerar empregos na indústria química.",
                "Tornar as compras mais pesadas para fortalecer a musculatura dos clientes da feira.",
                "Impedir que as frutas sejam lavadas com água potável antes de serem consumidas.",
                "Fazer com que os alimentos estraguem mais rápido dentro do saco de pano grosso."
            ],
            "A",
            "Uma única ecobag durável de algodão substitui centenas de sacolas plásticas de polietileno fóssil por ano, evitando lixo em bueiros, enchentes e contaminação costeira."
        ),
        (
            "Uma cervejaria optou por incentivar o consumo de garrafas de vidro retornáveis com sistema de caução em vez de garrafas descartáveis sem retorno. Em termos de sustentabilidade ambiental, o modelo retornável é superior porque:",
            [
                "A mesma garrafa de vidro é esterilizada e reutilizada dezenas de vezes antes de ser reciclada, poupando água, energia elétrica de fusão e extração de areia e minerais.",
                "A garrafa retornável derrete na mão do consumidor após o consumo da bebida sem deixar rastro.",
                "O vidro retornável consome o triplo de petróleo fóssil do que latas de alumínio descartáveis.",
                "A cervejaria utiliza o vidro para fabricar computadores de bordo de navios cargueiros.",
                "Garrafas retornáveis não precisam ser lavadas antes de receberem novo líquido na fábrica."
            ],
            "A",
            "O ciclo de logística reversa e higienização de garrafas retornáveis prolonga o ciclo de vida do produto por até 30 ciclos, consumindo muito menos energia do que refundir vidro novo a cada consumo."
        ),
        (
            "Em muitas cidades, as feiras livres de rua geram toneladas de sobras de verduras e frutas amassadas no final do dia que não foram vendidas aos clientes. O programa municipal 'Banco de Alimentos' atua nesse cenário para:",
            [
                "Resgatar alimentos em perfeito estado nutricional que seriam descartados por razões meramente estéticas e doá-los a creches, abrigos e cozinhas comunitárias.",
                "Queimar as frutas no asfalto da feira para que ninguém possa comer de graça.",
                "Jogar os legumes no rio mais próximo para alimentar peixes predadores da bacia.",
                "Multar os feirantes que não conseguirem vender 100% de seus produtos até o meio-dia.",
                "Transportar as sobras para lixões clandestinos no meio de reservas florestais."
            ],
            "A",
            "Bancos de alimentos atuam combatendo o desperdício alimentar crônico: recolhem itens nutricionalmente perfeitos fora de padrões estéticos comerciais e combatem a fome e a perda de pegada hídrica."
        ),
        (
            "O que é o processo industrial de 'Upcycling' (reutilização criativa ou valorização de resíduos) cada vez mais empregado no design e na moda sustentável?",
            [
                "Transformar resíduos, sobras de tecidos ou materiais que iriam para o lixo em produtos de maior valor agregado, melhor qualidade e nova funcionalidade ecológica.",
                "Destruir roupas velhas com fogo químico para fazer cinzas de calçadas de asfalto.",
                "Triturar tecidos finos para que eles se transformem em areia de praia artificial.",
                "Comprar roupas novas todos os dias e jogá-las no lixo comum sem usar.",
                "Um aplicativo de celular que vende sapatos virtuais que não existem fisicamente."
            ],
            "A",
            "Upcycling agrega valor e design a resíduos pré ou pós-consumo (ex.: transformar lonas de caminhão e cintos de segurança velhos em mochilas de alta durabilidade) sem passar pela degradação da reciclagem bruta."
        ),
        (
            "Em relação ao óleo de cozinha usado em frituras domésticas, por que ele JAMAIS deve ser derramado na pia da cozinha ou no ralo do esgoto?",
            [
                "O óleo derramado gruda nos canos da rede de esgoto provocando entupimentos monumentais e atinge os rios, onde 1 litro de óleo contamina até 25.000 litros de água formando uma camada que impede a entrada de oxigênio.",
                "O óleo de cozinha atrai tubarões brancos que sobem pelos canos da pia até o banheiro.",
                "O óleo limpa as paredes dos canos de esgoto deixando a água do rio pronta para beber.",
                "O óleo se transforma em sabão em pó instantaneamente sem precisar de soda cáustica.",
                "O óleo de fritura evapora nos canos e faz a casa pegar fogo através do encanamento."
            ],
            "A",
            "O óleo vegetal insolúvel adere às redes de esgoto formando 'bolas de gordura' (fatbergs) e, nos rios, forma uma película superficial impermeável aos gases, asfixiando peixes e inviabilizando ETAs."
        ),
        (
            "Qual destinação ecologicamente correta e sustentável a população deve dar ao óleo vegetal de cozinha usado após o preparo de alimentos?",
            [
                "Armazenar o óleo frio em garrafas PET transparentes e entregá-lo em pontos de coleta para a fabricação de sabão biodegradável ou biocombustível (biodiesel).",
                "Despejar o óleo quente na terra do vaso de plantas para matar as raízes.",
                "Jogar a garrafa de óleo no vaso sanitário com três descargas consecutivas rápidas.",
                "Passar o óleo nos pneus do carro para deixá-los brilhando no sol da tarde.",
                "Queimar a garrafa com o óleo dentro no quintal da casa em dias secos de inverno."
            ],
            "A",
            "O óleo usado segregado em garrafas limpas é matéria-prima valiosa para a indústria de sabões, tintas e produção de biodiesel sustentável, gerando emprego e renda e protegendo os mananciais."
        )
    ]
    
    # 20 Questões Difíceis (q41-q60)
    dificeis = [
        (
            "Uma grande indústria de sucos cítricos instalada no estado de São Paulo produz anualmente 50 milhões de litros de suco de laranja concentrado para exportação. A equipe de engenharia ambiental realizou a Avaliação de Ciclo de Vida (ACV) e a auditoria de Pegada Hídrica de todo o sistema produtivo, apurando que cada litro de suco embalado consome 850 litros de água doce em sua cadeia (90% na irrigação dos pomares e controle fitossanitário, 8% nos processos industriais de pasteurização e lavagem e 2% na diluição dos efluentes na ETE industrial). O comitê de sustentabilidade precisa propor metas para reduzir a pegada hídrica total da empresa. Qual conjunto de intervenções agronômicas e industriais ataca prioritariamente os maiores gargalos do ciclo hídrico?",
            [
                "Substituição da irrigação por aspersão convencional por gotejamento subterrâneo acoplado a sensores de umidade no solo nos pomares, associada à recirculação interna de águas de condensadores e reuso de efluentes tratados para lavagem na fábrica.",
                "Proibir os funcionários da fábrica de beberem água durante o expediente de trabalho para economizar recursos.",
                "Adicionar açúcar industrial ao suco para que a laranja não precise de água da chuva nas árvores.",
                "Transferir toda a plantação de laranja para o deserto do Saara onde não há risco de chuvas excessivas.",
                "Lançar os efluentes industriais com casca de laranja diretamente nos rios vizinhos sem passar pela ETE."
            ],
            "A",
            "Mapeamento gravimétrico dos componentes da pegada hídrica: A agricultura irrigada dos pomares representa a esmagadora maioria do consumo hídrico absoluto (90% de 850 L = 765 L/L de suco, englobando as frações verde e azul). Focar unicamente em reduções no escritório fabril produz efeitos percentuais marginais e inexpressivos no balanço global.",
            "Tecnologias de precisão no campo e simbiose em circuito fechado: A conversão para gotejamento por sonda piezométrica reduz a lâmina de irrigação em até 40% (poupando centenas de litros por litro de suco produzido). No ambiente fabril, a recuperação de vapores condensados da concentração do suco gera água destilada de processo (água de fonte interna), zerando a captação em poços para caldeiras e fechando o circuito hídrico com máxima eficiência termodinâmica."
        ),
        (
            "Em um aterro sanitário metropolitano de grande porte que recebe diariamente 4.000 toneladas de resíduos sólidos urbanos, a matéria orgânica confinada sob camadas impermeabilizadas de argila e mantas sintéticas de PEAD sofre digestão anaeróbia contínua ao longo de décadas. A vazão volumétrica de biogás drenada pelos poços verticais atinge 12.000 metros cúbicos normais por hora ($Nm^3/h$), com concentração volumétrica de 55% de gás metano ($CH_4$). A empresa concessionária decide construir uma usina termelétrica a biogás no local. Sob a termodinâmica da combustão e a mitigação climática, determine os benefícios energéticos e ambientais dessa conversão.",
            [
                "A queima do metano em motogeradores aproveita o alto poder calorífico do $CH_4$ para gerar cerca de 25 MW de energia elétrica renovável contínua e converte um gás com potencial de aquecimento global 28 vezes superior ao do $CO_2$ em emissões muito menos danosas de dióxido de carbono e vapor de água.",
                "A usina queima o lixo em fornos a céu aberto sem filtro liberando fumaça com mercúrio e cinzas tóxicas sobre as casas.",
                "O metano captado é engarrafado em balões de festa infantis para flutuar nos parques da cidade sem queima.",
                "A queima do metano transforma a usina termelétrica em um refrigerador que resfria a Terra até -50 graus Celsius.",
                "A conversão não gera nenhum megawatt de energia porque o biogás de lixo não possui energia química combustível."
            ],
            "A",
            "Poder calorífico e conversão eletromecânica do biogás: O metano puro possui poder calorífico inferior (PCI) de cerca de $35{,}8 \text{ MJ/m}^3$. Com teor de 55% de $CH_4$, o biogás de aterro apresenta PCI em torno de $20 \text{ MJ/Nm}^3$. A vazão contínua de 12.000 $Nm^3/h$ entrega uma potência térmica instalada colossal que, operando em motogeradores de combustão interna com rendimento elétrico de 38% a 42%, converte-se estavelmente em mais de 25 MW de potência elétrica firme na rede.",
            "Mitigação do Potencial de Aquecimento Global (GWP) e Créditos de Carbono: O metano fóssil e biogênico atmosférico possui um GWP 28 vezes maior que o $CO_2$ no horizonte de 100 anos (e mais de 80 vezes em 20 anos) devido à sua forte absorção na janela espectral infravermelha. A reação estequiométrica de oxidação térmica ($CH_4 + 2O_2 \to CO_2 + 2H_2O$) neutraliza o metano bruto que escaparia por fendas fugitivas, abatendo milhões de toneladas equivalentes de $CO_2$ por ano e gerando créditos de descarbonização (CBIOs) no mercado ambiental."
        ),
        (
            "Em uma grande rede de supermercados, a diretoria de sustentabilidade realizou um estudo comparativo da pegada de carbono e de resíduos entre três modelos de comercialização de bebidas: Modelo A (Garrafas plásticas descartáveis de PET de 2 litros); Modelo B (Latas de alumínio de 350 mL com logística reversa nacional acima de 98%); Modelo C (Garrafas de vidro retornáveis de 1 litro com ciclo médio de 25 reutilizações em um raio logístico de 100 km). Qual é a conclusão técnico-científica sobre a hierarquia ambiental desses modelos considerando o ciclo de vida completo?",
            [
                "O Modelo C (vidro retornável em curta distância) apresenta o menor impacto ambiental e pegada de carbono absoluta, pois a reutilização mecânica consecutiva dilui a energia de fabricação original por 25 vezes, superando modelos que exigem refusão industrial ou geram descarte.",
                "O Modelo A (PET descartável) é o mais ecológico de todos porque plásticos descartáveis alimentam os peixes dos rios.",
                "O Modelo B (alumínio) é o pior de todos porque a reciclagem de latas consome mais energia que usinas siderúrgicas de aço.",
                "Todos os três modelos possuem rigorosamente o mesmo impacto ecológico e consumo de água em qualquer distância.",
                "O vidro retornável é proibido pela legislação ambiental porque garrafas lavadas transmitem vírus de computador."
            ],
            "A",
            "Avaliação de Ciclo de Vida (ACV) e diluição da energia cinza de manufatura: Embora o vidro seja um material pesado que consome energia térmica considerável na sua fusão primária inicial (cerca de 1.500 °C), quando operado em circuito fechado regional (logística de distribuição curta de até 100 a 150 km), cada ciclo de lavagem e envase consome frações insignificantes de água e eletricidade comparadas à fabricação de uma nova embalagem.",
            "Comparação com reciclagem e descarte fóssil: O PET descartável (Modelo A), mesmo quando reciclado, degrada o comprimento das cadeias poliméricas (downcycling térmico) e possui taxa de descarte inadequado elevada que polui ecossistemas aquáticos. O alumínio (Modelo B) tem excelente ciclo de reciclagem, mas a fusão exige calor intensivo. Portanto, o vidro retornável (Modelo C) consolida-se como o ápice da economia circular, pois o insumo mantém 100% de sua utilidade primária por dezenas de ciclos sem transição de fase industrial."
        ),
        (
            "Um antigo lixão municipal desativado no início dos anos 2000, onde mais de 500.000 toneladas de lixo foram despejadas diretamente sobre o solo sem impermeabilização por três décadas, apresenta vazamento de chorume subterrâneo que alcançou o lençol freático e caminha em direção ao rio de abastecimento público da cidade. A equipe de remediação ambiental foi contratada pela justiça para estancar o dano ecológico. Qual é a estratégia de remediação hidrogeológica e contenção do passivo ambiental tecnicamente adequada?",
            [
                "Implantação de uma cortina estanque de contenção de estacas-prancha ou trincheira drenante impermeabilizada a jusante, bombeamento do chorume subterrâneo por poços de extração (*Pump and Treat*) com tratamento físico-químico na superfície e selamento do topo com argila e geomembrana de PEAD para estancar a infiltração de novas chuvas.",
                "Inundação de todo o lixão com gasolina e fogo para queimar os compostos químicos subterrâneos de uma só vez.",
                "Plantação de árvores de eucalipto sobre o lixo sem nenhuma cerca para que as raízes bebam todo o chorume tóxico.",
                "Cobrir o lixão com areia fina de praia e fingir que o problema nunca existiu perante os fiscais ambientais.",
                "Dinamitar todo o maciço do lixão com explosivos para espalhar os resíduos no ar e acelerar a evaporação dos venenos."
            ],
            "A",
            "Diagnóstico hidrogeológico da pluma de contaminação: Em lixões antigos sem liners de fundo, o chorume percola gravitacionalmente pelos macroporos do solo não consolidado até a zona saturada, formando uma pluma subterrânea densa e anóxica rica em amônia, cloretos, hidrocarbonetos aromáticos e metais pesados que migra pelo gradiente hidráulico.",
            "Tecnologia integrada de contenção e tratamento (Pump and Treat): A remediação exige isolamento multifatorial: 1) Construção de barreiras físicas subterrâneas de baixa condutividade hidráulica (paredes diafragma de bentonita-cimento ou cortinas de estacas) para barrar a progressão da pluma em direção ao rio; 2) Instalação de baterias de poços de rebaixamento e bombeamento contínuo para criar um cone de depressão que sugue a água contaminada para uma estação de tratamento avançado (oxidação por reagente de Fenton, osmose reversa e lagoas aeradas); 3) Capeamento impermeabilizante superior de topo (*capping*) com camadas de solo compactado, manta de PEAD e drenagem pluvial eficiente, eliminando a entrada de água de chuva que gera novo chorume."
        ),
        (
            "A gestão sustentável de Resíduos de Equipamentos Eletroeletrônicos (REEE — lixo eletrônico, como placas de circuitos de computadores, celulares e servidores descartados) representa um dos maiores desafios da logística reversa moderna. Uma tonelada de placas-mãe de computador velhas pode conter até 250 gramas de ouro, 1 quilo de prata e mais de 100 quilos de cobre de altíssima pureza, teores dezenas de vezes superiores aos encontrados nas melhores minas naturais de minério bruto da Terra. A essa exploração sustentável de metais nobres a partir de resíduos tecnológicos dá-se o nome de:",
            [
                "Mineração urbana (ou mineração secundária de resíduos tecnológicos).",
                "Erosão fóssil de componentes cibernéticos.",
                "Obsolescência natural de materiais magmáticos.",
                "Lixiviação predatória de rios artificiais.",
                "Digestão bacteriana de fios de cobre em aterros."
            ],
            "A",
            "Conceito de mineração urbana (*Urban Mining*): Consiste no resgate e recuperação de metais preciosos (ouro, prata, paládio), metais básicos (cobre, alumínio, estanho) e terras raras presentes no estoque de bens duráveis e equipamentos eletroeletrônicos pós-consumo descartados nas cidades.",
            "Vantagens ecológicas e energéticas sobre a mineração convencional: A extração de 200 g de ouro primário na natureza exige a dinamitação e moagem de dezenas de toneladas de rocha maciça, desmatamento de grandes áreas e consumo massivo de água e cianeto tóxico. Em contraste, a rota hidrometalúrgica e pirometalúrgica de recuperação a partir de sucata eletrônica gasta uma fração ínfima de energia, evita a emissão de poluentes de mineração pesada e impede que chumbo, cádmio e retardantes de chama bromados contaminem o meio ambiente."
        ),
        (
            "A Lei Federal nº 9.433/1997 (Política Nacional de Recursos Hídricos — a 'Lei das Águas') estabeleceu que 'a água é um bem de domínio público e um recurso natural limitado, dotado de valor econômico'. Com base nesse fundamento, instituiu-se o instrumento econômico da 'Cobrança pelo Uso dos Recursos Hídricos' para captações industriais, agropecuárias e de saneamento em rios de domínio da União. Qual é a finalidade precípua desse instrumento de gestão ambiental?",
            [
                "Reconhecer a água como bem econômico finito para incentivar o uso racional, penalizar o desperdício e arrecadar recursos financeiros que são compulsoriamente reinvestidos em projetos de saneamento e recuperação da própria bacia hidrográfica.",
                "Privatizar as águas de todos os rios brasileiros para que apenas pessoas ricas possam beber água potável.",
                "Proibir as indústrias de produzirem remédios e alimentos em território nacional.",
                "Cobrar impostos para construir campos de golfe para autoridades públicas no sertão.",
                "Eliminar todas as leis de proteção ambiental do Código Florestal Brasileiro."
            ],
            "A",
            "Princípio do Usuário-Pagador e do Poluidor-Pagador: Historicamente, a água era percebida como um insumo gratuito e infinito, estimulando desperdícios monumentais em canais de irrigação abertos e lavagens industriais predatórias que degradavam os mananciais vizinhos.",
            "Mecanismo de incentivo à eficiência e sustentabilidade de bacia: A cobrança pelo volume de captação e pela carga de DBO/poluição lançada introduz um sinal econômico na contabilidade das empresas, tornando mais barato investir em reuso de água e tratamento terciário do que pagar pela água bruta retirada. Além disso, 100% da arrecadação é vinculada por lei ao Plano de Recursos Hídricos da própria bacia (comitês de bacia), financiando a recuperação de matas ciliares, saneamento rural e monitoramento hidrológico."
        ),
        (
            "Em uma grande siderúrgica que opera altos-fornos integrados a carvão mineral para produção de aço bruto a partir do minério de ferro (rota primária) e fornos elétricos a arco alimentados com 100% de sucata ferrosa reciclada (rota secundária), engenheiros compararam as emissões de gases de efeito estufa e o consumo de energia de ambas as rotas. A reciclagem de 1.000 toneladas de sucata de aço em forno elétrico reduz as emissões de $CO_2$ em aproximadamente 58% e o consumo de energia em mais de 70% comparada à redução primária de minério. Qual é a razão química para essa superioridade termodinâmica da reciclagem do aço?",
            [
                "Na sucata de aço reciclada, o ferro já se encontra em seu estado metálico elementar reduzido ($Fe^0$), dispensando a colossal quantidade de energia endotérmica e de carbono necessária para romper as ligações químicas com o oxigênio presentes nos óxidos de ferro do minério ($Fe_2O_3$).",
                "A sucata de aço queima sem calor porque o ferro reciclado é um líquido inflamável a frio.",
                "O minério de ferro primário não possui átomos de ferro, sendo constituído inteiramente por plástico fóssil.",
                "O forno elétrico funciona sem gastar nenhuma forma de energia elétrica através de magnetismo lunar.",
                "A reciclagem de aço destrói a massa atômica do metal fazendo com que o ferro se transforme em gás hélio."
            ],
            "A",
            "Termodinâmica química da redução de minério: No minério de ferro (hematita $Fe_2O_3$), o ferro encontra-se no estado oxidado com elétrons fortemente ligados ao oxigênio. Para convertê-lo em ferro metálico no alto-forno, consome-se carvão fóssil (coque) em reações carbomóxidas e de redução fortemente energéticas ($Fe_2O_3 + 3CO \to 2Fe + 3CO_2$), emitindo quase 2 toneladas de $CO_2$ por tonelada de aço produzido.",
            "Cinética de refusão direta da sucata metálica: A sucata ferrosa pós-consumo já contém o retículo cristalino metálico estável ($Fe^0$). O forno elétrico a arco necessita unicamente fornecer calor sensível e latente de fusão (cerca de 1.538 °C) para fundir a liga sem necessidade de redutores carbonosos maciços, reduzindo drasticamente o consumo energético global e as emissões de carbono fóssil da siderurgia."
        ),
        (
            "O conceito avançado de 'Ecodesign' e a filosofia regenerativa 'Cradle to Cradle' (do berço ao berço) propõem uma ruptura radical com o modelo de reciclagem convencional (que muitas vezes é mero *downcycling*). No design Cradle to Cradle, como os bens industriais devem ser concebidos pelos engenheiros e projetistas desde a prancheta de desenho?",
            [
                "Os produtos devem ser projetados para fácil desmontagem mecânica com componentes segregados em dois metabolismos puros: biológico (materiais 100% biodegradáveis e compostáveis que retornam ao solo como nutrientes) e técnico (polímeros e ligas puras recicladas infinitamente em ciclo fechado sem perda de qualidade).",
                "Os produtos devem ser colados com resinas químicas irreversíveis para que nunca mais possam ser consertados nem desmontados.",
                "Os designers devem utilizar o máximo possível de substâncias tóxicas radioativas para que as peças durem para sempre.",
                "Os bens devem ser feitos inteiramente de papel sulfite fino para que derretam com o primeiro banho de chuva.",
                "O design regenerativo propõe a destruição imediata de todas as fábricas e a abolição da tecnologia humana."
            ],
            "A",
            "Limitações do modelo linear e do downcycling tradicional: No design industrial clássico, produtos complexos (como tênis, eletrônicos e embalagens multicamadas) misturam plásticos, colas sintéticas e metais vulcanizados em compósitos inseparáveis. Ao final do uso, o descarte é inevitável ou o material sofre degradação em produtos de qualidade inferior (*downcycling*).",
            "Princípios do metabolismo biológico e técnico no C2C: A arquitetura Cradle to Cradle concebe o produto como uma composição modular reversível. Elementos consumíveis que entram em contato com o meio ambiente são confeccionados em polímeros naturais atóxicos que nutrem o solo pós-consumo. Componentes estruturais duráveis utilizam plásticos de alta pureza e metais padronizados fixados por encaixes sem colas, permitindo que a própria indústria recupere as matérias-primas e as reinvista na fabricação de novos bens topo de linha sem contaminação cruzada."
        ),
        (
            "Em processos industriais modernos de reciclagem de papel e papelão ondulado, a massa celulósica pós-consumo passa por operações mecânicas repetidas de desfibramento aquoso, refino e prensagem. Contudo, os engenheiros de papel sabem que uma mesma fibra de celulose natural não pode ser reciclada indefinidamente. Qual é o limite físico-estrutural das fibras vegetais no ciclo de reciclagem de papel?",
            [
                "A cada ciclo de reciclagem mecânica, as fibras de celulose sofrem quebra e encurtamento físico e perda de flexibilidade (fenômeno de cornificação), exigindo a adição contínua de frações de pasta virgem após 5 a 7 ciclos para manter a resistência do papel.",
                "As fibras de celulose se transformam em plástico derretido após serem molhadas com água doce.",
                "O papel só pode ser reciclado exatamente uma única vez porque a tinta de jornal apaga as moléculas de celulose.",
                "A fibra de papel nunca se desgasta, podendo ser reciclada milhões de vezes sem qualquer perda de qualidade.",
                "O papel reciclado atrai radiação nuclear natural tornando as caixas de papelão inflamáveis a frio."
            ],
            "A",
            "Morfologia das fibras celulósicas e ligações interfibrilares: A resistência do papel decorre das ligações de hidrogênio que unem a microfibrilas de celulose vizinhas durante a secagem e prensagem da folha.",
            "Efeito de cornificação (*hornification*) e limites reológicos: Durante os ciclos consecutivos de molhagem, secagem em cilindros quentes e refino mecânico, as paredes celulares das fibras perdem água irreversivelmente e sofrem colapso interno e encurtamento mecânico. As fibras tornam-se rígidas, curtas e frágeis, perdendo a capacidade de entrelaçamento mecânico e a resistência ao rasgo e à tração após cerca de 5 a 7 ciclos. Por essa razão, as papeleiras misturam frações de celulose virgem fresca de eucalipto ou pinus na polpa de aparas para garantir as especificações de resistência exigidas pelo mercado."
        ),
        (
            "Em uma grande cidade que sofre com crises frequentes de escassez hídrica e enchentes sazonais, o governo municipal instituiu um Plano Diretor de Águas Urbanas baseado no conceito de 'Cidades-Esponja' (*Sponge Cities*). O plano determinou a substituição gradual de canais de concreto fechados por parques lineares aluviais com bacias de biorretenção, telhados verdes obrigatórios em edifícios acima de quatro andares e pavimentos permeáveis em estacionamentos públicos. Sob o ponto de vista da drenagem sustentável e resiliência climática, qual é o princípio físico dessa infraestrutura verde?",
            [
                "Restabelecer a capacidade natural de retenção, infiltração e purificação da água da chuva na fonte, desacelerando o escoamento superficial, amortecendo picos de inundações catastróficas e recarregando os aquíferos subterrâneos urbanos.",
                "A infraestrutura verde serve apenas para esconder canos de esgoto com flores coloridas sem qualquer função de engenharia.",
                "As cidades-esponja absorvem tanta água que fazem os prédios afundarem no magma do centro da Terra.",
                "O objetivo é evitar que a água da chuva toque as ruas para forçar a população a comprar água engarrafada.",
                "A técnica visa sugar a água das nuvens usando ventiladores gigantes instalados nos telhados verdes."
            ],
            "A",
            "Mecanismos de falha da drenagem urbana cinza convencional: O modelo higienista tradicional de engenharia sanitária foca em 'expulsar a água da cidade o mais rápido possível' por meio de canalizações de concreto e galerias lisas. Esse arranjo elimina a infiltração, superaquece o ambiente urbano e transfere vazões monstruosas para os bairros baixos em minutos, gerando inundações devastadoras.",
            "Sistemas de Drenagem Sustentável (SUDs) em Cidades-Esponja: As Soluções Baseadas na Natureza tratam a água pluvial como um recurso e não como um refugo perigoso. Telhados verdes absorvem até 70% da chuva na cobertura por evapotranspiração foliar; jardins de chuva e valas vegetadas desaceleram a enxurrada superficial por atrito biológico, retêm poluentes particulados e óleos por biofiltração nos horizontes de solo e recarregam o lençol freático, resfriando o microclima urbano e garantindo resiliência contra tempestades extremas decorrentes das mudanças climáticas."
        ),
        (
            "Em uma feira internacional de química sustentável, uma startup apresentou embalagens plásticas transparentes para alimentos desenvolvidas a partir de PLA (Ácido Polilático), um bioplástico derivado da fermentação do amido de milho e cana-de-açúcar. O fabricante declara que a embalagem é '100% Biodegradável e Compostável'. Um auditor ambiental independente alertou, contudo, que essas embalagens não devem ser descartadas em composteiras domésticas de jardim nem misturadas na lixeira comum de garrafas PET. Explique o fundamento técnico dessa advertência.",
            [
                "O PLA exige condições termofílicas industriais controladas de alta temperatura (acima de 58 °C) e umidade constante em usinas de compostagem industrial para se decompor em 90 dias, e sua mistura com PET convencional contamina e inviabiliza a reciclagem mecânica do plástico fóssil.",
                "O PLA é um veneno atômico que mata todas as plantas do jardim se entrar em contato com terra adubada.",
                "A advertência é falsa porque qualquer bioplástico derrete na água fria da pia em menos de dois segundos.",
                "O ácido polilático se transforma em vidro temperado quando exposto ao oxigênio do ar ambiente doméstico.",
                "O material foi proibido porque os animais silvestres comem as embalagens e se transformam em robôs industriais."
            ],
            "A",
            "Diferença entre compostagem doméstica e usina industrial de compostagem: O PLA possui ligações éster que requerem hidrólise térmica acelerada. Em composteiras caseiras (com temperaturas brandas de 20 a 35 °C), o PLA se comporta quase como um plástico convencional, levando anos para fragmentar-se e gerando frustração nos usuários.",
            "Incompatibilidade termomecânica na reciclagem de plásticos convencionais: O PLA possui ponto de fusão significativamente inferior ao do PET (~150 °C contra ~250 °C). Se uma única garrafa de PLA for triturada e misturada a um lote de flakes de PET em uma recicladora mecânica, o PLA queima e carboniza no interior da extrusora, liberando ácidos que degradam a viscosidade intrínseca do lote inteiro e transformam a resina recuperada em um material quebradiço e inutilizável."
        ),
        (
            "Em programas de controle e combate a perdas em sistemas públicos de distribuição de água potável no Brasil, engenheiros de saneamento estimam que em média 38% a 40% de toda a água tratada nas estações de tratamento se perde antes de chegar às torneiras dos consumidores. Essas perdas dividem-se em 'Perdas Reais' (físicas) e 'Perdas Aparentes' (comerciais). Como a redução técnica das perdas reais protege os mananciais das bacias hidrográficas?",
            [
                "As perdas reais correspondem a vazamentos visíveis e invisíveis na tubulação enterrada sob pressão; ao estancar esses vazamentos por gestão de pressão e troca de canos velhos, a companhia capta muito menos água bruta dos rios e represas, garantindo a vazão ecológica dos ecossistemas.",
                "As perdas reais ocorrem porque os peixes do rio bebem a água limpa de dentro dos canos enterrados da rua.",
                "A redução de vazamentos aumenta a quantidade de água no mar provocando ressacas marinhas nas praias.",
                "A água que vaza dos canos é água doce que evapora e se transforma em ouro puro no asfalto da cidade.",
                "A troca de tubulações velhas não tem qualquer impacto sobre rios ou represas de abastecimento da cidade."
            ],
            "A",
            "Tipologia de perdas em redes de abastecimento: As perdas aparentes decorrem de hidrômetros descalibrados, erros de cadastro e fraudes (água consumida sem faturamento). As perdas reais representam vazamentos físicos contínuos em adutoras, redes de distribuição e ramais prediais devido a pressões operacionais excessivas e tubulações antigas corroídas.",
            "Benefício ecológico e eficiência de bombeamento: No Brasil, perdem-se diariamente bilhões de litros de água que já foram captados, coagulados, clorados e bombeados com imenso gasto de energia elétrica e produtos químicos. Ao instalar válvulas redutoras de pressão (VRPs) inteligentes e telemetria acústica para conserto de vazamentos subterrâneos, a concessionária reduz a demanda de captação a montante, poupando mananciais estressados e mantendo vazão ecológica abundante para a ictiofauna durante períodos de seca severa."
        ),
        (
            "Em processos modernos de 'Logística Reversa Compartilhada' de embalagens pós-consumo, empresas utilizam o sistema de 'Créditos de Reciclagem' homologados por notas fiscais eletrônicas de venda de materiais por cooperativas de catadores. Uma empresa de cosméticos que colocou 100 toneladas de embalagens plásticas no mercado adquire certificados de comprovação de que 100 toneladas de plástico equivalente foram efetivamente triadas e vendidas para indústrias recicladoras pela cooperativa parceira. Qual é a relevância desse modelo de responsabilidade estendida?",
            [
                "Remunera e valoriza financeiramente o serviço ambiental prestado pelos catadores cooperados, garante a rastreabilidade do retorno de materiais à cadeia produtiva e assegura o cumprimento legal da Política Nacional de Resíduos Sólidos com transparência.",
                "O modelo permite que a empresa jogue todo o seu lixo tóxico nos rios da cidade sem pagar multas ambientais.",
                "Os certificados de reciclagem são papéis falsificados que servem apenas para enganar os consumidores no mercado.",
                "A cooperativa de catadores é obrigada a comprar caminhões elétricos para doar às fábricas de cosméticos.",
                "O sistema foi criado para proibir as pessoas de utilizarem cremes e xampus higiênicos em suas casas."
            ],
            "A",
            "Princípio da Responsabilidade Compartilhada pelo Ciclo de Vida: A Lei nº 12.305/2010 estabelece que fabricantes, distribuidores, comerciantes e consumidores compartilham a responsabilidade pela destinação final ambientalmente adequada das embalagens pós-consumo.",
            "Rastreabilidade e justiça socioprodutiva via Certificados de Reciclagem: A emissão de créditos lastreados em notas fiscais de venda de sucatas a recicladores homologados fecha o elo econômico da cadeia. A indústria poluidora transfere recursos financeiros complementares diretos para as cooperativas de catadores (agentes ambientais históricos de baixa renda), remunerando o serviço de desvio de aterros e fornecendo incentivo financeiro para que a infraestrutura de reciclagem cresça com rastreabilidade auditável por órgãos ambientais."
        ),
        (
            "Em uma indústria automobilística com meta de 'Aterro Zero' (*Zero Waste to Landfill*), 100% dos resíduos gerados na fábrica são segregados na fonte e direcionados para reciclagem, compostagem ou coprocessamento em fornos de clínquer de cimento, de modo que nenhum quilo de refugo seja enviado para aterros sanitários. O que é o coprocessamento em fornos de cimento e qual é sua função na gestão de resíduos não recicláveis?",
            [
                "É a queima térmica de resíduos industriais perigosos e não recicláveis (como borras de tintas, graxas e panos oleosos) a mais de 1.450 °C em fornos de fabricação de cimento, onde a cinza mineral do resíduo é incorporada quimicamente à matéria-prima do clínquer e o poder calorífico substitui o coque fóssil.",
                "É a mistura de lixo comum com água do mar para fabricar concreto de baixa resistência mecânica.",
                "O coprocessamento consiste em enterrar os tambores de óleo usado no chão da fábrica de automóveis.",
                "A técnica visa triturar o cimento da parede da fábrica para transformar em farinha de trigo para pães.",
                "O processo queima resíduos a frio gerando cubos de gelo atômico de alta pureza energética."
            ],
            "A",
            "Termodinâmica e destruição térmica em fornos de clínquer: Os fornos rotativos de cimento operam em temperaturas operacionais extremas (chama a mais de 1.800 °C e material a 1.450 °C), com atmosfera oxidante e tempo de residência longo de gases (mais de 4 segundos). Essas condições severas desintegram completamente moléculas orgânicas complexas, dioxinas e furanos sem gerar cinzas residuais voláteis perigosas.",
            "Substituição térmica e incorporação mineral (*Co-processing*): Resíduos industriais calóricos (borras oleosas, solventes e pneus picados) atuam como combustível alternativo, poupando a queima de coque de petróleo e carvão mineral importado. Simultaneamente, a fração inorgânica de cinzas e sílica do resíduo liga-se quimicamente à matriz cerâmica do clínquer de cimento sem alterar suas características de pega e resistência estrutural, eliminando passivos de aterros industriais com máxima segurança técnica."
        ),
        (
            "Em condomínios residenciais e empresas sustentáveis, tem se difundido a utilização de composteiras domésticas automáticas elétricas ou de bancada para processamento rápido de resíduos alimentares. Ao contrário de uma composteira termofílica com minhocas (que leva cerca de 60 a 90 dias), esses equipamentos reduzem o volume do resíduo em mais de 80% em apenas 12 a 24 horas. Qual é o mecanismo físico empregado nesses aparelhos eletrodomésticos?",
            [
                "Aquecimento térmico controlado com circulação de ar forçado para desidratar e evaporar a água dos alimentos, acompanhado de trituração mecânica contínua por lâminas que reduzem os restos a um farelo orgânico seco e sem odor.",
                "Aparelhos elétricos de compostagem usam feixes de laser atômico para vaporizar o lixo orgânico no ar.",
                "O aparelho possui pequenos ímãs que dissolvem os átomos de carbono das cascas de banana e maçã.",
                "A máquina congela os alimentos até que eles se transformem em diamantes industriais sintéticos.",
                "As composteiras elétricas contêm milhares de formigas carnívoras geneticamente modificadas que comem o lixo."
            ],
            "A",
            "Desidratação térmica vs biodigestão biológica: Alimentos frescos contêm de 75% a 90% de água em sua composição celular. O processo de uma composteira elétrica rápida não é compostagem microbiológica completa no sentido biológico estrito, mas sim uma secagem forçada acelerada (*drying*).",
            "Mecânica de operação e estabilização do farelo: O aparelho aquece a cuba a temperaturas de 70 a 85 °C com convecção de ar filtrado por carvão ativado para reter odores voláteis, evaporando toda a água intersticial. Lâminas rotativas quebram os sólidos desidratados em um pó fino homogêneo. Sem água líquida, a atividade bacteriana putrescível cessa imediatamente, gerando um pré-composto seco que pode ser misturado diretamente à terra de vasos e jardins como matéria orgânica estabilizada."
        ),
        (
            "Em cidades costeiras turísticas do Nordeste do Brasil que sofrem com o descarte massivo de garrafas de vidro de cerveja que entopem lixões e não têm mercado de reciclagem viável devido ao alto custo de frete rodoviário até as fábricas de vidro no Sudeste, engenheiros locais desenvolveram pequenos trituradores mecânicos de vidro comunitários. Esses trituradores moem as garrafas até transformá-las em areia de sílica fina e arestada com bordas arredondadas e não cortantes. Como essa 'areia de vidro' pode ser utilizada sustentavelmente na economia circular local?",
            [
                "Como agregado miúdo mineral em substituição à areia de rio na fabricação de concreto, argamassas, blocos intertravados de pavimentação urbana e filtros de drenagem, preservando leitos fluviais da mineração predatória de areia.",
                "A areia de vidro deve ser lançada nos olhos dos moradores da cidade para melhorar a visão à noite.",
                "O pó de vidro é misturado à comida da merenda escolar para fortalecer os dentes das crianças.",
                "A areia de vidro é jogada no mar para transformar a água do oceano em refrigerante de limão doce.",
                "O material triturado é altamente radioativo e deve ser enterrado a duzentos metros de profundidade em chumbo."
            ],
            "A",
            "Gargalo logístico e termodinâmico do vidro em regiões periféricas: O vidro é um material de baixo valor por quilo e densidade pesada. Transportar cacos de vidro por 2.000 km de caminhão a diesel queima tanto combustível fóssil que anula as vantagens climáticas da reciclagem térmica.",
            "Substituição ecológica de agregados na construção civil: O vidro é quimicamente composto por mais de 70% de sílica ($SiO_2$). Quando triturado em granulometria correta e com arestas abatidas por impacto mecânico, a areia de vidro atua como substituto de altíssimo desempenho para a areia natural de extração em leitos de rios. A utilização dessa areia reciclada em artefatos de cimento e pisos intertravados fecha o ciclo na própria comunidade, gera economia de frete e poupa as bacias hidrográficas do assoreamento e destruição causados pelo garimpo predatório de areia fluvial."
        ),
        (
            "Em grandes aeroportos internacionais e edifícios comerciais de alta eficiência certificados com o selo LEED (*Leadership in Energy and Environmental Design*), os mictórios masculinos instalados nos banheiros coletivos não utilizam água de descarga (mictórios secos sem água ou *waterless urinals*). Como esses dispositivos funcionam mecanicamente sem exalar odores de urina nem acumular depósitos calcários?",
            [
                "Possuem um cartucho sifônico descartável contendo um líquido selante hidrofóbico especial (mais leve que a urina e de alta tensão superficial); a urina densa passa através do selante e desce para o esgoto, enquanto o líquido sobrenadante bloqueia 100% da passagem de gases e odores da tubulação.",
                "Os mictórios secos queimam a urina com um laser térmico de alta voltagem instalado dentro da louça sanitária.",
                "O dispositivo possui pequenos ventiladores movidos a energia solar que sopram a urina para o teto do banheiro.",
                "A louça sanitária é feita de esponja vegetal absorvente que deve ser trocada manualmente a cada cinco minutos.",
                "Os mictórios sem água utilizam ácido sulfúrico concentrado que dissolve os canos de esgoto do aeroporto."
            ],
            "A",
            "Mecânica de fluidos de fluidos imiscíveis e selamento de odores: Em um mictório convencional com descarga, gastam-se de 2 a 4 litros de água potável por acionamento, desperdiçando milhões de litros por ano em locais de tráfego intenso. O mictório seco elimina completamente a tubulação de água de descarga.",
            "Tecnologia do cartucho de barreira hidrofóbica: No fundo do ralo, um cartucho patenteado contém um líquido orgânico biodegradável de densidade inferior à da água (~0,85 g/cm³) e imiscível com ela. Quando a urina (solução aquosa de densidade ~1,02 g/cm³) atinge o cartucho, ela afunda gravitacionalmente através da camada selante e escorre para a rede de esgoto sanitário. O líquido selante permanece boiando na superfície como uma tampa líquida hermética, impedindo que o ar fétido do encanamento e a amônia gasosa retornem para o banheiro, economizando até 100.000 litros de água tratada por mictório ao ano."
        ),
        (
            "Em centros de reciclagem de resíduos da construção civil e demolição (RCD), entulhos de concreto, tijolos cerâmicos e argamassas gerados por reformas e demolições de prédios são processados em britadores mecânicos móveis. Qual é a correta classificação normativa e aplicação técnica para o 'Agregado Reciclado de Concreto' em obras de infraestrutura urbana?",
            [
                "O entulho triado e britado produz bica corrida e brita reciclada utilizadas em camadas de base e sub-base de pavimentação asfáltica de ruas, drenagem de valas e aterros compactados, reduzindo a extração de pedreiras de basalto e os lixões de entulho clandestinos.",
                "O entulho triturado é moído fino para ser comercializado como açúcar refinado em supermercados da cidade.",
                "O concreto reciclado é um material inflamável perigoso que só pode ser utilizado como combustível de aviões.",
                "O RCD não pode ser britado porque as pedras de concreto perdem toda a sua massa em contato com o ar ambiente.",
                "O entulho da construção civil deve ser jogado diretamente dentro de lagoas de água doce para secar nascentes."
            ],
            "A",
            "Resolução CONAMA nº 307/2002 e gestão de resíduos da construção civil: O entulho cinza e vermelho de obras (Classe A: concreto, alvenarias cerâmicas, argamassas) representa mais de 50% em peso de todos os resíduos sólidos gerados nas cidades brasileiras. O descarte clandestino em beiras de córregos e terrenos baldios provoca assoreamento, proliferação de escorpiões e enchentes crônicas.",
            "Valorização geomecânica como agregado secundário: Ao passar por eletroímãs para retirar vergalhões de aço e por britadores de mandíbulas com peneiras rotativas, o entulho é granulado em britas (1, 2, 3), pedriscos e bica corrida reciclada. Esse material apresenta excelente módulo de resiliência e atrito mecânico, sendo normatizado pela ABNT NBR 15116 para uso em subleitos e bases de pavimentos de rodovias, calçadas de pisos drenantes e fabricação de blocos de vedação sem função estrutural, fechando o ciclo de materiais mais volumoso da civilização urbana."
        ),
        (
            "Em muitas capitais mundiais e cidades litorâneas pioneiras, as administrações públicas baniram por legislação municipal o fornecimento e o uso de sacolas plásticas descartáveis de polietileno em supermercados e comércios varejistas. Em vez de disponibilizar gratuitamente as sacolas plásticas fósseis de uso único, as lojas comercializam sacolas retornáveis duráveis ou caixas de papelão reutilizadas. Quais são os impactos observados nos sistemas de drenagem pluvial e na vida marinha decorrentes dessa política de eliminação na fonte?",
            [
                "Queda drástica no entupimento de bocas de lobo e galerias pluviais das ruas durante temporais, redução de custos públicos com limpeza de canais e desassoreamento e eliminação da asfixia e morte de tartarugas e aves marinhas por ingestão de plásticos flutuantes.",
                "Aumento das inundações urbanas porque as sacolas plásticas entupiam os rios e impediam a água de inundar as casas.",
                "Destruição da economia nacional pela falência obrigatória de todos os produtores de alimentos do país.",
                "Aumento das doenças respiratórias infantis pela ausência do cheiro de plástico novo nas compras semanais.",
                "O banimento de sacolas plásticas não causou qualquer impacto mensurável nas ruas ou nos oceanos do mundo."
            ],
            "A",
            "Dinâmica do descarte de embalagens plásticas ultrafinas: As sacolas plásticas de polietileno de baixa densidade (PEBD) descartadas levianamente pelo consumo de massa apresentam baixíssimo peso e flutuam com o vento e a enxurrada. Nos ambientes urbanos, acumulam-se em grelhas e poços de visita, formando tampões impermeáveis que colapsam a drenagem urbana e transformam chuvas moderadas em alagamentos relâmpago de vias públicas.",
            "Impacto sobre a fauna pelágica e bentônica marinha: Transportadas pelos rios e emissários pluviais até os oceanos, as sacolas plásticas flutuam na coluna d'água com refração luminosa que mimetiza medusas e águas-vivas (alimento primordial de tartarugas marinhas como a tartaruga-de-couro). A ingestão causa impactação gástrica mecânica, sensação de falsa saciedade e morte lenta por inanição. A abolição na raiz por substituição por ecobags atua como a mais eficiente barreira sanitária e de conservação da biodiversidade costeira, ilustrando a força da mudança legislativa e cultural na proteção da biosfera."
        ),
        (
            "Em uma indústria farmacêutica de ponta, a direção técnica adotou os princípios da 'Química Verde' e da 'Prevenção da Poluição na Fonte' para a fabricação de um medicamento essencial. Na rota sintética tradicional, utilizavam-se solventes orgânicos clorados de alta toxicidade que geravam 45 kg de resíduos perigosos para cada 1 kg de princípio ativo sintetizado (Fator Ambiental E de Sheldon = 45). Na nova rota biotecnológica enzimática em meio aquoso, o Fator E foi reduzido para 1,2 kg de resíduo por kg de fármaco. Sob a ótica da ecologia industrial e da sustentabilidade, qual é a relevância da redução do Fator E?",
            [
                "O Fator E mensura a eficiência de massa e a geração de resíduos por unidade de produto; reduzi-lo de 45 para 1,2 significa uma economia colossal de matérias-primas e a quase eliminação do descarte de efluentes químicos perigosos no meio ambiente.",
                "O Fator E mede a velocidade com que os remédios curam doenças no estômago dos pacientes.",
                "A redução do Fator E indica que o medicamento ficou mais tóxico e perigoso para o consumo humano.",
                "O Fator E é uma taxa cobrada pelos bancos para financiar a construção de hospitais públicos.",
                "A mudança de processo não trouxe nenhuma vantagem ecológica, pois 45 e 1,2 são números equivalentes na indústria."
            ],
            "A",
            "Conceito e formulação do Fator Ambiental E de Roger Sheldon: O Fator E é calculado pela razão matemática entre a massa total de resíduos gerados no processo e a massa do produto final desejado ($E = \text{massa de resíduos} / \text{massa de produto}$). No setor farmacêutico clássico, o uso de múltiplos solventes e etapas de purificação gerava fatores E astronômicos (de 25 a mais de 100).",
            "Ganhos sistêmicos da catálise enzimática e química limpa: A migração para solventes aquosos e biocatálise enzimática reciclável atinge alta economia atômica, eliminando solventes voláteis clorados cancerígenos, reduzindo a pegada de carbono e de água e abatendo dramaticamente o volume de resíduos perigosos que demandariam incineração onerosa ou destinação em aterros de resíduos industriais perigosos (Classe I)."
        )
    ]
    
    # Processa as 20 questões básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI04, EF05CI05 | dificuldade: basico | objeto: consumo-consciente-sustentabilidade-reciclagem -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Intermediário (Questões 21-40)")
    lines.append("")
    
    # Processa as 20 questões intermediárias
    for i, (enunciado, alts, gab, exp) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI04, EF05CI05 | dificuldade: intermediario | objeto: consumo-consciente-sustentabilidade-reciclagem -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Difícil (Questões 41-60)")
    lines.append("")
    
    # Processa as 20 questões difíceis
    for i, (enunciado, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI04, EF05CI05 | dificuldade: dificil | objeto: consumo-consciente-sustentabilidade-reciclagem -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append("- **Etapa 1:** " + et1)
        lines.append("- **Etapa 2:** " + et2)
        lines.append("")

    lines.append("## Referências")
    lines.append("- BELLEN, Hans Michael van. Indicadores de Sustentabilidade: uma análise comparativa. 2. ed. Rio de Janeiro: Editora FGV, 2006.")
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC/SEB, 2018.")
    lines.append("- HOEKSTRA, Arjen Y. The Water Footprint of Modern Consumer Society. London: Routledge, 2013.")
    lines.append("- JACOBI, Pedro. Educação Ambiental, Cidadania e Sustentabilidade. Cadernos de Pesquisa, n. 118, p. 189-205, 2003.")
    lines.append("- PHILIPPI JR., Arlindo; ROMÉRO, Marcelo de Andrade; BRUNA, Gilda Collet. Curso de Gestão Ambiental. 2. ed. Barueri: Manole, 2014.")
    lines.append("")

    conteudo = "\n".join(lines)
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho salvo em {tmp}. Executando validador...")

    cmd = [sys.executable, "validador_educamob.py", tmp, dest]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""
Gerador de 60 Exercícios - História EM - Capítulo 39
Objeto de Conhecimento: A Diáspora Africana no Atlântico: Formação Cultural, Resistência Linguística e Religiosidades
"""

def build_content():
    header = """---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "O Conceito de Diáspora Africana e suas Dimensões Civilizatórias no Atlântico: O Desarraigamento Forçado de Milhões de Seres Humanos e o Processo de Recriação de Culturas e Identidades nas Américas; As Matrizes Etnolinguísticas Bantos (Angola, Moçambique e Congo) e Sudanesas (Iorubás e Jejes da Costa Ocidental) no Brasil; As Línguas Africanas e sua Influência Estrutural no Português Brasileiro falado e escrito; A Resistência Religiosa: A Gênese do Candomblé, da Umbanda e do Batuque através do Sincretismo Estratégico com os Santos Católicos; Culinária, Música e Tradições Orais."
ebook_fonte: "em-his-c39-diaspora-africana-atlantico-identidades-religiosidades.md"
habilidades: "EM13CHS104, EM13CHS201, EM13CHS502, EM13CHS601"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# Exercícios: A Diáspora Africana no Atlântico (Identidades, Linguagem e Religiosidades)

## Nível Básico (Questões 1-20)
"""

    questions = []

    # -------------------------------------------------------------
    # BÁSICO (1 a 20) - gabaritos ciclo A, B, C, D, E
    # -------------------------------------------------------------
    # Q1 -> A
    questions.append({
        "num": 1,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "conceito-diaspora-africana",
        "enunciado": "A historiografia contemporânea e a teoria do 'Atlântico Negro' (Paul Gilroy) compreendem a Diáspora Africana nas Américas fundamentalmente como:",
        "opts": {
            "a": "Um processo de reinvenção civilizatória no qual, apesar do desenraizamento forçado da escravidão, os africanos recriaram identidades, línguas, saberes e práticas comunitárias que moldaram o Novo Mundo.",
            "b": "Uma migração estritamente voluntária e espontânea de trabalhadores assalariados que buscavam enriquecimento rápido no Brasil.",
            "c": "A perda completa e irreversível de todas as memórias e conhecimentos dos povos escravizados logo ao embarcarem nos portos africanos.",
            "d": "A assimilação passiva e submissa de todos os preceitos culturais europeus sem qualquer resistência ou criação cultural autônoma.",
            "e": "Um evento restrito a expedições diplomáticas que não causou nenhum impacto demográfico relevante nas Américas."
        },
        "gabarito": "a",
        "resolucao": "A Diáspora Africana não se reduz à violência do cativeiro: compreende a vigorosa recriação de laços sociais, formas de parentesco, línguas, tecnologias e cosmologias que estruturaram a civilização nas Américas."
    })

    # Q2 -> B
    questions.append({
        "num": 2,
        "habilidade": "EM13CHS201",
        "dificuldade": "basico",
        "objeto": "dimensao-trafico-brasil",
        "enunciado": "Entre os séculos XVI e XIX, o tráfico transatlântico de escravizados deslocou mais de doze milhões de africanos para as Américas. Em relação ao Brasil, as pesquisas históricas atestam que:",
        "opts": {
            "a": "O território brasileiro recebeu apenas um contingente marginal de poucas centenas de indivíduos trazidos por engano.",
            "b": "O Brasil foi o principal destino das rotas negreiras, recebendo cerca de 4,8 milhões de africanos escravizados, correspondendo a quase 40% do total transladado.",
            "c": "A entrada de escravizados africanos foi totalmente proibida no Brasil logo após a chegada de Tomé de Sousa em 1549.",
            "d": "Todos os africanos escravizados foram enviados exclusivamente para a região amazônica para extração de borracha.",
            "e": "As viagens nos navios negreiros ocorriam com rigoroso controle médico sanitário e zero mortes durante a travessia atlântica."
        },
        "gabarito": "b",
        "resolucao": "O Brasil foi o maior polo receptor de africanos escravizados das Américas (cerca de 4,8 milhões de pessoas), sustentando os ciclos econômicos do açúcar, do ouro e do café à custa de violência incalculável."
    })

    # Q3 -> C
    questions.append({
        "num": 3,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "conceito-de-malungo",
        "enunciado": "Durante a dolorosa travessia marítima nos navios negreiros (*tumbeiros*), os africanos forjaram o conceito de *malungo*, que significava:",
        "opts": {
            "a": "Um instrumento de tortura utilizado por feitores nos porões para conter rebeliões de escravizados.",
            "b": "Uma mercadoria têxtil importada da Índia para pagamento de impostos alfandegários.",
            "c": "O companheiro de travessia do mesmo navio, reconhecido como irmão de linhagem e de destino diante da perda dos laços familiares originais.",
            "d": "Um oficial da marinha portuguesa encarregado de distribuir água potável durante calmarias.",
            "e": "Um documento cartorial de alforria assinado antes da saída dos portos da África Ocidental."
        },
        "gabarito": "c",
        "resolucao": "Malungo é o termo que designava o companheiro de travessia no tumbeiro; na ausência dos clãs de origem destruídos pelo tráfico, a convivência e a dor partilhada no navio fundavam um laço sagrado de fraternidade adotiva."
    })

    # Q4 -> D
    questions.append({
        "num": 4,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "matriz-banto-origem-brasil",
        "enunciado": "A matriz etnolinguística banto, predominante no Brasil durante os séculos XVI e XVII, originou-se principalmente de regiões correspondentes aos atuais territórios de:",
        "opts": {
            "a": "Marrocos, Argélia e Tunísia, no norte mediterrâneo africano.",
            "b": "Egito e Sudão, ao longo do vale inferior do rio Nilo.",
            "c": "Senegal e Gâmbia, nas savanas secas do extremo oeste do Sahel.",
            "d": "Angola, República Democrática do Congo e Moçambique, na África Centro-Ocidental e Austral.",
            "e": "Etiópia e Somália, na região montanhosa do Chifre da África."
        },
        "gabarito": "d",
        "resolucao": "Os povos bantos vieram majoritariamente da África Centro-Ocidental (bacia do Congo e regiões de Luanda e Benguela em Angola) e do canal de Moçambique, marcando profundamente as primeiras fases da colonização brasileira."
    })

    # Q5 -> E
    questions.append({
        "num": 5,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "matriz-sudanesa-iorubas-jejes",
        "enunciado": "A matriz etnolinguística sudanesa (iorubás e jejes), cujo influxo se intensificou no Brasil a partir do século XVIII, concentrou-se de modo marcante na:",
        "opts": {
            "a": "Região dos pampas do Rio Grande do Sul para a lida exclusiva de gado bovino.",
            "b": "Floresta amazônica para a coleta manual de castanhas e drogas do sertão.",
            "c": "Cidade de São Paulo para trabalho nas primeiras fábricas mecânicas de tecidos.",
            "d": "Região do pantanal mato-grossense para a construção de fortes militares de fronteira.",
            "e": "Bahia e na cidade de Salvador, influenciando decisivamente as tradições do candomblé, a culinária do dendê e a cultura urbana."
        },
        "gabarito": "e",
        "resolucao": "Os povos sudaneses (iorubás/nagôs e fons/jejes) chegaram intensamente a partir do século XVIII, estabelecendo-se com força em Salvador e no Recôncavo Baiano, fundando terreiros históricos e a rica culinária afro-baiana."
    })

    # Q6 -> A
    questions.append({
        "num": 6,
        "habilidade": "EM13CHS502",
        "dificuldade": "basico",
        "objeto": "pretugues-lelia-gonzalez-conceito",
        "enunciado": "A intelectual e antropóloga brasileira Lélia Gonzalez cunhou o conceito de 'pretuguês' com o objetivo de:",
        "opts": {
            "a": "Evidenciar a marca civilizatória africana estrutural que recriou a prosódia, a sintaxe e o léxico do português falado e escrito no Brasil.",
            "b": "Defender a proibição do ensino da gramática da língua portuguesa em escolas de periferia urbana.",
            "c": "Afirmar que a língua falada no Brasil é rigorosamente idêntica ao português europeu praticado em Lisboa.",
            "d": "Provar que os escravizados africanos eram incapazes de aprender novos vocábulos e fonemas europeus.",
            "e": "Restringir o vocabulário de origem banto aos manuais de medicina tradicional da Bahia."
        },
        "gabarito": "a",
        "resolucao": "Lélia Gonzalez formulou o conceito de 'pretuguês' para demonstrar que o português brasileiro é profundamente africanizado pelo ritmo, pela entonação melódica, pela fonologia aberta e pelo vasto repertório de termos de matriz banto e sudanesa."
    })

    # Q7 -> B
    questions.append({
        "num": 7,
        "habilidade": "EM13CHS502",
        "dificuldade": "basico",
        "objeto": "vocabulario-banto-lingua-portuguesa",
        "enunciado": "Termos amplamente utilizados no cotidiano do povo brasileiro, como 'caçula', 'moleque', 'cafuné', 'dengo', 'samba' e 'cachaça', possuem origem histórica ligada:",
        "opts": {
            "a": "Às línguas clássicas europeias, como o latim arcaico e o grego ático.",
            "b": "Às línguas africanas da família banto, especialmente o quimbundo e o quicongo.",
            "c": "Aos dialetos germânicos trazidos por imigrantes suíços no início do século XIX.",
            "d": "Ao vocabulário mercantil náutico adotado por fenícios no mar Mediterrâneo.",
            "e": "Às expressões aristocráticas introduzidas pela corte francesa em Versalhes."
        },
        "gabarito": "b",
        "resolucao": "Essas palavras de forte carga afetiva e cultural cotidiana derivam diretamente do quimbundo e de outras línguas bantos de Angola e Congo faladas pelas amas, mães e trabalhadores escravizados."
    })

    # Q8 -> C
    questions.append({
        "num": 8,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "sincretismo-estrategico-religioso",
        "enunciado": "No contexto da sociedade colonial e imperial brasileira, o chamado 'sincretismo religioso' praticado pelos africanos caracterizou-se como:",
        "opts": {
            "a": "A aceitação cega e renúncia definitiva de todas as crenças de matriz africana em prol do Catolicismo.",
            "b": "Uma exigência dos bispos católicos que pretendiam transformar os orixás em santos universais da Igreja de Roma.",
            "c": "Uma estratégia engenhosa de sobrevivência e dissimulação, na qual associavam orixás a santos católicos para cultuar divindades ancestrais sob o manto da repressão.",
            "d": "Um acordo de paz comercial celebrado entre o Vaticano e os imperadores do Império do Mali.",
            "e": "A proibição de quaisquer rezas ou oferendas nos terreiros urbanos de Salvador e Rio de Janeiro."
        },
        "gabarito": "c",
        "resolucao": "O sincretismo foi uma estratégia tática de resistência: diante da perseguição eclesiástica e policial, os escravizados veneravam externamente as imagens católicas enquanto preservavam internamente o culto sagrado a seus orixás e inquices."
    })

    # Q9 -> D
    questions.append({
        "num": 9,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "associacao-sincretica-ogum-sao-jorge",
        "enunciado": "No sincretismo afro-brasileiro, a figura do orixá Ogum (divindade do ferro, da agricultura, da tecnologia e da guerra) foi popularmente associada a:",
        "opts": {
            "a": "São Francisco de Assis, protetor dos animais e das aves da floresta.",
            "b": "Santa Luzia, invocada tradicionalmente para curar enfermidades dos olhos.",
            "c": "São Pedro, guardião das chaves das portas do céu no cristianismo.",
            "d": "São Jorge ou Santo Antônio, retratados como guerreiros fortes e defensores nas batalhas.",
            "e": "São Benedito, celebrador da doação de alimentos aos pobres de mosteiros."
        },
        "gabarito": "d",
        "resolucao": "Pela sua ligação com a força, com o ferro e com a coragem em combate, Ogum foi associado sincreticamente ao guerreiro São Jorge (especialmente no Rio de Janeiro) e a Santo Antônio (na Bahia)."
    })

    # Q10 -> E
    questions.append({
        "num": 10,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "desmistificacao-orixa-exu",
        "enunciado": "A imagem de Exu foi historicamente estigmatizada pelo preconceito colonial ocidental, que o comparava ao diabo cristão. Na autêntica cosmologia iorubá, Exu simboliza:",
        "opts": {
            "a": "A personificação da maldade absoluta e da condenação eterna ao fogo do inferno.",
            "b": "O imperador supremo de uma monarquia despótica construída na península arábica.",
            "c": "A divindade da calmaria absoluta que condena qualquer movimento ou circulação de ideias.",
            "d": "Um anjo pacifista que proíbe festas populares e danças ao redor de fogueiras.",
            "e": "O dinamizador do universo, senhor dos caminhos e mensageiro da comunicação cósmica entre os homens e as divindades."
        },
        "gabarito": "e",
        "resolucao": "Exu é o princípio do movimento, da comunicação e da transformação cósmica, responsável por levar preces e oferendas aos orixás; sua diabolização resultou do racismo religioso cristão incapaz de compreender divindades dinâmicas sem noções de pecado binário."
    })

    # Q11 -> A
    questions.append({
        "num": 11,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "terreiros-como-espacos-comunitarios",
        "enunciado": "Os terreiros de candomblé fundados no Brasil no século XIX (como a Casa Branca do Engenho Velho, em Salvador) desempenhavam papéis sociais que extrapolavam a esfera religiosa, atuando como:",
        "opts": {
            "a": "Centros comunitários de preservação da memória ancestral, apoio econômico mútuo, cura fitoterápica e empoderamento feminino liderado pelas Iyalorixás.",
            "b": "Bancos privados de empréstimo financeiro a juros destinados a fazendeiros escravocratas de cana-de-açúcar.",
            "c": "Cadeias públicas municipais mantidas para execução de sentenças judiciais de açoite.",
            "d": "Escolas militares de artilharia pesada financiadas por generais da Guarda Nacional.",
            "e": "Almoxarifados de fardamento do exército português durante a guerra de independência da Bahia."
        },
        "gabarito": "a",
        "resolucao": "Os terreiros eram refúgios de solidariedade, cuidado comunitário, transmissão de saberes botânicos e reconstituição da dignidade de populações escravizadas e libertas, estruturados pela liderança sagrada das Mães de Santo (Iyalorixás)."
    })

    # Q12 -> B
    questions.append({
        "num": 12,
        "habilidade": "EM13CHS201",
        "dificuldade": "basico",
        "objeto": "culinaria-afro-brasileira-dende",
        "enunciado": "A culinária afro-brasileira, especialmente na Bahia, guarda íntima conexão com as oferendas sagradas aos orixás. O ingrediente fundamental dessa tradição alimentar é:",
        "opts": {
            "a": "O azeite de oliva importado de oliveiras das encostas de Portugal.",
            "b": "O azeite de dendê (óleo da palmeira *Elaeis guineensis*), trazido da África Ocidental.",
            "c": "O óleo de milho refinado em indústrias químicas norte-americanas.",
            "d": "A banha de baleia extraída em enseadas do oceano Ártico.",
            "e": "A manteiga de cacau desidratada em fornos siderúrgicos de carvão mineral."
        },
        "gabarito": "b",
        "resolucao": "O azeite de dendê, extraído do fruto do dendezeiro originário da África Ocidental, tornou-se o elemento vital da culinária baiana e das 'comidas de santo' ofertadas nos terreiros (como acarajé, caruru e vatapá)."
    })

    # Q13 -> C
    questions.append({
        "num": 13,
        "habilidade": "EM13CHS201",
        "dificuldade": "basico",
        "objeto": "baianas-de-acaraje-patrimonio",
        "enunciado": "O Ofício das Baianas de Acarajé foi registrado pelo Instituto do Patrimônio Histórico e Artístico Nacional (IPHAN) como Patrimônio Cultural Imaterial do Brasil porque:",
        "opts": {
            "a": "Representa uma técnica fabril moderna de produção de massas congeladas em grande escala.",
            "b": "Foi inventado por navegadores franceses durante a invasão ao Rio de Janeiro no século XVI.",
            "c": "Sintetiza um saber tradicional ancestral de preparo do bolinho de feijão-fradinho no azeite de dendê, associado ao culto a Iansã e à afirmação da identidade negra.",
            "d": "Trata-se de um protocolo de atendimento hoteleiro internacional voltado a redes estrangeiras.",
            "e": "Eliminou o uso de vestimentas tradicionais com turbantes em favor de uniformes industriais brancos."
        },
        "gabarito": "c",
        "resolucao": "O ofício das baianas preserva saberes, indumentárias e ritos sagrados que remontam à África Ocidental: o acarajé é oferenda a Iansã e sua produção comercial pelas ruas garantiu a sobrevivência e a autonomia de gerações de mulheres negras."
    })

    # Q14 -> D
    questions.append({
        "num": 14,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "capoeira-luta-e-danca",
        "enunciado": "A capoeira, desenvolvida no Brasil por africanos escravizados e seus descendentes, caracterizou-se historicamente como:",
        "opts": {
            "a": "Uma competição esportiva equestre praticada exclusivamente por capitães de navios mercantes.",
            "b": "Uma dança clássica de salão copiada diretamente dos bailes da nobreza imperial vienense.",
            "c": "Um exercício militar obrigatório imposto pelos senhores de engenho para aumentar o ritmo do corte de cana.",
            "d": "Uma arte marcial e instrumento de autodefesa física e resistência, disfarçada sob a forma de dança e jogo acompanhada pelo berimbau.",
            "e": "Um jogo de tabuleiro disputado com conchas e dados de osso em praças públicas."
        },
        "gabarito": "d",
        "resolucao": "A capoeira foi forjada como técnica de luta corporal dissimulada em acrobacia e ritmo coreográfico para ludibriar a vigilância senhorial e policial, tornando-se poderosa arma de autodefesa e símbolo de liberdade."
    })

    # Q15 -> E
    questions.append({
        "num": 15,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "polirritmia-musical-samba",
        "enunciado": "A matriz africana revolucionou a sonoridade da música brasileira ao introduzir elementos rítmicos que deram origem ao samba, caracterizados pela:",
        "opts": {
            "a": "Monotonia de um único tom contínuo executado por flautas barrocas de prata.",
            "b": "Ausência total de instrumentos de percussão ou tambores em cerimônias públicas.",
            "c": "Exclusividade de compassos operísticos europeus cantados obrigatoriamente em língua italiana.",
            "d": "Proibição da improvisação de versos e palmas coletivas em rodas de dança populares.",
            "e": "Polirritmia, síncope e cadência de instrumentos percussivos (atabaques, cuícas, pandeiros, agogôs e berimbaus)."
        },
        "gabarito": "e",
        "resolucao": "A polirritmia (superposição de diferentes ritmos simultâneos) e a síncope africana transformaram a música ocidental simétrica, gerando o lundu, o jongo e a matriz definitiva do samba brasileiro."
    })

    # Q16 -> A
    questions.append({
        "num": 16,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "tradicao-oral-respeito-aos-mais-velhos",
        "enunciado": "Nas comunidades e religiões de matriz africana no Brasil, a tradição oral e a autoridade dos mais velhos fundamentam-se na premissa de que:",
        "opts": {
            "a": "Os anciãos são detentores sagrados da memória e do saber comunitário (*axé*), atuando como elos vivos de transmissão entre os ancestrais e os jovens.",
            "b": "Apenas jovens recém-chegados possuem autorização para interpretar os rituais sagrados nos terreiros.",
            "c": "A memória histórica só adquire validade após ser registrada em cartórios notariais estatais.",
            "d": "O conhecimento medicinal deve ser mantido em segredo absoluto e queimado após a morte do sacerdote.",
            "e": "A oralidade representa um estágio inferior de desenvolvimento que deve ser rapidamente abandonado."
        },
        "gabarito": "a",
        "resolucao": "A ancestralidade é o pilar das culturas afrodiaspóricas: os mais velhos são venerados como bibliotecas vivas que guardam preceitos rituais, cantos e genealogias, transmitidos pelo poder vivo da palavra falada."
    })

    # Q17 -> B
    questions.append({
        "num": 17,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "umbanda-formacao-rio-de-janeiro",
        "enunciado": "A Umbanda, manifestação religiosa nascida no início do século XX no Rio de Janeiro, constitui uma expressão sincrética brasileira que combina:",
        "opts": {
            "a": "Dogmas protestantes calvinistas e preceitos militares de cavaleiros templários.",
            "b": "Matrizes do candomblé banto com o espiritismo kardecista e tradições xamânicas indígenas, cultuando entidades como Pretos Velhos e Caboclos.",
            "c": "Rituais de sacerdotes maias com oferendas de flores secas trazidas da península de Iucatã.",
            "d": "A prática exclusiva da liturgia ortodoxa russa rezada em língua eslava arcaica.",
            "e": "Cerimônias do budismo tibetano com leitura obrigatória de mandalas de areia colorida."
        },
        "gabarito": "b",
        "resolucao": "A Umbanda floresceu no sudeste brasileiro integrando a ancestralidade banto dos Pretos Velhos, os Caboclos (espíritos de guerreiros indígenas nativos), elementos da caridade kardecista e santos católicos populares."
    })

    # Q18 -> C
    questions.append({
        "num": 18,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "levante-dos-males-1835-salvador",
        "enunciado": "O Levante dos Malês, ocorrido em Salvador em 1835 durante o período regencial, revelou a presença de africanos islamizados (hauçás e nagôs) que se destacavam por:",
        "opts": {
            "a": "Apoiar irrestritamente a manutenção da monarquia escravista de D. Pedro II.",
            "b": "Combater o uso de armas e defender a submissão voluntária aos senhores de engenho.",
            "c": "Serem alfabetizados em língua árabe, utilizarem amuletos com versículos corânicos e liderarem uma das mais planejadas rebeliões urbanas contra a escravidão.",
            "d": "Exigir a conversão forçada de todos os baianos à Igreja Anglicana britânica.",
            "e": "Desconhecerem qualquer tipo de escrita e comunicarem-se apenas por sinais sonoros de palmas."
        },
        "gabarito": "c",
        "resolucao": "Os malês eram muçulmanos escravizados e libertos que liam e escreviam em árabe, organizaram secretamente a revolta com papéis conspiratórios e enfrentaram tropas imperiais nas ruas de Salvador em 1835."
    })

    # Q19 -> D
    questions.append({
        "num": 19,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "repressao-religioes-codigo-penal-1890",
        "enunciado": "O Código Penal republicano de 1890 criminalizou práticas classificadas como 'espiritismo, magia e curandeirismo'. Na prática social brasileira, esses artigos jurídicos foram utilizados pelo Estado para:",
        "opts": {
            "a": "Proteger os terreiros de candomblé contra ataques de gangues criminosas organizadas.",
            "b": "Conceder isenção fiscal irrestrita a todos os templos fundados por sacerdotes negros.",
            "c": "Incentivar a realização de festas públicas de capoeira com prêmios em dinheiro da polícia militar.",
            "d": "Perseguir e reprimir terreiros de candomblé, invadir cultos, confiscar objetos sagrados e prender líderes religiosos negros sob justificativa higienista.",
            "e": "Obrigar todos os cidadãos brasileiros a aprenderem a tocar berimbau de barriga nas escolas."
        },
        "gabarito": "d",
        "resolucao": "A República instituiu instrumentos formais de racismo institucional: delegacias policiais invadiam terreiros, apreendiam atabaques e santos (peças hoje guardadas em museus policiais) e encarceravam praticantes como 'vadios' ou 'charlatães'."
    })

    # Q20 -> E
    questions.append({
        "num": 20,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "superacao-mito-aculturacao-passiva",
        "enunciado": "A afirmação historiográfica de que os africanos no Brasil atuaram como 'sujeitos civilizadores e agentes de cultura' contrapõe-se ao mito colonialista da aculturação porque demonstra que:",
        "opts": {
            "a": "Os africanos esqueceram totalmente seus deuses e idiomas assim que desembarcaram nos portos.",
            "b": "A cultura brasileira derivou exclusivamente de modelos arquitetônicos e jurídicos da França renascentista.",
            "c": "Os senhores de engenho permitiam que os escravizados gozassem de plenos direitos de cidadania eleitoral.",
            "d": "Apenas as comunidades quilombolas preservaram instrumentos musicais, enquanto as cidades eram 100% europeias.",
            "e": "As populações negras transformaram profundamente a língua, a culinária, a arquitetura, as técnicas de mineração e as artes, fundando a identidade nacional brasileira."
        },
        "gabarito": "e",
        "resolucao": "Os povos africanos não foram meros trabalhadores explorados passivos: trouxeram saberes agrícolas, metalúrgicos, culinários e cosmologias ricas que reconfiguraram a vida brasileira, tornando-se co-criadores e civilizadores da nossa nação."
    })

    # -------------------------------------------------------------
    # INTERMEDIÁRIO (21 a 40) - gabaritos ciclo A, B, C, D, E
    # -------------------------------------------------------------
    # Q21 -> A
    questions.append({
        "num": 21,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "rotas-atlanticas-distribuicao-geografica",
        "enunciado": "A distribuição regional das matrizes banto e sudanesa no território brasileiro obedeceu à dinâmica temporal das rotas marítimas de tráfico organizadas por traficantes coloniais. Esse processo histórico explica por que:",
        "opts": {
            "a": "A matriz banto (Angola e Congo) teve presença massiva e pioneira no Sudeste, em Minas Gerais e no Rio de Janeiro, enquanto a matriz sudanesa (iorubás e jejes) marcou preponderantemente a formação urbana e religiosa de Salvador e do Recôncavo Baiano no século XVIII e XIX.",
            "b": "Os povos bantos foram enviados exclusivamente para lavouras de trigo no interior do Paraná colonial.",
            "c": "A presença sudanesa foi barrada por leis de fronteira em todo o litoral atlântico setentrional.",
            "d": "O Nordeste açucareiro recebeu apenas escravizados provenientes da Etiópia e do Mar Vermelho.",
            "e": "Os povos iorubás monopolizaram as fazendas de café de São Paulo antes do início do século XVII."
        },
        "gabarito": "a",
        "resolucao": "O fluxo colonial seguiu ciclos mercantis: Angola e Congo abasteceram os primeiros séculos do açúcar, a mineração mineira e o café fluminense (matriz banto), enquanto a Costa dos Escravos/Golfo da Guiné abasteceu intensamente a Bahia setecentista e oitocentista (matriz sudanesa)."
    })

    # Q22 -> B
    questions.append({
        "num": 22,
        "habilidade": "EM13CHS502",
        "dificuldade": "intermediario",
        "objeto": "pretugues-fonologia-silabica-aberta",
        "enunciado": "Em seus estudos sociolinguísticos, Lélia Gonzalez destacou que a estrutura fonológica das línguas bantos (como o quimbundo) influenciou a maneira como os brasileiros pronunciam o português. Essa influência fonológica manifesta-se tipicamente através:",
        "opts": {
            "a": "Do acréscimo de consoantes guturais no início de todas as palavras substantivas abstratas.",
            "b": "Da preferência por sílabas abertas (consoante + vogal), favorecendo a supressão de consoantes duras no final dos verbos (como cantar virando 'cantá') e a nasalização suave das vogais.",
            "c": "Da substituição de todas as vogais por consoantes oclusivas de base germânica.",
            "d": "Da exigência de que todas as frases terminem com o som estridente da letra 'x'.",
            "e": "Do abandono do uso de artigos definidos e indefinidos em textos jornalísticos escritos."
        },
        "gabarito": "b",
        "resolucao": "Como as línguas bantos não toleram finais consonantais travados, a fala popular brasileira adquiriu a tendência orgânica de simplificar o infinitivo ('cantá', 'fazê'), abrir as sílabas e introduzir ritmo ondulado e melódico na prosódia."
    })

    # Q23 -> C
    questions.append({
        "num": 23,
        "habilidade": "EM13CHS502",
        "dificuldade": "intermediario",
        "objeto": "concordancia-nominal-pretugues",
        "enunciado": "Fenômenos corriqueiros na fala espontânea de milhões de brasileiros, como a concordância nominal restrita ao primeiro elemento ('as casa', 'os menino'), costumam ser estigmatizados pelo preconceito linguístico como 'erros graves'. Sob a ótica da história da linguagem e do 'pretuguês', esses traços revelam:",
        "opts": {
            "a": "A degradação irreversível da capacidade cognitiva de falantes de classes populares.",
            "b": "A imitação recente de gírias juvenis difundidas por redes sociais e meios eletrônicos.",
            "c": "A aplicação coerente da lógica gramatical de línguas africanas bantos, que marcam a pluralidade no prefixo inicial do sujeito sem necessidade de redundância em todas as palavras da oração.",
            "d": "A perda da memória fonética provocada pelo consumo excessivo de mandioca no período colonial.",
            "e": "A ordem expressa de missionários jesuítas para facilitar a catequese de escravizados recém-chegados."
        },
        "gabarito": "c",
        "resolucao": "Nas línguas bantos da família Níger-Congo, a marcação de plural ocorre por meio de prefixos no sujeito; transportar essa lógica para o português gerou a elegante economia gramatical de marcar o plural apenas no artigo ('os menino'), evidenciando a matriz africana viva."
    })

    # Q24 -> D
    questions.append({
        "num": 24,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "sincretismo-como-resistencia-tática",
        "enunciado": "O antropólogo Roger Bastide, em *O Candomblé da Bahia*, analisou o sincretismo religioso afirmando que os africanos não se converteram ao catolicismo, mas 'catolizaram' superficialmente seus ritos para proteger suas divindades. Essa interpretação antropológica demonstra que o sincretismo:",
        "opts": {
            "a": "Comprovava a submissão moral voluntária dos praticantes de candomblé perante os bispos de Salvador.",
            "b": "Era uma aliança militar secreta destinada a assassinar senhores de engenho durante festas de batismo.",
            "c": "Inviabilizou para sempre a preservação dos nomes africanos dos orixás no vocabulário sagrado dos terreiros.",
            "d": "Constituiu uma estratégia tática de resistência e camuflagem protetiva, garantindo a sobrevivência das liturgias e cosmologias africanas perante a vigilância inquisitorial e policial branca.",
            "e": "Resultou da proibição do culto a santos católicos decretada pela monarquia portuguesa no início do século XIX."
        },
        "gabarito": "d",
        "resolucao": "Bastide demonstra que o sincretismo não foi submissão passiva nem fusão ingênua: foi uma máscara engenhosa e consciente que permitiu a sobrevivência da liturgia africana ancestral perante séculos de perseguição mortal do Estado e da Igreja."
    })

    # Q25 -> E
    questions.append({
        "num": 25,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "iyalorixas-matrifocalidade-candomble",
        "enunciado": "A liderança e a autoridade suprema nas mais antigas casas de candomblé de Salvador (como o Ilê Axé Iyá Nassô Oká / Casa Branca do Engenho Velho e o Ilê Axé Opô Afonjá) historicamente pertenceram a mulheres notáveis, as *Iyalorixás*. Esse modelo matrifocal de poder comunitário:",
        "opts": {
            "a": "Foi copiado de estruturas monárquicas da coroa britânica trazidas por marinheiros mercantes.",
            "b": "Subordinava-se diretamente às decisões tomadas pelo arcebispo católico da diocese primaz da Bahia.",
            "c": "Resultou da morte de todos os homens negros nas batalhas travadas durante a Guerra do Paraguai.",
            "d": "Era expressamente proibido pelas tradições orais nagôs e foi imposto por governadores coloniais portugueses.",
            "e": "Refletia a centralidade sagrada da mulher na cosmologia de matriz iorubá, gerando espaços de autonomia, respeito e empoderamento comunitário frente à sociedade patriarcal branca escravocrata."
        },
        "gabarito": "e",
        "resolucao": "O candomblé tradicional instaurou um território de liderança e autoridade feminina matriarcal (as Mães de Santo), subvertendo frontalmente o modelo machista, patriarcal e racista da sociedade senhorial brasileira."
    })

    # Q26 -> A
    questions.append({
        "num": 26,
        "habilidade": "EM13CHS201",
        "dificuldade": "intermediario",
        "objeto": "acaraje-comida-de-santo-patrimonio",
        "enunciado": "O acarajé vendido nas ruas da Bahia e de outras capitais brasileiras possui uma dupla dimensão que conecta a vida profana das ruas aos altares sagrados do candomblé. Do ponto de vista litúrgico original, o acarajé é:",
        "opts": {
            "a": "A oferenda sagrada (*comida de santo*) dedicada à orixá dos ventos, raios e tempestades, Iansã (Oiá), preparada com massa de feijão-fradinho batida e frita no azeite de dendê.",
            "b": "Uma sobremesa açucarada inventada por freiras carmelitas de mosteiros de clausura em Ouro Preto.",
            "c": "Uma ração militar seca distribuída a marinheiros que participaram da esquadra de Cabral em 1500.",
            "d": "Um alimento consumido unicamente por imperadores incas durante rituais do festival do Sol em Cusco.",
            "e": "Um remédio fitoterápico utilizado exclusivamente para neutralizar picadas de cobras no sertão nordestino."
        },
        "gabarito": "a",
        "resolucao": "O acarajé ('àkàrà' = bola de fogo, 'je' = comer) é o prato sagrado de Iansã/Oiá; as mulheres negras libertas obtiveram permissão de vendê-lo nas ruas como forma de sustento econômico e manutenção das despesas dos terreiros, originando a tradição das baianas de acarajé."
    })

    # Q27 -> B
    questions.append({
        "num": 27,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "capoeira-jogo-de-angola-vs-regional",
        "enunciado": "A capoeira desenvolveu-se em diferentes linhagens e estilos ao longo de sua trajetória no Brasil. No século XX, destacou-se a contraposição entre a tradição ancestral da **Capoeira Angola**, preservada por mestres como Mestre Pastinha, e a **Capoeira Regional**, criada por Mestre Bimba. A Capoeira Angola caracteriza-se por:",
        "opts": {
            "a": "Saltos acrobáticos circenses sem contato visual com o adversário, executados ao som de violinos clássicos.",
            "b": "Um jogo rasteiro, manhoso e estratégico, rente ao chão, marcado pela lentidão ritual, pelo respeito à tradição banto e pela malícia corporal.",
            "c": "Uma técnica militar com uso de baionetas e espadas adotada pelo exército brasileiro no século XIX.",
            "d": "Uma modalidade esportiva restrita a competições fechadas de artes marciais mistas em arenas japonesas.",
            "e": "Uma dança puramente infantil que proíbe qualquer toque de berimbau ou canto de ladainha."
        },
        "gabarito": "b",
        "resolucao": "A Capoeira Angola (de Mestre Pastinha) mantém os fundamentos ancestrais da mandinga e da malícia corporal: jogo jogado perto do chão, cadenciado pelo toque lento do berimbau gunga, exigindo reflexo, inteligência e respeito à linhagem tradicional."
    })

    # Q28 -> C
    questions.append({
        "num": 28,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "jongo-e-o-nascimento-do-samba",
        "enunciado": "O jongo (ou caxambu), dança e ritmo praticado tradicionalmente por trabalhadores escravizados nas fazendas de café do Vale do Paraíba (Rio de Janeiro e São Paulo), desempenhou papel histórico decisivo por:",
        "opts": {
            "a": "Substituir o trabalho escravo por robôs mecânicos movidos a carvão em cafezais do interior.",
            "b": "Servir de protocolo obrigatório para recepção de embaixadores da corte de Lisboa em fazendas coloniais.",
            "c": "Ser a matriz rítmica, poética e comunitária fundamental que, ao migrar para as favelas e morros cariocas, esteve na gênese direta do nascimento do samba moderno.",
            "d": "Proibir que homens e mulheres dançassem no mesmo terreiro para atender a ordens inquisitoriais espanholas.",
            "e": "Constituir uma marcha militar adotada pelo corpo de fuzileiros navais portugueses."
        },
        "gabarito": "c",
        "resolucao": "O jongo dos cafezais do Vale do Paraíba — com seus tambores afinados a fogo, dança em roda e versos enigmáticos (pontos de jongo) — migrou com os libertos para a cidade do Rio de Janeiro, gerando as primeiras rodas de samba no bairro da Saúde e nos morros cariocas."
    })

    # Q29 -> D
    questions.append({
        "num": 29,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "resistencia-cultural-batuque-e-mina",
        "enunciado": "A diversidade das religiões de matriz africana no Brasil revela variações regionais marcantes conforme a procedência dos povos transladados. Como exemplo dessa pluralidade territorial, cita-se:",
        "opts": {
            "a": "A ausência total de qualquer culto religioso afro-brasileiro nos estados da região Sul do país.",
            "b": "O desaparecimento do candomblé em todas as cidades litorâneas logo após a independência de 1822.",
            "c": "A unificação compulsória de todos os cultos sob a doutrina da Igreja Metodista norte-americana.",
            "d": "A presença do **Tambor de Mina** no Maranhão (com forte influência jeje e fons) e do **Batuque** no Rio Grande do Sul (com expressiva matriz nagô, jeje e ijexá).",
            "e": "A substituição dos orixás por divindades da mitologia nórdica em comunidades do interior baiano."
        },
        "gabarito": "d",
        "resolucao": "O Tambor de Mina maranhense (com culto aos voduns e encantados) e o Batuque sul-rio-grandense (com culto aos orixás) atestam que as religiões de matriz africana se enraizaram em diferentes ecossistemas regionais brasileiros, com liturgia rica e específica."
    })

    # Q30 -> E
    questions.append({
        "num": 30,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "dupla-consciencia-paul-gilroy-du-bois",
        "enunciado": "O conceito de 'dupla consciência', formulado pelo sociólogo afro-americano W. E. B. Du Bois e retomado por Paul Gilroy em *O Atlântico Negro*, descreve o dilema existencial do indivíduo negro na diáspora como:",
        "opts": {
            "a": "A certeza biológica de que o ser humano possui dois cérebros que operam de modo independente e conflitante.",
            "b": "A incapacidade de falar mais de um idioma estrangeiro em assembleias universitárias.",
            "c": "A alternância de humores provocada por tempestades magnéticas durante a travessia de oceanos.",
            "d": "A convicção de que todas as nações ocidentais são imunes ao racismo institucional e ao preconceito racial.",
            "e": "A sensação dolorosa e constante de ver a si mesmo através da ótica e do preconceito de um mundo branco hostil, conciliando a identidade ancestral africana com o pertencimento a uma nação ocidental que historicamente o rejeita."
        },
        "gabarito": "e",
        "resolucao": "A dupla consciência expressa o dilema do negro na modernidade ocidental: ser negro e ser brasileiro (ou americano), equilibrando a herança cultural ancestral com a permanente necessidade de resistir à mirada racista da sociedade dominante branca."
    })

    # Q31 -> A
    questions.append({
        "num": 31,
        "habilidade": "EM13CHS201",
        "dificuldade": "intermediario",
        "objeto": "impacto-tecnologico-africano-mineracao",
        "enunciado": "Durante o Ciclo do Ouro e dos Diamantes em Minas Gerais no século XVIII, a Coroa portuguesa privilegiou a compra de africanos provenientes de regiões específicas da África Ocidental e do Sahel porque:",
        "opts": {
            "a": "Esses trabalhadores dominavam tecnologias avançadas de prospecção mineral, fundição de metais e drenagem de galerias subterrâneas que os colonizadores portugueses desconheciam por completo.",
            "b": "Os portugueses já haviam mecanizado toda a mineração com esteiras elétricas trazidas da Alemanha.",
            "c": "Os africanos do Sahel eram os únicos no mundo capazes de respirar em túneis sem oxigênio.",
            "d": "As leis coloniais proibiam expressamente o trabalho de brancos ou indígenas em qualquer tipo de garimpo.",
            "e": "Os escravizados exigiam ser pagos com barras de prata cunhadas pela casa de moeda de Lisboa."
        },
        "gabarito": "a",
        "resolucao": "Os africanos do Sahel e da Costa da Mina possuíam milênios de experiência na extração e fundição de ouro e ferro (como em Gana e Méroe); sua perícia técnica foi decisiva para que a mineração colonial brasileira se tornasse viável e lucrativa."
    })

    # Q32 -> B
    questions.append({
        "num": 32,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "intolerancia-religiosa-contemporanea-raizes",
        "enunciado": "Os ataques violentos e as depredações contra terreiros de candomblé e umbanda registrados no Brasil contemporâneo encontram suas raízes históricas no:",
        "opts": {
            "a": "Conflito territorial entre guildas de artesãos medievais que disputavam o preço da cerâmica de barro cozido.",
            "b": "Racismo religioso estrutural herdado do período colonial e imperial, que estigmatizou e diabolizou as cosmologias e ritos de matriz africana para deslegitimar a humanidade das populações negras.",
            "c": "Descontentamento de ambientalistas com o plantio indiscriminado de mudas de dendezeiro na serra do Mar.",
            "d": "Disputa desportiva entre clubes de futebol que adotaram santos católicos como mascotes oficiais de estádios.",
            "e": "Cumprimento de acordos de desarmamento nuclear firmados por diplomatas em assembleias da ONU."
        },
        "gabarito": "b",
        "resolucao": "O racismo religioso contemporâneo é o desdobramento da violência histórica senhorial e inquisitorial que associou os cultos africanos à 'feitiçaria' e ao 'demônio' para desumanizar os povos negros e justificar sua opressão secular."
    })

    # Q33 -> C
    questions.append({
        "num": 33,
        "habilidade": "EM13CHS502",
        "dificuldade": "intermediario",
        "objeto": "pretugues-dimensao-afetiva-dengo-cafune",
        "enunciado": "Palavras como 'dengo' e 'cafuné', herdadas de línguas bantos e consagradas no 'pretuguês', expressam dimensões afetivas singulares na cultura brasileira. Essa herança afetiva decorre:",
        "opts": {
            "a": "De ordens expedidas por capitães de navios mercantes para evitar motins durante a travessia oceânica.",
            "b": "Da tradução mecânica de manuais de etiqueta aristocrática publicados na Inglaterra vitoriana.",
            "c": "Do cuidado, da sensibilidade e da ternura tecidos cotidianamente pelas mulheres e mães africanas no espaço doméstico, ressignificando o afeto como trincheira de resistência humana contra a brutalidade da escravidão.",
            "d": "De cerimônias fúnebres de oficiais militares portugueses mortos em batalhas na Índia.",
            "e": "Da imposição linguística de monges beneditinos que proibiam o uso de palavras de origem indígena."
        },
        "gabarito": "c",
        "resolucao": "Lélia Gonzalez ressalta que o 'pretuguês' não é apenas léxico: é uma postura de acolhimento e calor humano legado pelas mulheres negras escravizadas que cuidaram e amamentaram gerações no Brasil, humanizando a linguagem cotidiana."
    })

    # Q34 -> D
    questions.append({
        "num": 34,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "patrimonio-imaterial-candomble-iphan",
        "enunciado": "A proteção de terreiros de candomblé centenários como Patrimônio Cultural Material e Imaterial pelo IPHAN e por órgãos estaduais (a exemplo do Ilê Axé Opô Afonjá e do Terreiro do Alaketu) representa um marco de cidadania porque:",
        "opts": {
            "a": "Proíbe que pesquisadores universitários e estudantes visitem as dependências do terreiro.",
            "b": "Converte esses espaços em museus estáticos sem direito à realização de cerimônias ou toques de atabaque.",
            "c": "Subordina o comando litúrgico dos templos a fiscais do patrimônio nomeados por prefeitos municipais.",
            "d": "Reconhece o valor histórico, civilizatório e arquitetônico desses espaços sagrados como repositórios fundamentais da identidade nacional e da resistência antirracista brasileira.",
            "e": "Exige a cobrança obrigatória de ingressos em moeda estrangeira de todos os participantes de festas religiosas."
        },
        "gabarito": "d",
        "resolucao": "O tombamento de terreiros pelo patrimônio oficial supera o legado de perseguição policial e afirma a legitimidade pública do Candomblé como patrimônio material e espiritual inegociável da cultura e da história do Brasil."
    })

    # Q35 -> E
    questions.append({
        "num": 35,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "irmanadades-catolicas-homens-pretos-resistencia",
        "enunciado": "Durante os períodos colonial e imperial no Brasil, as Irmandades Católicas de Homens Pretos (como a de Nossa Senhora do Rosário e a de São Benedito) desempenharam um papel estratégico essencial para as comunidades negras por:",
        "opts": {
            "a": "Apoiarem com empréstimos a compra de novos navios negreiros por traficantes de escravizados.",
            "b": "Exigirem a expulsão de todos os negros livres das cidades mineradoras e portuárias.",
            "c": "Proibirem a realização de enterros dignos para escravizados falecidos em fazendas.",
            "d": "Servirem como corporações policiais armadas dedicadas a recapturar quilombolas foragidos.",
            "e": "Funcionarem como espaços de solidariedade mútua, financiamento de cartas de alforria, garantia de sepultamentos dignos com cânticos tradicionais e articulação de redes políticas de resistência e sobrevivência."
        },
        "gabarito": "e",
        "resolucao": "As irmandades de negros eram cruciais para a sociabilidade afro-brasileira: recolhiam esmolas para libertar irmãos cativos, garantiam enterros com dignidade litúrgica e protegiam práticas culturais sob o manto protetor da Igreja católica."
    })

    # Q36 -> A
    questions.append({
        "num": 36,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "congadas-festa-do-rosario-banto",
        "enunciado": "As Congadas e os Congados, celebrados intensamente em Minas Gerais, Goiás e São Paulo, constituem manifestações populares afro-brasileiras que encenam:",
        "opts": {
            "a": "A coroação do Rei e da Rainha do Congo, articulando memórias das cortes reais da África Central com a devoção a santos católicos em desfiles marcados por tambores, danças e cantos polifônicos.",
            "b": "Batalhas navais travadas por piratas franceses no golfo da Guiné durante o século XVII.",
            "c": "A coroação de imperadores astecas em praças públicas de cidades mineradoras coloniais.",
            "d": "A chegada pacífica de tropas mercenárias alemãs no litoral sul do continente americano.",
            "e": "A assinatura do Tratado de Tordesilhas entre embaixadores da corte de Castela e de Lisboa."
        },
        "gabarito": "a",
        "resolucao": "O Congado recria a majestade do Reino do Congo no coração do Brasil: cortejos reais, cortejo do Manikongo e da rainha, mastros votivos e toques de tambor que celebram a memória soberana africana sob o manto de N. Sra. do Rosário."
    })

    # Q37 -> B
    questions.append({
        "num": 37,
        "habilidade": "EM13CHS201",
        "dificuldade": "intermediario",
        "objeto": "estatuto-igualdade-racial-lei-12288",
        "enunciado": "A Lei Federal nº 12.288/2010 (Estatuto da Igualdade Racial) estabelece diretrizes jurídicas expressas no tocante à liberdade de consciência e de crença, prescrevendo que:",
        "opts": {
            "a": "O Estado brasileiro deve adotar uma única religião oficial e proibir qualquer rito público de matriz africana.",
            "b": "É garantida a liberdade religiosa, o livre exercício dos cultos de matriz africana e a proteção estatal aos locais de culto e às suas liturgias contra atos de vandalismo e intolerância.",
            "c": "Os terreiros de candomblé devem submeter suas rezas e pregações à censura prévia de comissões policiais.",
            "d": "Todas as pessoas que utilizam vestimentas brancas na sexta-feira devem pagar taxas alfandegárias extras.",
            "e": "Os instrumentos de percussão dos terreiros devem ser guardados compulsoriamente em delegacias de polícia."
        },
        "gabarito": "b",
        "resolucao": "O Estatuto da Igualdade Racial consagra o direito inalienável à liberdade religiosa e impõe ao poder público o dever de coibir e punir atos de intolerância, vandalismo e violência contra terreiros e adeptos de religiões de matriz africana."
    })

    # Q38 -> C
    questions.append({
        "num": 38,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "berimbau-resistencia-capoeira-acustica",
        "enunciado": "No contexto da capoeira, o **berimbau de barriga** transcende a função de mero instrumento musical de corda, desempenhando o papel de:",
        "opts": {
            "a": "Arma letal perfurante utilizada exclusivamente para disparar flechas de ferro contra capitães do mato.",
            "b": "Instrumento decorativo importado de castelos renascentistas italianos sem valor sonoro no jogo.",
            "c": "Comandante supremo da roda, ditando o ritmo, a velocidade dos movimentos corporais, as regras de cavalaria do jogo e avisando sobre a aproximação de perigos policiais através de toques específicos (como a cavalaria).",
            "d": "Relógio mecânico de precisão utilizado para marcar a hora exata da alimentação de operários rurais.",
            "e": "Moeda de troca aceita em cartórios coloniais para pagamento de fianças judiciais de prisioneiros."
        },
        "gabarito": "c",
        "resolucao": "O berimbau é o regente da roda: seus diferentes toques (São Bento Grande, Angola, Cavalaria, Santa Maria) orientam se o jogo deve ser rasteiro, rápido ou se a polícia se aproxima, exigindo disciplina e respeito de todos os capoeiristas."
    })

    # Q39 -> D
    questions.append({
        "num": 39,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "quilombos-como-recriacao-diasporica",
        "enunciado": "A formação de centenas de quilombos e mocambos em todo o território brasileiro durante o período colonial e imperial (como Palmares, no atual estado de Alagoas) comprova que:",
        "opts": {
            "a": "Os escravizados preferiam a vida nas senzalas e só fugiam quando forçados por líderes brancos abolicionistas.",
            "b": "A escravidão foi um sistema pacífico desprovido de qualquer conflito social ou insurreição camponesa.",
            "c": "As comunidades fugitivas copiavam cegamente os estatutos da monarquia parlamentar inglesa.",
            "d": "A fuga e a constituição de territórios livres representavam uma recriação ativa e comunitária de modos de vida africanos, garantindo produção agrícola coletiva, autonomia cultural e resistência militar tenaz contra o cativeiro.",
            "e": "Os quilombolas renunciaram ao cultivo de alimentos para viver exclusivamente de pilhagens de caravelas."
        },
        "gabarito": "d",
        "resolucao": "Os quilombos eram espaços de recriação de civilizações camponesas livres: estruturavam agricultura policultora, forjas de ferro, governos coletivos e preservação de cosmologias africanas, desmentindo o mito da passividade do escravizado."
    })

    # Q40 -> E
    questions.append({
        "num": 40,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "diaspora-e-cidadania-plena-brasil",
        "enunciado": "O reconhecimento da Diáspora Africana como elemento civilizatório central na formação do Brasil contemporâneo implica, no plano ético e pedagógico:",
        "opts": {
            "a": "A desvalorização de todas as manifestações populares de origem indígena e cabocla.",
            "b": "A proibição de manifestações musicais que utilizem instrumentos acústicos de madeira nas escolas.",
            "c": "O cancelamento de datas comemorativas nacionais em benefício exclusivo de festas religiosas do Saara.",
            "d": "A afirmação de que a história brasileira começou apenas após a promulgação da Constituição de 1988.",
            "e": "O combate ao racismo estrutural, a valorização da ancestralidade negra e a garantia de direitos territoriais a comunidades quilombolas e de livre manifestação a terreiros de matriz africana."
        },
        "gabarito": "e",
        "resolucao": "Reconhecer o protagonismo afrodiaspórico é premissa indispensável para a construção de uma democracia plena e antirracista, assegurando reparação histórica, valorização curricular e proteção legal a terreiros e territórios quilombolas."
    })

    # -------------------------------------------------------------
    # DIFÍCIL (41 a 60) - gabaritos ciclo A, B, C, D, E
    # Formato de Resolução Detalhada com Etapa 1, Etapa 2, Etapa 3
    # -------------------------------------------------------------
    # Q41 -> A
    questions.append({
        "num": 41,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "atlantico-negro-paul-gilroy-modernidade",
        "enunciado": "Em *O Atlântico Negro: Modernidade e Dupla Consciência*, Paul Gilroy formula uma poderosa crítica ao nacionalismo metodológico eurocêntrico ao propor que o oceano Atlântico funcionou como um sistema rizomático e transnacional de circulação cultural. Aplicando essa perspectiva conceitual à diáspora africana no Brasil, conclui-se que:",
        "opts": {
            "a": "A experiência afrodiaspórica não foi um mero desvio periférico ou atraso pré-moderno, mas uma dimensão constituinte e central da modernidade capitalista global, na qual as culturas negras forjaram linguagens de emancipação, cosmologias híbridas e redes de solidariedade transatlântica.",
            "b": "Os africanos escravizados perderam toda a capacidade de produzir cultura autônoma ao cruzarem o oceano, tornando-se agentes puramente ocidentais sem laços ancestrais.",
            "c": "O conceito de Atlântico Negro restringe-se unicamente aos marinheiros que compunham a frota de navios a vapor britânicos do final do século XIX.",
            "d": "A música e a culinária afro-brasileiras constituem fenômenos isolados e desprovidos de qualquer diálogo com os ritmos do Caribe ou dos Estados Unidos.",
            "e": "O Atlântico funcionou como uma barreira natural absoluta que impediu qualquer circulação de ideias religiosas entre os continentes antes de 1950."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Compreender a tese central de Paul Gilroy: o 'Atlântico Negro' transcende as fronteiras dos Estados-nações fechados, operando como uma rede contínua de trocas materiais, simbólicas e estéticas entre a África, as Américas e a Europa.",
            "Analisar o lugar do negro na modernidade: o escravizado não estava 'fora' da modernidade ocidental; ele foi a base econômica sobre a qual o capitalismo mercantil e industrial se ergueu, forjando na dor uma contracultura de resistência.",
            "Concluir que as manifestações afro-brasileiras integram uma rica constelação transnacional de reinvenção civilizatória, confirmando a alternativa A."
        ]
    })

    # Q42 -> B
    questions.append({
        "num": 42,
        "habilidade": "EM13CHS502",
        "dificuldade": "dificil",
        "objeto": "pretugues-lelia-gonzalez-descolonizacao-linguistica",
        "enunciado": "Lélia Gonzalez, em seu ensaio *Racismo e Sexismo na Cultura Brasileira*, sustenta que o 'pretuguês' não é uma deficiência gramatical das classes populares, mas a própria marca de nascença da identidade cultural brasileira: 'É engraçado como eles desvalorizam a gente quando a gente fala assim, mas é esse pretuguês que dá o tom, que dá o ritmo à fala brasileira'. Do ponto de vista da sociolinguística e da crítica pós-colonial, essa reflexão teórica demonstra que:",
        "opts": {
            "a": "A língua portuguesa falada no Brasil deve ser expurgada de todos os termos de origem africana para restabelecer a pureza fonética lusitana.",
            "b": "O preconceito linguístico opera como uma engrenagem de dominação racial e de classe, disfarçando o racismo sob o pretexto de correção gramatical estrita para desqualificar a matriz africana que estruturou a linguagem viva da nação.",
            "c": "Os povos escravizados eram incapazes de aprender a gramática normativa devido a limitações biológicas de dicção.",
            "d": "A escrita formal de artigos científicos dispensa o conhecimento de regras ortográficas e de pontuação.",
            "e": "O vocabulário banto foi introduzido no Brasil exclusivamente por diplomatas de Angola durante reuniões da Liga das Nações."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Contextualizar o pensamento pioneiro de Lélia Gonzalez: articular raça, gênero e classe para desmascarar as hipocrisias do mito da democracia racial brasileira.",
            "Analisar a dimensão política da língua: o preconceito linguístico que condena a pronúncia e a sintaxe popular (o pretuguês) é, na verdade, uma manifestação do racismo estrutural que desvaloriza a presença civilizatória negra.",
            "Reconhecer que o pretuguês é a matriz viva que humanizou e ritmou o português no Brasil, validando a proposição B."
        ]
    })

    # Q43 -> C
    questions.append({
        "num": 43,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "roger-bastide-candomble-dupla-fidelidade",
        "enunciado": "O sociólogo Roger Bastide cunhou a expressão 'princípio de corte' para explicar o comportamento de praticantes do candomblé na sociedade brasileira, que participavam de missas na igreja católica no domingo pela manhã e realizavam os toques aos orixás no terreiro à noite. Para a sociologia da religião, esse fenômeno expressa:",
        "opts": {
            "a": "Um estado crônico de confusão mental e esquizofrenia religiosa que impedia escolhas espirituais conscientes.",
            "b": "A prova definitiva de que o catolicismo destruiu por completo qualquer lembrança dos deuses africanos no Brasil.",
            "c": "Uma sofisticada capacidade de compartimentar esferas sociais e simbólicas distintas, operando lealdades e linguagens rituais complementares que garantiam sobrevivência social e fidelidade à ancestralidade.",
            "d": "Uma imposição judicial das autoridades policiais que obrigava todo sacerdote de candomblé a obter certificado de coroinha católico.",
            "e": "O abandono dos tambores sagrados em troca de órgãos mecânicos doados por mosteiros beneditinos."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Compreender o conceito de 'princípio de corte' de Bastide: a faculdade de viver em dois mundos simbólicos distintos sem conflito neurótico de consciência.",
            "Analisar a agência do fiel afro-brasileiro: agir como cidadão cristão batizado na esfera pública senhorial dominante e, simultaneamente, preservar sua plena identidade iniciática nos terreiros de axé.",
            "Concluir que essa duplicidade estratégica reflete inteligência de sobrevivência e plasticidade cultural frente ao terror colonial, validando a alternativa C."
        ]
    })

    # Q44 -> D
    questions.append({
        "num": 44,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "exu-dialetica-bem-mal-vs-maniqueismo",
        "enunciado": "A filósofa e escritora Katiúscia Ribeiro, ao discutir a filosofia africana e a descolonização dos saberes religiosos, demonstra que o equívoco histórico de igualar o orixá Exu ao Diabo cristão decorreu da projeção eurocêntrica de um maniqueísmo moral binário sobre uma cosmologia não maniqueísta. Essa distinção conceitual fundamenta-se no fato de que:",
        "opts": {
            "a": "O diabo cristão é uma divindade generosa que protege os comerciantes de feiras de rua no Sahel.",
            "b": "Os povos de língua iorubá não possuíam palavras para designar elementos materiais da natureza como água e fogo.",
            "c": "A teologia católica medieval baseava-se no politeísmo tolerante e admitia o culto aberto a orixás em catedrais góticas.",
            "d": "Nas cosmologias tradicionais iorubás não existe a personificação do Mal absoluto e definitivo; as forças da natureza e divindades contêm em si potencialidades construtivas e destrutivas, sendo Exu o princípio dinâmico da ordem, comunicação e equilíbrio cósmico.",
            "e": "Exu foi inventado no século XIX por cronistas policiais do Rio de Janeiro para perseguir praticantes de capoeira."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Examinar a estrutura teológica judaico-cristã ocidental: modelo maniqueísta e binário que cinde o cosmos entre o Bem supremo (Deus) e o Mal personificado e condenatório (Diabo/Satã).",
            "Contrastar com a cosmovisão politeísta e integradora africana: não há divindade de maldade pura; o cosmos é uma teia dinâmica de forças (axé) onde cada orixá possui aspectos severos e generosos.",
            "Confirmar que associar Exu (o mensageiro e organizador das trocas cósmicas) ao demônio expressa uma violência de tradução colonialista e racista, confirmando a alternativa D."
        ]
    })

    # Q45 -> E
    questions.append({
        "num": 45,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "matrizes-banto-vs-sudanesa-temporalidade-instituicoes",
        "enunciado": "A historiadora Marina de Mello e Souza e o pesquisador Nei Lopes apontam que a matriz cultural banto e a matriz sudanesa imprimiram marcas diferenciadas na formação social brasileira devido aos seus distintos contextos temporais e geográficos de chegada. Sobre as especificidades institucionais dessas duas grandes matrizes, avalie a alternativa correta:",
        "opts": {
            "a": "Os sudaneses chegaram no século XVI e fundaram os quilombos do Vale do Paraíba, enquanto os bantos chegaram no século XIX trazendo o islamismo para a Amazônia.",
            "b": "Os povos bantos não deixaram qualquer legado linguístico ou musical no Brasil, limitando sua influência à fundição de moedas de prata.",
            "c": "A matriz sudanesa rejeitou o culto aos orixás e adotou a missa tridentina latina em todas as suas comunidades baianas.",
            "d": "Os povos de Angola e Congo foram os únicos a liderar revoltas com manuscritos árabes durante o Ciclo do Ouro em Minas Gerais.",
            "e": "A matriz banto (mais antiga e capilarizada no território) moldou profundamente a linguagem cotidiana, a música rural e a religiosidade popular de terreiros de Angola e Umbanda, ao passo que a matriz sudanesa (mais urbana e concentrada na Bahia setecentista e oitocentista) consolidou os grandes ritos litúrgicos do Candomblé Ketú e Jeje e a culinária do dendê."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Examinar a cronologia e a dispersão dos povos bantos: aportaram desde o século XVI, espalhando-se pelos engenhos, lavras de ouro e cafezais, penetrando a fundo na gramática, na fonética, no samba e na Umbanda brasileira.",
            "Examinar o fluxo sudanês: mais tardio e concentrado em núcleos urbanos como Salvador, preservou com rigor litúrgico a língua litúrgica iorubá, as hierarquias sacerdotais das nações Ketú/Jeje e a culinária sagrada.",
            "Confirmar que a alternativa E sintetiza com precisão historiográfica a complementariedade e as especificidades dessas duas matrizes na formação do Brasil, validando-a integralmente."
        ]
    })

    # Q46 -> A
    questions.append({
        "num": 46,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "capoeira-corpo-como-arma-politica",
        "enunciado": "O sociólogo Muniz Sodré, em *A Verdade Seduzida*, analisa a capoeira como uma estratégia corporal de sobrevivência e resistência micropolítica do escravizado frente à máquina violenta da escravidão. A genialidade da capoeira residia na sua capacidade de:",
        "opts": {
            "a": "Mimetizar a violência da luta sob a máscara estética da dança, da acrobacia e da música, convertendo o corpo desarmado e vigiado do cativo em instrumento letal de defesa e de afirmação de liberdade perante o opressor.",
            "b": "Copiar movimentos de esgrima clássica praticados pela guarda real britânica no porto do Rio de Janeiro.",
            "c": "Treinar escravizados para servirem como carrascos oficiais a serviço dos tribunais da Inquisição espanhola.",
            "d": "Garantir a submissão voluntária dos trabalhadores agrícolas aos castigos corporais aplicados por feitores.",
            "e": "Substituir o uso de instrumentos percussivos por partituras de piano tocadas em teatros municipais."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Compreender a condição do escravizado: proibido de portar armas de fogo, lanças ou lâminas de ferro, e mantido sob vigilância ostensiva constante dos feitores.",
            "Analisar a resposta corporal afro-brasileira: a capoeira usou a rasteira, a cabeçada e o gingado rítmico acompanhado por cantos para parecer uma brincadeira aos olhos dos brancos, enquanto forjava guerreiros ágeis e perigosos.",
            "Concluir que o corpo na capoeira é uma trincheira política de liberdade e insubmissão existencial, validando a alternativa A."
        ]
    })

    # Q47 -> B
    questions.append({
        "num": 47,
        "habilidade": "EM13CHS201",
        "dificuldade": "dificil",
        "objeto": "economia-politica-do-dende-bahia",
        "enunciado": "A difusão do dendezeiro (*Elaeis guineensis*) e a consolidação do azeite de dendê na Bahia colonial não representaram apenas uma preferência culinária casual, mas um fenômeno de geopolítica e ecologia transatlântica profunda. Essa cultura agrícola e alimentar viabilizou-se porque:",
        "opts": {
            "a": "O governo monárquico de Lisboa distribuiu sementes gratuitas para obrigar a população a abandonar o consumo de carne bovina.",
            "b": "O azeite de dendê integrava as redes de comércio triangular e a memória gustativa dos africanos ocidentais, adaptando-se com perfeição ao clima litorâneo baiano e permitindo às mulheres libertas autonomia econômica através da venda de quitutes nas ruas.",
            "c": "As palmeiras de dendê eram usadas exclusivamente para a fabricação de pólvora nos estaleiros da marinha real.",
            "d": "A Igreja Católica considerava o azeite de dendê o único óleo aceitável para unção de bispos e cardeais.",
            "e": "Os dendezeiros já cobriam todo o litoral brasileiro milênios antes da chegada de quaisquer povos humanos."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Analisar o translado ecológico da palmeira de dendê: trazida no ventre dos navios negreiros da Costa da Mina para alimentar tripulações e cativos.",
            "Examinar a reprodução socioeconômica na Bahia: o dendê fixou-se no solo tropical e tornou-se a matéria-prima de uma economia urbana popular chefiada por quituteiras e baianas forras.",
            "Confirmar que o dendê articulou resistência cultural, soberania alimentar e autonomia financeira feminina na diáspora, confirmando a alternativa B."
        ]
    })

    # Q48 -> C
    questions.append({
        "num": 48,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "candomble-casa-branca-nasso-oka-nagô",
        "enunciado": "A fundação do terreiro Ilê Axé Iyá Nassô Oká (Casa Branca do Engenho Velho) em Salvador, no início do século XIX, é considerada um marco fundacional da história afro-brasileira. A estruturação dessa comunidade de terreiro por três mulheres africanas alforriadas (Iyá Nassô, Iyá Akalá e Iyá Adetá) expressou:",
        "opts": {
            "a": "A rendição total da liderança feminina negra às diretrizes pastorais da cúria metropolitana de Salvador.",
            "b": "A tentativa ilegítima de expulsar todos os homens das atividades agrícolas da lavoura canavieira baiana.",
            "c": "A restauração metódica e recriação sofisticada das linhagens sacerdotais da cidade de Queto no contexto hostil da escravidão urbana, fundando o modelo clássico do Candomblé Ketú com autonomia teológica e comunitária.",
            "d": "A criação de uma agência bancária clandestina para financiamento de armas na Guerra dos Farrapos.",
            "e": "O cancelamento de todos os ritos fúnebres tradicionais em favor de sepultamentos em igrejas luteranas alemãs."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Identificar o contexto de fundação da Casa Branca do Engenho Velho: período pós-1808 marcado por intenso tráfico negreiro nagô para a Bahia.",
            "Analisar o feito histórico das fundadoras: mulheres forras de origem iorubá que reuniram fragmentos de diferentes linhagens destruídas pelo cativeiro e estruturaram uma nação religiosa (o Ketú) com hierarquia e axé reconhecido.",
            "Confirmar que a fundação da Casa Branca é uma vitória civilizatória que ancora a ancestralidade negra em solo brasileiro, validando a alternativa C."
        ]
    })

    # Q49 -> D
    questions.append({
        "num": 49,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "males-1835-letramento-arabe-impacto",
        "enunciado": "O historiador João José Reis, em sua obra clássica *Rebelião Escrava no Brasil: A História do Levante dos Malês em 1835*, destaca que um dos aspectos mais estarrecedores para as autoridades brancas da época foi a descoberta de papéis, orações e manifestos manuscritos em língua árabe apreendidos com os rebeldes escravizados. Essa evidência documental revelou que:",
        "opts": {
            "a": "Os revoltosos estavam recebendo instruções militares telegrafadas por governos monárquicos da Europa oriental.",
            "b": "O levante era financiado por comerciantes franceses interessados em comprar fazendas de café no Vale do Paraíba.",
            "c": "Os escravizados haviam sido educados em mosteiros jesuítas clandestinos no interior do Ceará.",
            "d": "Muitos africanos escravizados possuíam níveis de letramento, erudição linguística e organização intelectual superiores aos de grande parte da própria elite senhorial branca e das forças policiais da época.",
            "e": "A língua árabe era o idioma nativo falado pelos povos tupinambás no litoral atlântico desde 1500."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Analisar o perfil dos rebeldes malês: muçulmanos das etnias hauçá e nagô que frequentavam escolas corânicas na África Ocidental antes de serem capturados e escravizados.",
            "Examinar o choque das autoridades provinciais baianas: descobriram que escravizados alfaiates e carregadores de cadeirinha liam, escreviam e conspiravam em caligrafia árabe elegante, enquanto parte da elite senhorial era analfabeta ou semiletrada.",
            "Concluir que essa evidência demoliu a pretensa 'superioridade intelectual' do colonizador branco sobre as populações negras, confirmando a alternativa D."
        ]
    })

    # Q50 -> E
    questions.append({
        "num": 50,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "axe-hálito-de-vida-cosmologia-oral",
        "enunciado": "Na filosofia e espiritualidade de matriz africana, o conceito de *Axé* (ou *Inquice* / *Nguzu* nas tradições bantos) não constitui apenas uma saudação festiva, mas um princípio cósmico fundamental que designa:",
        "opts": {
            "a": "Uma quantia monetária em dinheiro exigida por sacerdotes para realização de batizados privados.",
            "b": "O registro cartorial obrigatório de propriedades de terra perante o Ministério da Agricultura.",
            "c": "O armamento bélico de ferro utilizado pelos reis de Gana nas travessias pelo deserto do Saara.",
            "d": "A condenação moral perpétua aplicada contra membros da comunidade que descumprem ordens da corte.",
            "e": "A energia vital, o poder de realização e a força criadora presente em todos os elementos da natureza, nos seres vivos e na palavra sagrada, que precisa ser continuamente alimentada e compartilhada através de ritos comunitários."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Definir a categoria filosófica de Axé: a substância vital, invisível e dinâmica que sustenta o universo, circula entre os corpos, alimentos, águas e folhas sagradas.",
            "Examinar a função ritual: o Axé não é propriedade individual; é cultivado coletivamente no terreiro através dos cantos, dos toques de atabaque e da partilha comunitária de alimentos.",
            "Confirmar que o Axé é a energia vital e existencial que alimenta a resistência cultural afro-brasileira, confirmando a alternativa E."
        ]
    })

    # Q51 -> A
    questions.append({
        "num": 51,
        "habilidade": "EM13CHS502",
        "dificuldade": "dificil",
        "objeto": "prosodia-brasileira-melodia-africana",
        "enunciado": "O filólogo brasileiro Yeda Pessoa de Castro, em suas investigações sobre a influência africana no português brasileiro, sustenta que o ritmo 'cantado', a entonação melódica e a riqueza expressiva da língua falada no Brasil derivam diretamente do contato interlinguístico com as línguas bantos e iorubás. Esse processo comprova que:",
        "opts": {
            "a": "O português do Brasil não é uma mera reprodução estéril da norma de Lisboa, mas uma nova criação linguística civilizatória forjada pelo contato diaspórico africano que revolucionou a fala de toda a sociedade.",
            "b": "As línguas africanas desapareceram sem deixar nenhum traço fonético ou rítmico no falar urbano moderno.",
            "c": "O sotaque brasileiro é derivado exclusivamente da imitação de marinheiros britânicos que desembarcaram em Santos em 1900.",
            "d": "A influência africana limitou-se ao vocabulário culinário sem alterar a estrutura melódica das orações.",
            "e": "A gramática do português falado em Salvador permaneceu rigorosamente intocada desde o século XII."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Compreender a sociolinguística da formação nacional: milhões de falantes africanos e seus filhos foram as amas, carpinteiros, cozinheiras e mineradores que educaram e modelaram a linguagem diária.",
            "Identificar os legados estruturais: a suavização de consoantes duras, a musicalidade síncope da pronúncia e a expressividade de interjeições e vocábulos corporais.",
            "Concluir que o português brasileiro é um monumento linguístico afrodiaspórico de resistência e mestiçagem criativa, validando a alternativa A."
        ]
    })

    # Q52 -> B
    questions.append({
        "num": 52,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "sincretismo-como-troca-simbolica-bidirecional",
        "enunciado": "Ao analisar a dinâmica do sincretismo religioso entre os santos católicos e os orixás, historiadores contemporâneos advertem que a troca simbólica não operou apenas no sentido de 'disfarçar o orixá de santo', mas provocou também a africanização de práticas católicas populares no Brasil. Como evidência dessa transformação bidirecional, cita-se:",
        "opts": {
            "a": "A proibição do uso de flores brancas e de velas em procissões católicas pelo bispado de Olinda.",
            "b": "A tradicional Lavagem das Escadarias da Igreja do Bonfim em Salvador, onde o santo católico (Senhor do Bonfim) é homenageado por baianas vestidas de branco através de águas de cheiro e ritos associados diretamente a Oxalá.",
            "c": "A substituição total de todas as hóstias de trigo por fatias de pão de queijo mineiro em missas dominicais.",
            "d": "A demolição de catedrais barrocas para construção exclusiva de pirâmides funerárias núbias.",
            "e": "A leitura obrigatória de manuais de direito muçulmano durante celebrações de batizado católico."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Compreender o caráter bidirecional da cultura: as matrizes não apenas se defendem, elas contaminam e reinventam o próprio opressor.",
            "Examinar o ritual das Águas de Oxalá e a Lavagem do Bonfim: o rito católico oficial foi impregnado pelo axé, pelas vestes de crioula, pela água de cheiro de alfazema e pelo respeito ao senhor da criação iorubá (Oxalá).",
            "Confirmar que o catolicismo popular brasileiro foi profundamente transformado e reencantado pela sensibilidade religiosa africana, validando a alternativa B."
        ]
    })

    # Q53 -> C
    questions.append({
        "num": 53,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "familia-escrava-parentesco-ficticio-diaspora",
        "enunciado": "Pesquisas em micro-história da escravidão no Brasil (como os trabalhos de Robert Slenes e Sheila de Castro Faria) desmistificaram a ideia antiga de que os africanos escravizados eram incapazes de constituir laços familiares duradouros. Essas investigações revelaram que:",
        "opts": {
            "a": "Os escravizados celebravam contratos de casamento registrados compulsoriamente perante tabeliães de Londres.",
            "b": "Os senhores de engenho incentivavam a partilha igualitária de todas as terras férteis entre casais alforriados.",
            "c": "Mesmo sob o perigo constante da venda forçada e da separação violenta de parentes pelos senhores, as populações escravizadas recriaram famílias extensas e redes de parentesco ritual e simbólico (*padrinhos*, *malungos* e compadrio), essenciais à solidariedade comunitária.",
            "d": "A família escrava era uma cópia estrita dos núcleos monogâmicos nucleares da burguesia puritana suíça.",
            "e": "Nenhum escravizado teve autorização legal para manter laços afetivos com filhos ou companheiras no cativeiro."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Superar o preconceito da historiografia tradicional (Gilberto Freyre) que via o cativo em estado de promiscuidade caótica sem vida familiar estável.",
            "Examinar a evidência empírica documental dos registros paroquiais: formação de casais de longa duração, redes de compadrio que protegiam crianças órfãs e apropriação do batismo para construir alianças protetivas.",
            "Confirmar que a família e as redes de parentesco ritual foram trincheiras fundamentais de resistência e humanização no interior da senzala, validando a alternativa C."
        ]
    })

    # Q54 -> D
    questions.append({
        "num": 54,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "patrimonializacao-capoeira-unesco",
        "enunciado": "A Roda de Capoeira e o Ofício dos Mestres de Capoeira foram declarados Patrimônio Cultural Imaterial da Humanidade pela UNESCO em 2014. No plano da memória histórica e da justiça reparatória internacional, esse reconhecimento consagra:",
        "opts": {
            "a": "A superioridade das artes marciais orientais sobre quaisquer manifestações acrobáticas do Ocidente.",
            "b": "A proibição da prática de capoeira fora dos limites geográficos do estado da Bahia.",
            "c": "A conversão da capoeira em disciplina de treinamento militar para guerras químicas e biológicas.",
            "d": "A consagração internacional de uma criação afro-brasileira forjada na luta contra a escravidão, reconhecendo seu valor universal como símbolo de dignidade, diálogo intercultural e resistência antirracista secular.",
            "e": "A exigência de que todos os capoeiristas do mundo se filiem compulsoriamente a partidos políticos de Genebra."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Relembrar a trajetória histórica da capoeira: criminalizada no Código Penal de 1890, reprimida violentamente pela polícia republicana com prisões e desterro para Fernando de Noronha.",
            "Analisar o processo de virada e consagração: de crime legalizado pelo Estado racista a patrimônio imaterial da humanidade pela UNESCO.",
            "Confirmar que essa titulação internacional atesta o poder emancipatório e civilizatório universal da cultura afro-brasileira, validando a alternativa D."
        ]
    })

    # Q55 -> E
    questions.append({
        "num": 55,
        "habilidade": "EM13CHS502",
        "dificuldade": "dificil",
        "objeto": "diaspora-e-polifonia-literatura-machado-lima-gonzalez",
        "enunciado": "Na formação do pensamento social e literário brasileiro, intelectuais afrodescendentes (como Machado de Assis, Lima Barreto e Lélia Gonzalez) utilizaram a ironia, a denúncia das contradições de classe e a valorização da polifonia popular para desmascarar o racismo da sociedade brasileira. Essa linhagem intelectual comprova que:",
        "opts": {
            "a": "Os autores negros brasileiros limitaram-se a reproduzir sem questionamento as teses do determinismo biológico europeu.",
            "b": "A literatura brasileira do século XIX foi produzida exclusivamente por nobres portugueses recém-desembarcados.",
            "c": "A intelectualidade negra desconhecia as normas cultas e escrevia apenas em línguas ágrafas sem circulação pública.",
            "d": "O pensamento crítico sobre a escravidão foi formulado unicamente por políticos monarquistas do Partido Conservador.",
            "e": "O pensamento crítico afrodiaspórico ocupou o centro da elaboração dos mais sofisticados diagnósticos sociológicos e estéticos da modernidade brasileira, interrogando as violências da exclusão e afirmando a cidadania plena."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Resgatar o protagonismo da intelectualidade negra: Machado de Assis fundou a Academia Brasileira de Letras; Lima Barreto dissecou a República dos bacharéis racistas; Lélia Gonzalez fundou o feminismo negro afro-latino-americano.",
            "Analisar a originalidade de suas abordagens: examinar a formação nacional não pela ótica senhorial idílica, mas pelas contradições reais da herança escravocrata e do racismo velado.",
            "Concluir que a agência intelectual afrodiaspórica é a espinha dorsal da autêntica consciência crítica brasileira, confirmando a alternativa E."
        ]
    })

    # Q56 -> A
    questions.append({
        "num": 56,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "estatuto-igualdade-racial-reparacao-historica",
        "enunciado": "A promulgação da Lei nº 12.288/2010 (Estatuto da Igualdade Racial) representou a consolidação de décadas de mobilização do Movimento Negro brasileiro no campo legislativo. Do ponto de vista dos direitos humanos e da justiça distributiva, o Estatuto inova ao:",
        "opts": {
            "a": "Reconhecer a existência do racismo estrutural no Brasil e instituir a obrigatoriedade de políticas públicas de ações afirmativas destinadas a reparar desigualdades históricas no acesso à educação, saúde, terra e emprego.",
            "b": "Declarar que a miscigenação racial eliminou automaticamente todas as disparidades de renda entre brancos e negros no país.",
            "c": "Proibir que universidades públicas adotem critérios de reserva de vagas para candidatos cotistas negros e indígenas.",
            "d": "Restringir a proteção legal aos cidadãos que comprovem fluência em línguas da África Ocidental.",
            "e": "Revogar as disposições da Constituição de 1988 sobre a titulação definitiva de terras de comunidades quilombolas."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Compreender a inovação jurídica do Estatuto da Igualdade Racial: superação definitiva da falácia do mito da democracia racial.",
            "Examinar as obrigações estatais: não basta condenar o racismo como crime individual; o Estado tem o dever ativo de promover ações afirmativas reparatórias de igualdade material de oportunidades.",
            "Confirmar que o Estatuto é ferramenta jurídica essencial na consolidação da cidadania da população negra no Brasil contemporâneo, validando a alternativa A."
        ]
    })

    # Q57 -> B
    questions.append({
        "num": 57,
        "habilidade": "EM13CHS201",
        "dificuldade": "dificil",
        "objeto": "transmissao-fitoterapica-terreiros-farmacia-ancestral",
        "enunciado": "Nas comunidades tradicionais de terreiro, o conhecimento e o manuseio das folhas sagradas (*ewé*) constituem uma sofisticada tecnologia farmacológica e cosmológica ancestral, sob a responsabilidade do sacerdote *Babalaô* ou *Ossaim*. A conservação dessa sabedoria botânica demonstra que:",
        "opts": {
            "a": "Os povos escravizados desconheciam a flora brasileira e dependiam unicamente de comprimidos químicos trazidos da Europa.",
            "b": "A diáspora africana realizou um extraordinário trabalho científico de identificação botânica e aclimatação fitoterápica, associando plantas nativas brasileiras aos princípios ativos e rituais conhecidos nas florestas africanas originais.",
            "c": "O uso de folhas medicinais nos terreiros era expressamente proibido pela tradição litúrgica do candomblé de Angola.",
            "d": "As plantas sagradas eram utilizadas exclusivamente para a fabricação de venenos letais em plantações de café.",
            "e": "O saber botânico tradicional foi totalmente registrado em cartilhas impressas por companhias farmacêuticas suíças no século XVIII."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Analisar o desafio ecológico do africano transplantado: encontrar na flora desconhecida da Mata Atlântica e do Cerrado plantas equivalentes às folhas medicinais africanas ancestrais.",
            "Examinar a classificação das folhas sagradas: propriedades farmacológicas curativas (anti-inflamatórias, calmantes, digestivas) articuladas à sua energia cósmica sob regência de Ossaim.",
            "Confirmar que a etnobotânica dos terreiros é uma ciência viva de imenso valor ambiental e medicinal patrimonial, validando a alternativa B."
        ]
    })

    # Q58 -> C
    questions.append({
        "num": 58,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "comparacao-diaspora-brasil-vs-eua-segregacao",
        "enunciado": "Ao comparar a experiência da diáspora africana no Brasil com a dos Estados Unidos no período pós-abolição, historiadores identificam profundas distinções na gestão das hierarquias raciais: enquanto nos Estados Unidos instituiu-se o regime formal de segregação legal (Leis Jim Crow), no Brasil pós-1888:",
        "opts": {
            "a": "Todos os afro-brasileiros receberam lotes de terra agricultáveis e indenizações financeiras do tesouro imperial.",
            "b": "O Estado baniu imediatamente a imigração europeia subsidiada para priorizar o emprego formal dos trabalhadores negros libertos.",
            "c": "Consolidou-se a ideologia da democracia racial e do branqueamento da população, na qual a discriminação racial operava de forma estrutural, sutil e não formalizada na lei escrita, dificultando a mobilização coletiva e naturalizando as desigualdades sociais.",
            "d": "O Movimento Negro assumiu o controle imediato do Senado e elegeu sucessivos presidentes negros na República Velha.",
            "e": "Foi criado um sistema obrigatório de escolas separadas por cor de pele com muros de alvenaria em todas as cidades."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Contrastar os dois modelos raciais pós-abolição: o modelo de segregação legal norte-americano (onde a 'linha de cor' era explícita e jurídica) e o modelo brasileiro.",
            "Analisar a especificidade brasileira: o mito da 'democracia racial' e o projeto de branqueamento eugenista, que mascaravam a segregação real sob o manto da harmonia, excluindo os negros do mercado formal e da posse da terra sem declarar a segregação nas leis.",
            "Concluir que essa dissimulação ideológica tornou a denúncia e o combate ao racismo no Brasil desafios sociopolíticos singularmente complexos, validando a alternativa C."
        ]
    })

    # Q59 -> D
    questions.append({
        "num": 59,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "patrimonio-vivo-grios-mestres-cultura-popular",
        "enunciado": "A política de proteção aos 'Mestres de Saberes e Griôs da Cultura Tradicional', apoiada por leis culturais contemporâneas no Brasil, baseia-se na compreensão de que os guardiões da tradição oral representam um 'patrimônio humano vivo'. Esse conceito fundamenta-se na evidência de que:",
        "opts": {
            "a": "Livros impressos em papel são indestrutíveis e dispensam o diálogo com pessoas idosas de comunidades tradicionais.",
            "b": "As histórias cantadas por mestres populares possuem valor inferior às teorias formuladas em universidades estrangeiras.",
            "c": "O patrimônio imaterial só pode ser preservado através da gravação em fitas cassete sem contato humano com novas gerações.",
            "d": "A perda de um mestre tradicional ou ancião equivale à queima irreparável de uma biblioteca viva de memórias, saberes médicos, cantos sagrados e valores éticos indispensáveis à continuidade civilizatória dos povos diaspóricos.",
            "e": "A legislação visa confinar os anciãos de terreiros em asilos públicos afastados dos centros urbanos."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Relembrar a clássica frase de Amadou Hampâté Bâ na UNESCO: 'Na África, cada velho que morre é uma biblioteca que se queima'.",
            "Aplicar ao contexto das culturas de terreiro, quilombos e congadas brasileiras: o patrimônio imaterial reside na mente, no corpo, no gesto e na palavra viva dos mestres e griôs.",
            "Confirmar que valorizar, remunerar e salvaguardar a vida e a dignidade desses mestres é imperativo de sobrevivência da memória e da cidadania nacional, confirmando a alternativa D."
        ]
    })

    # Q60 -> E
    questions.append({
        "num": 60,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "sintese-diaspora-africana-transformacao-nacional",
        "enunciado": "A análise crítica da Diáspora Africana no Atlântico impõe uma profunda revisão teórica e histórica sobre a sociedade brasileira. Avalie as seguintes proposições sobre as contribuições e resistências dos povos africanos e seus descendentes no Brasil:\n\nI. A Diáspora Africana não se resumiu à exploração econômica do trabalho escravo, constituindo um extraordinário movimento de reinvenção cultural, linguística, tecnológica e religiosa no continente americano.\nII. A matriz banto exerceu influência profunda na construção do 'pretuguês', moldando a fonética, a prosódia e o vocabulário afetivo e cotidiano de todas as classes sociais brasileiras.\nIII. O sincretismo religioso representou a submissão voluntária e o abandono irreversível das cosmologias e ritos tradicionais africanos perante a Igreja Católica.\nIV. As manifestações religiosas de matriz africana (Candomblé, Umbanda, Tambor de Mina e Batuque) atuaram historicamente como núcleos de acolhimento comunitário, resistência política e empoderamento feminino.\n\nEstão corretas apenas as proposições:",
        "opts": {
            "a": "I e III.",
            "b": "II e III.",
            "c": "III e IV.",
            "d": "I, II e III.",
            "e": "I, II e IV."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Avaliar o item I: verdadeiro, pois a Diáspora Africana é um processo civilizatório de recriação identitária ativa e protagonismo histórico.",
            "Avaliar o item II: verdadeiro, fundamentado no conceito de pretuguês de Lélia Gonzalez e na vasta penetração do léxico e da fonologia banto na língua portuguesa falada no Brasil.",
            "Avaliar o item III: falso, pois o sincretismo foi uma manobra estratégica e tática de camuflagem e resistência para preservar os cultos aos orixás e inquices diante da violência repressiva e inquisitorial.",
            "Avaliar o item IV: verdadeiro, haja vista a histórica liderança matrifocal das Iyalorixás e o papel dos terreiros como espaços comunitários de liberdade e dignidade. Logo, I, II e IV estão corretas, confirmando a alternativa E."
        ]
    })

    # Montar arquivo markdown
    md = [header]

    for q in questions:
        num = q["num"]
        hab = q["habilidade"]
        dif = q["dificuldade"]
        obj = q["objeto"]
        
        if num == 21:
            md.append("\n## Nível Intermediário (Questões 21-40)\n")
        elif num == 41:
            md.append("\n## Nível Difícil (Questões 41-60)\n")
            
        md.append(f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: {obj} -->")
        md.append(f"### Questão {num}\n")
        md.append(f"{q['enunciado']}\n")
        
        opts = q["opts"]
        for opt_letter in ["a", "b", "c", "d", "e"]:
            md.append(f"{opt_letter}) {opts[opt_letter]}")
        md.append("")
        
        gab = q["gabarito"].lower()
        md.append(f"**Gabarito:** {gab}\n")
        
        if dif in ["basico", "intermediario"]:
            md.append(f"**Resolução:** {q['resolucao']}\n")
        else:
            md.append("**Resolução Detalhada:**")
            for idx, etapa in enumerate(q["resolucao_etapas"], 1):
                md.append(f"- **Etapa {idx}:** {etapa}")
            md.append("")

    # Referências
    md.append("""## Referências

- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Educação é a Base*. Brasília: MEC/SEB, 2018.
- BRASIL. *Lei nº 10.639, de 9 de janeiro de 2003*. Estabelece a obrigatoriedade da temática "História e Cultura Afro-Brasileira" no currículo oficial da rede de ensino. Brasília: Presidência da República, 2003.
- CASTRO, Yeda Pessoa de. *Falares Africanos na Bahia: Um Vocabulário Afro-Brasileiro*. Rio de Janeiro: Topbooks; Academia Brasileira de Letras, 2001.
- GILROY, Paul. *O Atlântico Negro: Modernidade e Dupla Consciência*. São Paulo: Editora 34; Rio de Janeiro: Universidade Candido Mendes, 2001.
- GONZALEZ, Lélia. *Por um Feminismo Afro-Latino-Americano: Ensaios, Intervenções e Diálogos*. Rio de Janeiro: Zahar, 2020.
- LOPES, Nei. *Dicionário Banto do Brasil*. Rio de Janeiro: Prefeitura da Cidade do Rio de Janeiro, 1996.
- PRANDI, Reginaldo. *Segredos Guardados: Orixás na Alma Brasileira*. São Paulo: Companhia das Letras, 2005.
- VERGER, Pierre Fatumbi. *Fluxo e Refluxo do Tráfico de Escravos entre o Golfo do Benin e a Bahia de Todos os Santos: Dos Séculos XVII a XIX*. São Paulo: Corrupio, 1987.
""")

    return "\n".join(md)

if __name__ == "__main__":
    content = build_content()
    with open("temp_draft_c39.md", "w", encoding="utf-8") as f:
        f.write(content)
    print("Rascunho temp_draft_c39.md gerado com sucesso!")

# -*- coding: utf-8 -*-
"""
Gerador de 60 Exercícios - História EM - Capítulo 36
Objeto de Conhecimento: Teoria da História, Memória, Fontes e a Desconstrução do Eurocentrismo
"""

def build_content():
    header = """---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "Os Fundamentos da Produção do Conhecimento Histórico: A História como Campo Científico em Disputa; A Crítica ao Modelo Positivista e Eurocêntrico Tradicional (Que divide a história universal a partir de marcos europeus: Idade Antiga, Média, Moderna e Contemporânea); A Escola dos Annales e a História Social: Múltiplas Temporalidades (Braudel: Tempo Curto, Médio e Longa Duração); A Diversidade de Fontes Históricas: Orais, Escritas, Iconográficas, Arqueológicas e Digitais; Memória Coletiva, Patrimônio Material e Imaterial e os Silenciamentos Históricos Intencionais."
ebook_fonte: "em-his-c36-epistemologias-historicas-memoria-fontes-critica-eurocentrismo.md"
habilidades: "EM13CHS101, EM13CHS102, EM13CHS106, EM13CHS601"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# Exercícios: Teoria da História, Memória, Fontes e Crítica ao Eurocentrismo

## Nível Básico (Questões 1-20)
"""

    questions = []

    # -------------------------------------------------------------
    # BÁSICO (1 a 20) - gabaritos alternando ciclo A, B, C, D, E
    # -------------------------------------------------------------
    # Q1 -> A
    questions.append({
        "num": 1,
        "habilidade": "EM13CHS101",
        "dificuldade": "basico",
        "objeto": "definicao-historia-marc-bloch",
        "enunciado": "Em sua obra clássica *Apologia da História ou O Ofício de Historiador*, Marc Bloch definiu a História como a ciência dos homens no tempo. A utilização da palavra 'homens' no plural fundamenta-se na seguinte concepção metodológica:",
        "opts": {
            "a": "O sujeito central da investigação histórica é a coletividade humana e suas relações sociais e culturais, superando a visão restrita aos grandes indivíduos isolados.",
            "b": "A narrativa histórica deve concentrar-se exclusivamente nos líderes masculinos que comandaram exércitos nas principais guerras mundiais.",
            "c": "O ofício do pesquisador resume-se a arquivar documentos oficiais emitidos por autoridades governamentais soberanas.",
            "d": "A análise temporal limita-se ao registro cronológico de datas e marcos comemorativos das nações europeias.",
            "e": "Os estudos humanos devem ignorar transformações cotidianas para registrar apenas tratados jurídicos de paz."
        },
        "gabarito": "a",
        "resolucao": "Para Marc Bloch e a tradição dos Annales, 'homens' no plural designa as sociedades humanas em sua totalidade e complexidade coletiva, recusando a personalização elitista da história baseada apenas em heróis ou monarcas isolados."
    })

    # Q2 -> B
    questions.append({
        "num": 2,
        "habilidade": "EM13CHS101",
        "dificuldade": "basico",
        "objeto": "escola-metodica-positivismo-ranke",
        "enunciado": "A corrente metódica ou positivista do século XIX, representada por autores como Leopold von Ranke, postulava que o papel do historiador consistia em:",
        "opts": {
            "a": "Interrogar criticamente os monumentos a partir das aflições e problemáticas de seu próprio presente.",
            "b": "Relatar os fatos passados tal como eles realmente aconteceram, sustentando a premissa de uma neutralidade total do observador.",
            "c": "Valorizar a tradição oral dos camponeses como fonte primária exclusiva para a reconstrução social.",
            "d": "Interpretar as mentalidades religiosas por meio da ficção literária e de crenças populares antigas.",
            "e": "Elaborar hipóteses interdisciplinares em diálogo constante com a Geografia e a Antropologia."
        },
        "gabarito": "b",
        "resolucao": "O modelo positivista e metódico oitocentista defendia a ilusão de neutralidade absoluta e objetividade pura do pesquisador, pretendendo mostrar o passado 'tal como ele realmente aconteceu' (wie es eigentlich gewesen) por meio de documentos estatais."
    })

    # Q3 -> C
    questions.append({
        "num": 3,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "escola-dos-annales-fundacao-1929",
        "enunciado": "A fundação da revista *Annales d'histoire économique et sociale* em 1929, por Marc Bloch e Lucien Febvre, promoveu uma transformação teórica conhecida como:",
        "opts": {
            "a": "A consagração definitiva da história factual e narrativa centrada exclusivamente em guerras mundiais.",
            "b": "O banimento do diálogo com outras ciências humanas, como a Sociologia, a Economia e a Geografia.",
            "c": "A substituição da história-narrativa pela história-problema, formulada a partir de inquietações do pesquisador no presente.",
            "d": "O fechamento do conceito de documento histórico, restringindo-o a tratados diplomáticos e decretos em pergaminho.",
            "e": "A reafirmação da cronologia bíblica como único parâmetro temporal válido para o estudo das civilizações."
        },
        "gabarito": "c",
        "resolucao": "A Escola dos Annales superou a mera crônica factual ao propor a 'história-problema': o historiador não é um compilador passivo de fatos, mas aquele que interroga o passado a partir de problemas formulados no presente."
    })

    # Q4 -> D
    questions.append({
        "num": 4,
        "habilidade": "EM13CHS106",
        "dificuldade": "basico",
        "objeto": "critica-ao-eurocentrismo-periodizacao",
        "enunciado": "A divisão da história universal no esquema quadripartite (Idade Antiga, Média, Moderna e Contemporânea) é objeto de críticas teóricas contemporâneas porque:",
        "opts": {
            "a": "Utiliza critérios originários exclusivamente das civilizações nativas das Américas pré-colombianas.",
            "b": "Contempla com o mesmo rigor temporal as dinâmicas sociais da Ásia, da África e da Oceania.",
            "c": "Elimina qualquer referência a acontecimentos ocorridos no continente europeu ocidental.",
            "d": "Generaliza marcos cronológicos locais da Europa Ocidental como se fossem referências válidas para toda a humanidade.",
            "e": "Exclui marcos políticos de grande relevância como a Revolução Francesa e a queda de Roma."
        },
        "gabarito": "d",
        "resolucao": "A divisão tradicional é eurocêntrica porque toma eventos específicos da Europa Ocidental (queda de Roma em 476, tomada de Constantinopla em 1453, Revolução Francesa em 1789) e os projeta como marcos universais obrigatórios para todos os continentes."
    })

    # Q5 -> E
    questions.append({
        "num": 5,
        "habilidade": "EM13CHS106",
        "dificuldade": "basico",
        "objeto": "desconstrucao-termo-pre-historia",
        "enunciado": "O uso tradicional da categoria 'Pré-História' para classificar períodos anteriores ao surgimento da escrita alfabética reflete uma limitação teórica por:",
        "opts": {
            "a": "Reconhecer que os fósseis e pinturas rupestres são as únicas fontes históricas dignas de credibilidade.",
            "b": "Destacar a superioridade estética e cultural das primeiras comunidades caçadoras e coletoras.",
            "c": "Provar que sociedades sem Estado organizado eram imunes a conflitos e contradições internas.",
            "d": "Considerar a tradição oral como o instrumento de comunicação mais perfeito da história humana.",
            "e": "Sustentar a concepção preconceituosa de que povos ágrafos não possuíam história nem capacidade de transformação temporal."
        },
        "gabarito": "e",
        "resolucao": "O conceito tradicional de 'Pré-História' baseava-se no preconceito grafocêntrico de que só há história onde há escrita oficial, desqualificando sociedades ágrafas ricas em memória, técnica e tradição oral."
    })

    # Q6 -> A
    questions.append({
        "num": 6,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "alargamento-fontes-documentais",
        "enunciado": "Com a renovação historiográfica do século XX, o conceito de fonte histórica foi ampliado significativamente. Atualmente, considera-se fonte histórica legítima:",
        "opts": {
            "a": "Qualquer vestígio material, sonoro, oral, visual ou escrito produzido pela atividade humana ao longo do tempo.",
            "b": "Exclusivamente documentos em papel lavrados em cartórios públicos ou ministérios de Estado.",
            "c": "Apenas tratados internacionais de paz assinados por chefes de Estado reconhecidos pela diplomacia.",
            "d": "Somente monumentos comemorativos erguidos em praças públicas de capitais metropolitanas.",
            "e": "Relatos de batalhas militares descritos em memórias autobiográficas de generais de elite."
        },
        "gabarito": "a",
        "resolucao": "A renovação dos Annales e da história social estabeleceu que todo vestígio deixado pelos seres humanos — ferramentas, ossos, canções, imagens, cartas, utensílios de cozinha — constitui matéria-prima para a pesquisa histórica."
    })

    # Q7 -> B
    questions.append({
        "num": 7,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "historia-oral-testemunhos",
        "enunciado": "A utilização metódica da História Oral, por meio de entrevistas gravadas com testemunhas de acontecimentos pretéritos, tem como principal contribuição historiográfica:",
        "opts": {
            "a": "Substituir a necessidade de verificação empírica e arquivística pela crença cega em memórias individuais.",
            "b": "Dar voz a sujeitos e grupos historicamente subalternizados que raramente tiveram acesso à produção de documentos escritos oficiais.",
            "c": "Eliminar o uso de fontes escritas, declaradas obsoletas em face do avanço da tecnologia fonográfica.",
            "d": "Comprovar que memórias individuais reproduzem com exatidão matemática a verdade factual dos fatos.",
            "e": "Restringir o trabalho de pesquisa de campo aos depoimentos concedidos por diplomatas e reis."
        },
        "gabarito": "b",
        "resolucao": "A História Oral permite resgatar as experiências, sensibilidades e visões de mundo de trabalhadores rurais, operários, mulheres e minorias sociais que não deixaram registros nos arquivos oficiais do Estado."
    })

    # Q8 -> C
    questions.append({
        "num": 8,
        "habilidade": "EM13CHS101",
        "dificuldade": "basico",
        "objeto": "critica-documental-metodologia",
        "enunciado": "No trabalho cotidiano do historiador, a chamada 'crítica documental' tem como objetivo fundamental:",
        "opts": {
            "a": "Aceitar o conteúdo literal de qualquer texto antigo como reflexo neutro e inquestionável da verdade.",
            "b": "Descartar imediatamente qualquer fonte produzida por governos autoritários ou corporações religiosas.",
            "c": "Interrogar a autoria, os propósitos, o contexto social e os eventuais silêncios intencionais presentes no documento.",
            "d": "Corrigir os erros gramaticais de pergaminhos para adaptá-los à ortografia oficial do século XXI.",
            "e": "Transformar a investigação histórica em julgamento moral voltado à condenação póstuma de agentes históricos."
        },
        "gabarito": "c",
        "resolucao": "A crítica documental consiste em não tomar o documento como verdade acabada, analisando as condições materiais de sua produção, a identidade do autor, seus interesses e o que ele deliberadamente silenciou."
    })

    # Q9 -> D
    questions.append({
        "num": 9,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "fernand-braudel-tempo-curto",
        "enunciado": "Ao conceituar as diferentes temporalidades históricas em sua obra sobre o Mediterrâneo, Fernand Braudel associou o 'tempo curto' a:",
        "opts": {
            "a": "Grandes ciclos de transformação climática e geológica que demandam milênios para se consolidar.",
            "b": "Flutuações econômicas decenais que orientam preços de mercadorias no mercado internacional.",
            "c": "Estruturas agrárias feudais e mentalidades religiosas que permanecem inalteradas durante séculos.",
            "d": "Acontecimentos imediatos, como batalhas militares, eleições e atos de governantes, comparados à espuma na superfície das ondas.",
            "e": "Sistemas de parentesco e costumes matrimoniais tradicionais de comunidades camponesas isoladas."
        },
        "gabarito": "d",
        "resolucao": "O tempo curto (tempo do acontecimento) refere-se ao fato imediato e passageiro, como uma medida legislativa ou uma troca de governantes, visível mas impulsionado por forças conjunturais e estruturais mais profundas."
    })

    # Q10 -> E
    questions.append({
        "num": 10,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "fernand-braudel-longa-duracao",
        "enunciado": "Na teoria de Fernand Braudel, a 'longa duração' corresponde à temporalidade histórica caracterizada por:",
        "opts": {
            "a": "Notícias sensacionalistas publicadas em periódicos diários durante crises financeiras passageiras.",
            "b": "Discursos parlamentares efetuados durante a votação de leis orçamentárias anuais em repúblicas liberais.",
            "c": "Mudanças no secretariado de ministérios ocorridas logo após a posse de novos governantes.",
            "d": "Oscilações de curto prazo nas taxas de juros de instituições bancárias metropolitanas.",
            "e": "Estruturas sociais, mentais e geográficas muito lentas, que persistem e se transformam ao longo de séculos ou milênios."
        },
        "gabarito": "e",
        "resolucao": "A longa duração braudeliana foca as estruturas de extrema lentidão: relação da sociedade com a geografia, sistemas agrários e mentalidades coletivas que resistem à passagem de séculos."
    })

    # Q11 -> A
    questions.append({
        "num": 11,
        "habilidade": "EM13CHS106",
        "dificuldade": "basico",
        "objeto": "longa-duracao-exemplo-brasileiro",
        "enunciado": "Um exemplo clássico de estrutura histórica de longa duração no Brasil contemporâneo pode ser identificado:",
        "opts": {
            "a": "Na persistência do racismo estrutural e na histórica concentração fundiária herdada do período colonial escravista.",
            "b": "Na alternância rotineira de mandatos de prefeitos municipais a cada ciclo eleitoral regular de quatro anos.",
            "c": "Na oscilação sazonal de preços de produtos agrícolas no varejo provocada por secas pontuais de verão.",
            "d": "Na edição semanal de decretos administrativos destinados a regular o trânsito em rodovias federais.",
            "e": "Nas manifestações estudantis de rua que duram poucas horas em praças de grandes centros urbanos."
        },
        "gabarito": "a",
        "resolucao": "O racismo estrutural e a concentração da propriedade da terra são estruturas seculares da história brasileira: atravessaram a colônia, o império e a república, operando na longa duração."
    })

    # Q12 -> B
    questions.append({
        "num": 12,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "diferenca-historia-memoria",
        "enunciado": "A distinção teórica entre História e Memória reside no fato de que a memória coletiva caracteriza-se por:",
        "opts": {
            "a": "Ser um método científico infalível de verificação documental isento de quaisquer juízos de valor.",
            "b": "Ser afetiva, seletiva e ligada aos sentimentos e necessidades identitárias de um grupo no tempo presente.",
            "c": "Basear-se estritamente em cruzamentos estatísticos de arquivos criminais e dados demográficos do Estado.",
            "d": "Garantir a total imparcialidade na descrição cronológica de conflitos bélicos pretéritos.",
            "e": "Rejeitar símbolos, datas comemorativas e homenagens fúnebres no espaço público urbano."
        },
        "gabarito": "b",
        "resolucao": "Como apontam autores como Pierre Nora e Jacques Le Goff, a memória é afetiva, subjetiva, sagrada e atende a demandas do presente de grupos específicos, enquanto a história é investigação crítica e problematizadora."
    })

    # Q13 -> C
    questions.append({
        "num": 13,
        "habilidade": "EM13CHS106",
        "dificuldade": "basico",
        "objeto": "arqueologia-sambaquis-brasil",
        "enunciado": "Os sambaquis encontrados no litoral brasileiro (como o sítio da Tarioba, no Rio de Janeiro) constituem importantes fontes materiais porque demonstram:",
        "opts": {
            "a": "A ausência total de ocupação humana no território nacional antes da chegada das caravelas em 1500.",
            "b": "A existência de complexos sistemas fabris industriais movidos a vapor no período colonial primitivo.",
            "c": "A presença milenar de sociedades com práticas funerárias rituais e sofisticado aproveitamento de recursos marítimos.",
            "d": "A dependência exclusiva de registros em pergaminhos latinos para a compreensão de povos originários.",
            "e": "O isolamento absoluto das comunidades litorâneas em relação ao ambiente ecológico marítimo circundante."
        },
        "gabarito": "c",
        "resolucao": "Os sambaquis são montes artificiais de conchas que serviam a funções cerimoniais e funerárias, provando a presença de sociedades pré-cabralinas sofisticadas milênios antes da conquista portuguesa."
    })

    # Q14 -> D
    questions.append({
        "num": 14,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "trouillot-silenciamentos-historicos",
        "enunciado": "Em *Silenciando o Passado*, Michel-Rolph Trouillot sustenta que a produção de narrativas históricas é atravessada por relações de poder, ocorrendo o silenciamento quando:",
        "opts": {
            "a": "Historiadores acadêmicos concedem espaço equitativo a todas as classes sociais nos manuais escolares.",
            "b": "Bibliotecas públicas preservam igualmente os relatos orais de todas as comunidades excluídas.",
            "c": "Monumentos homenageiam prioritariamente figuras derrotadas em revoltas populares periféricas.",
            "d": "Grupos dominantes controlam a criação do fato, a preservação dos arquivos e a construção dos monumentos comemorativos.",
            "e": "Arquivos estatais são digitalizados e abertos integralmente para a consulta de cidadãos comuns."
        },
        "gabarito": "d",
        "resolucao": "Trouillot demonstra que o silêncio é produzido ativamente pelo poder em quatro momentos: ao registrar o fato, ao compor o arquivo público, ao escrever o relato historiográfico e ao erguer monumentos e memoriais."
    })

    # Q15 -> E
    questions.append({
        "num": 15,
        "habilidade": "EM13CHS106",
        "dificuldade": "basico",
        "objeto": "silenciamento-revolucao-haitiana",
        "enunciado": "A Revolução do Haiti (1791-1804), na qual escravizados derrotaram potências coloniais e fundaram uma república independente, foi silenciada pela historiografia eurocêntrica oitocentista porque:",
        "opts": {
            "a": "O movimento não deixou qualquer tipo de vestígio documental ou consequência militar relevante.",
            "b": "Os revolucionários haitianos optaram por manter intacta a monarquia absolutista francesa na ilha.",
            "c": "A ilha de Saint-Domingue pertencia aos Estados Unidos e não mantinha vínculos com impérios ultramarinos.",
            "d": "Os insurgentes adotaram a língua tupi e proibiram o contato comercial com nações ocidentais.",
            "e": "Desafiava a premissa racista ocidental ao demonstrar a plena capacidade de autodeterminação de homens e mulheres negros."
        },
        "gabarito": "e",
        "resolucao": "A Revolução Haitiana foi considerada impensável pelas elites ocidentais brancas e escravocratas, sendo silenciada nos manuais por destruir o mito da superioridade racial europeia e inspirar revoltas no restante das Américas."
    })

    # Q16 -> A
    questions.append({
        "num": 16,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "jacques-le-goff-memoria-poder",
        "enunciado": "O historiador Jacques Le Goff destacou que a posse e o controle da memória coletiva representam uma das principais ambições das classes dominantes em razão de:",
        "opts": {
            "a": "Permitir que os grupos no poder determinem o que deve ser lembrado e o que deve ser esquecido socialmente.",
            "b": "Impedir o avanço de métodos estatísticos aplicados à pesquisa de censos demográficos antigos.",
            "c": "Garantir a preservação fiel e integral das queixas formuladas pelas camadas operárias urbanas.",
            "d": "Assegurar que todas as línguas ágrafas regionais sejam ensinadas obrigatoriamente no sistema escolar.",
            "e": "Estimular o questionamento sistemático das façanhas de comandantes e generais fundadores da pátria."
        },
        "gabarito": "a",
        "resolucao": "Le Goff sintetiza que ser senhor da memória e do esquecimento é uma das maiores preocupações das classes dominantes, pois legitima a dominação no presente e orienta os projetos de futuro."
    })

    # Q17 -> B
    questions.append({
        "num": 17,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "walter-benjamin-escovar-historia",
        "enunciado": "A célebre exortação de Walter Benjamin para que os historiadores se dediquem a 'escovar a história a contrapelo' significa:",
        "opts": {
            "a": "Reescrever a trajetória das civilizações valorizando apenas as grandes construções de monarcas absolutos.",
            "b": "Romper a cumplicidade com os vencedores e examinar o passado sob a ótica dos sujeitos oprimidos e derrotados.",
            "c": "Restringir as investigações históricas aos tratados de paz selados em assembleias de nobres aristocratas.",
            "d": "Aceitar que o progresso técnico e econômico beneficia naturalmente todas as classes da sociedade.",
            "e": "Impedir que documentos de arquivos religiosos sejam lidos por pesquisadores leigos e universitários."
        },
        "gabarito": "b",
        "resolucao": "Escovar a história a contrapelo é recusar a celebração da história triunfalista dos vencedores, recuperando as dores, as resistências e as aspirações dos grupos que foram vencidos e massacrados pelos dominadores."
    })

    # Q18 -> C
    questions.append({
        "num": 18,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "maurice-halbwachs-quadros-sociais",
        "enunciado": "O conceito sociológico de 'quadros sociais da memória', formulado por Maurice Halbwachs, estabelece que:",
        "opts": {
            "a": "A memória humana é um ato puramente cerebral e genético, desvinculado de qualquer contato comunitário.",
            "b": "O esquecimento de acontecimentos históricos resulta unicamente de patologias cognitivas individuais.",
            "c": "As lembranças individuais são construídas e mantidas a partir do pertencimento a grupos sociais concretos, como família e classe.",
            "d": "Monumentos de pedra resistem mais à passagem do tempo do que arquivos de áudio gravados em fita magnética.",
            "e": "Apenas cidadãos alfabetizados e proprietários de imóveis são capazes de reter recordações do passado."
        },
        "gabarito": "c",
        "resolucao": "Halbwachs demonstrou que a memória individual depende de referências sociais compartilhadas (família, religião, trabalho, escola): lembramos porque nos situamos no interior de grupos sociais."
    })

    # Q19 -> D
    questions.append({
        "num": 19,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "patrimonio-material-imaterial",
        "enunciado": "A legislação brasileira e os organismos internacionais (como a UNESCO) classificam o patrimônio cultural em material e imaterial. Constitui exemplo de patrimônio imaterial:",
        "opts": {
            "a": "O conjunto de fortes e muralhas militares de pedra construídos no litoral durante a época colonial.",
            "b": "A coleção de moedas de prata e ouro cunhadas por casas de moeda do império português.",
            "c": "O edifício barroco de uma igreja setecentista erguida em uma cidade mineradora histórica.",
            "d": "Os saberes tradicionais do ofício das paneleiras de Goiabeiras e as celebrações do frevo pernambucano.",
            "e": "As pontas de flecha de sílex polido preservadas em gavetas de instituições museológicas públicas."
        },
        "gabarito": "d",
        "resolucao": "O patrimônio imaterial abrange saberes, modos de fazer, celebrações, festas, ritos e expressões orais transmitidas de geração em geração, como o frevo e as técnicas tradicionais das paneleiras."
    })

    # Q20 -> E
    questions.append({
        "num": 20,
        "habilidade": "EM13CHS101",
        "dificuldade": "basico",
        "objeto": "natureza-provisoria-conhecimento-historico",
        "enunciado": "A afirmação de que 'o conhecimento histórico é uma construção contínua e em permanente revisão' sustenta-se pelo fato de que:",
        "opts": {
            "a": "Fatos passados mudam fisicamente de lugar a cada década devido a transformações da crosta terrestre.",
            "b": "Relatos de arquivos antigos perdem a validade legal após completarem cinquenta anos de sigilo judicial.",
            "c": "Trabalhos de historiadores aposentados são descartados compulsoriamente por comissões estatais.",
            "d": "Fontes primárias escritas em latim revelam-se incompreensíveis para leitores e tradutores modernos.",
            "e": "O surgimento de novos problemas no presente e a descoberta de novas fontes provocam releituras constantes do passado."
        },
        "gabarito": "e",
        "resolucao": "A História não é um rol de dogmas imutáveis, mas uma ciência viva: as transformações do presente, o acesso a novos documentos e a entrada de novos atores sociais na cena pública provocam novas interpretações científicas."
    })

    # -------------------------------------------------------------
    # INTERMEDIÁRIO (21 a 40) - gabaritos ciclo A, B, C, D, E
    # -------------------------------------------------------------
    # Q21 -> A
    questions.append({
        "num": 21,
        "habilidade": "EM13CHS101",
        "dificuldade": "intermediario",
        "objeto": "confronto-metodico-annales",
        "enunciado": "Ao comparar o modelo positivista da Escola Metódica oitocentista com as inovações introduzidas pela Escola dos Annales a partir de 1929, verifica-se uma profunda mudança de perspectiva caracterizada pela:",
        "opts": {
            "a": "Superação do fetiche pelo documento oficial do Estado escrito em papel em prol da diversidade universal de vestígios e da história-problema.",
            "b": "Restrição das análises históricas aos aspectos militares e diplomáticos negociados pelas monarquias ocidentais.",
            "c": "Afirmação incontestável de que os fatos pretéritos possuem voz própria independente das perguntas elaboradas pelo pesquisador.",
            "d": "Adoção de cronologias puramente lineares que descartam influências de ciclos econômicos ou demográficos.",
            "e": "Subordinação da pesquisa acadêmica aos preceitos teológicos medievais vigentes no catolicismo renascentista."
        },
        "gabarito": "a",
        "resolucao": "Enquanto o positivismo cultuava o documento escrito emanado do poder do Estado e a crônica factual, os Annales estabeleceram que o historiador constrói seu problema e utiliza qualquer tipo de vestígio humano como evidência científica."
    })

    # Q22 -> B
    questions.append({
        "num": 22,
        "habilidade": "EM13CHS106",
        "dificuldade": "intermediario",
        "objeto": "tempo-historico-multiplas-temporalidades",
        "enunciado": "O postulado das 'múltiplas temporalidades', central para a desconstrução da historiografia eurocêntrica, propõe compreender que:",
        "opts": {
            "a": "Apenas as sociedades detentoras de escrita alfabética vivenciam transformações cronológicas no tempo real.",
            "b": "Diferentes povos e culturas desenvolvem suas próprias lógicas de tempo, recusando uma linha evolutiva unilinear e homogênea centrada no Ocidente.",
            "c": "O calendário gregoriano representa o único método racional aceito pelas ciências naturais para mensurar a ação humana.",
            "d": "A passagem das horas em comunidades indígenas ocorre em ritmo biologicamente mais acelerado do que nas metrópoles industriais.",
            "e": "Todas as civilizações do globo estavam necessariamente no mesmo estágio produtivo durante o colapso de Roma em 476."
        },
        "gabarito": "b",
        "resolucao": "A ideia de múltiplas temporalidades rompe com a imposição de um tempo linear universal eurocêntrico, reconhecendo que cada sociedade tem seus ritmos próprios de permanência, transformação e concepção de passado e futuro."
    })

    # Q23 -> C
    questions.append({
        "num": 23,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "interdisciplinaridade-annales",
        "enunciado": "A Escola dos Annales revolucionou a escrita da história ao instituir o diálogo permanente com outras disciplinas das Ciências Humanas. Essa abordagem interdisciplinar permitiu aos historiadores:",
        "opts": {
            "a": "Abandonar completamente o trabalho de campo em arquivos para priorizar a pura especulação conceitual.",
            "b": "Substituir a análise crítica de fontes documentais por fórmulas matemáticas abstratas de mercado de ações.",
            "c": "Investigar fenômenos complexos, como curvas de mortalidade, mentalidades religiosas e redes de parentesco, articulando Geografia, Sociologia e Economia.",
            "d": "Submeter a validação dos fatos sociais à verificação física em laboratórios de química inorgânica.",
            "e": "Declarar irrelevantes as lutas sociais e as manifestações de descontentamento de trabalhadores rurais."
        },
        "gabarito": "c",
        "resolucao": "Ao dialogar com a Economia, a Geografia humana, a Demografia e a Antropologia, a história social foi capaz de dissecar fenômenos profundos da vida humana que a narrativa meramente política e factual do século XIX ignorava."
    })

    # Q24 -> D
    questions.append({
        "num": 24,
        "habilidade": "EM13CHS106",
        "dificuldade": "intermediario",
        "objeto": "periodizacao-quadripartite-anacronismo",
        "enunciado": "A divisão clássica da história em Idade Antiga, Média, Moderna e Contemporânea gera anacronismos quando aplicada a regiões fora da Europa Ocidental. Como exemplo dessa distorção, pode-se citar:",
        "opts": {
            "a": "A inexistência de cidades planejadas no vale do rio Indo no terceiro milênio antes da era comum.",
            "b": "A recusa da dinastia Song em utilizar papel-moeda e pólvora durante o período da dinastia Tang chinesa.",
            "c": "A interrupção completa da navegação oceânica pelas populações polinésias no oceano Pacífico meridional.",
            "d": "A aplicação do rótulo pejorativo de 'trevas medievais' a um período em que civilizações islâmicas, chinesas e reinos africanos viviam momentos de intenso florescimento cultural e científico.",
            "e": "A total ausência de conhecimentos astronômicos entre as populações maias e astecas na América pré-colombiana."
        },
        "gabarito": "d",
        "resolucao": "Enquanto a Europa Ocidental vivia a fragmentação feudal e a perda de centralização urbana, o mundo islâmico, a China e reinos africanos (como Gana e Mali) experimentavam extraordinário vigor urbano, comercial e científico, tornando absurdo aplicar-lhes a pecha europeia de 'trevas medievais'."
    })

    # Q25 -> E
    questions.append({
        "num": 25,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "fernand-braudel-mediterraneo-conjuntura",
        "enunciado": "Em *O Mediterrâneo e o Mundo Mediterrânico na Época de Filipe II*, Fernand Braudel analisa a conjuntura econômica (tempo médio). Essa temporalidade intermediária manifesta-se através de:",
        "opts": {
            "a": "Revoluções linguísticas que demoram dois mil anos para consolidar novos sistemas fonéticos continentais.",
            "b": "Decretos de indulto real emitidos por um monarca logo após sua cerimônia de coroação na abadia de Reims.",
            "c": "Mutações tectônicas que alteram o relevo costeiro e o curso de grandes rios ao longo de eras geológicas.",
            "d": "Ordens do dia transmitidas por comandantes de regimento minutos antes do avanço da cavalaria na linha de fogo.",
            "e": "Ciclos de alta e queda de preços de cereais, flutuações demográficas e fases de expansão comercial com duração de décadas."
        },
        "gabarito": "e",
        "resolucao": "O tempo médio ou conjuntural na obra de Braudel corresponde a movimentos que se desenrolam em ciclos de 10, 20 ou 50 anos: curvas demográficas, ciclos de preços de trigo, crises de abastecimento e fases de crescimento econômico mercantil."
    })

    # Q26 -> A
    questions.append({
        "num": 26,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "critica-de-fontes-intencionalidade",
        "enunciado": "Considere o seguinte trecho: 'O documento não é uma testemunha inocente. Ele é o resultado de uma montagem consciente ou inconsciente da história, da época, da sociedade que o produziu.' (Jacques Le Goff). Dessa reflexão metodológica conclui-se que:",
        "opts": {
            "a": "O pesquisador deve desmontar a intencionalidade do documento, compreendendo que nenhum texto é neutro ou desprovido de interesses sociais.",
            "b": "O documento deve ser descartado como falsificação sempre que contiver opiniões pessoais do escriba oficial.",
            "c": "A autenticidade de um manuscrito garante automaticamente que todos os fatos nele narrados ocorreram com fidelidade absoluta.",
            "d": "A análise historiográfica dispensa a verificação do suporte material e da datação da tinta do pergaminho.",
            "e": "Textos oficiais guardados em arquivos diplomáticos são os únicos imunes a preconceitos e ideologias partidárias."
        },
        "gabarito": "a",
        "resolucao": "Le Goff argumenta que o documento é um 'monumento': resulta de uma montagem e de uma escolha. O papel da crítica histórica é decodificar essa construção, examinando seus objetivos, ideologias e silenciamentos."
    })

    # Q27 -> B
    questions.append({
        "num": 27,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "fontes-iconograficas-metodo",
        "enunciado": "A utilização de fontes visuais e iconográficas (como pinturas, cartazes de propaganda, gravuras e fotografias) exige do historiador procedimentos metodológicos específicos, tais como:",
        "opts": {
            "a": "Adotar a imagem fotográfica como prova científica irrefutável e espelho perfeito da realidade empírica.",
            "b": "Analisar as convenções estéticas de época, a técnica utilizada, o público-alvo e as intenções de representação do autor da imagem.",
            "c": "Ignorar o contexto político da obra para concentrar-se exclusivamente na composição harmônica das cores primárias.",
            "d": "Restringir o uso de imagens a ilustrações decorativas em capas de relatórios sem valor probatório de análise.",
            "e": "Exigir que todas as telas a óleo sejam submetidas a ensaios de combustão para confirmar a época do pigmento."
        },
        "gabarito": "b",
        "resolucao": "Imagens não são janelas transparentes para o passado; são representações construídas com códigos estéticos próprios, encomendadas ou produzidas com propósitos ideológicos, exigindo contextualização rigorosa."
    })

    # Q28 -> C
    questions.append({
        "num": 28,
        "habilidade": "EM13CHS106",
        "dificuldade": "intermediario",
        "objeto": "arqueologia-cultura-material-sociedades-sem-escrita",
        "enunciado": "A arqueologia pré-histórica e o estudo da cultura material possibilitam reconstruir a dinâmica social de comunidades pretéritas mesmo na total ausência de textos escritos. Esse avanço é obtido mediante:",
        "opts": {
            "a": "A elaboração de mitos ficcionais criados livremente pelo arqueólogo para suprir a lacuna das atas cartorárias.",
            "b": "A dependência exclusiva de relatos de viajantes europeus produzidos milênios após a extinção daquelas comunidades.",
            "c": "A análise estratigráfica, a datação radiométrica de carvões e ossos e a interpretação de restos alimentares e ferramentas líticas.",
            "d": "A atribuição automática de comportamentos capitalistas modernos a caçadores e coletores paleolíticos.",
            "e": "O descarte sistemático de cerâmicas fragmentadas consideradas lixo inútil sem valor museológico."
        },
        "gabarito": "c",
        "resolucao": "A arqueologia científica analisa a cultura material (estratigrafia, datação por carbono-14, restos de fauna e flora, tipologia lítica e cerâmica), reconstruindo dieta, tecnologia e organização social de povos que não deixaram textos escritos."
    })

    # Q29 -> D
    questions.append({
        "num": 29,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "disputa-estatuas-espaco-publico",
        "enunciado": "As contestações contemporâneas e a derrubada de estátuas de traficantes de escravizados e colonizadores (como a de Edward Colston na Inglaterra ou de bandeirantes em praças brasileiras) evidenciam:",
        "opts": {
            "a": "A destruição da própria história como disciplina científica e a proibição da pesquisa em arquivos públicos.",
            "b": "A tentativa ilegítima de apagar totalmente o passado, uma vez que monumentos de bronze são neutros e intocáveis.",
            "c": "A indiferença da população em relação aos símbolos cívicos e memoriais expostos nas calçadas urbanas.",
            "d": "A disputa social ativa em torno da memória coletiva e a recusa cívica em consagrar homenagens a figuras ligadas à violência colonial.",
            "e": "O consenso pacífico e universal entre todas as classes sociais sobre a inviolabilidade das homenagens públicas do passado."
        },
        "gabarito": "d",
        "resolucao": "Estátuas em praças não são a história em si, mas monumentos comemorativos que consagram heróis e valores. Sua contestação expressa a luta política em torno de qual memória merece ser celebrada e reverenciada no espaço público compartilhado."
    })

    # Q30 -> E
    questions.append({
        "num": 30,
        "habilidade": "EM13CHS106",
        "dificuldade": "intermediario",
        "objeto": "trouillot-quatro-momentos-silencio",
        "enunciado": "Ao detalhar os momentos em que o silêncio é produzido na trajetória histórica, Michel-Rolph Trouillot aponta que o silenciamento na 'montagem dos arquivos' manifesta-se quando:",
        "opts": {
            "a": "Jornais populares decidem publicar entrevistas integrais de líderes de movimentos comunitários.",
            "b": "Pesquisadores traduzem pergaminhos gregos antigos para idiomas modernos falados na América Latina.",
            "c": "Tribunais de justiça determinam a preservação perpétua de todos os processos civis em formato microfilmado.",
            "d": "Professores escolares incentivam alunos a consultar documentos orais de suas respectivas famílias.",
            "e": "As instituições estatais selecionam quais registros devem ser catalogados e preservados, descartando papéis de grupos marginalizados."
        },
        "gabarito": "e",
        "resolucao": "A formação dos arquivos nacionais e estaduais nunca foi neutra: os setores no poder decidem quais documentos merecem guarda permanente e quais podem ser destruídos, criando um arquivo unilateral que favorece as elites."
    })

    # Q31 -> A
    questions.append({
        "num": 31,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "pierre-nora-lugares-de-memoria",
        "enunciado": "O conceito de 'lugares de memória' (*lieux de mémoire*), formulado pelo historiador francês Pierre Nora, busca explicar:",
        "opts": {
            "a": "A criação intencional de marcos materiais, arquivos, cemitérios e museus destinados a cristalizar uma memória coletiva ameaçada de esquecimento.",
            "b": "O encerramento definitivo de todas as homenagens públicas aos mártires de guerras civis e revoluções populares.",
            "c": "A impossibilidade de registrar lembranças afetivas por meio de canções tradicionais e festas folclóricas.",
            "d": "A exigência de que todos os cidadãos de um país compartilhem lembranças individuais rigorosamente idênticas.",
            "e": "A fusão perfeita entre a narrativa científica dos historiadores e as mitologias religiosas familiares."
        },
        "gabarito": "a",
        "resolucao": "Pierre Nora formulou a noção de 'lugares de memória' para designar espaços materiais, simbólicos e institucionais (museus, memoriais, cemitérios, datas cívicas) criados para ancorar e salvar a memória coletiva da aceleração do tempo moderno."
    })

    # Q32 -> B
    questions.append({
        "num": 32,
        "habilidade": "EM13CHS101",
        "dificuldade": "intermediario",
        "objeto": "ilusao-neutralidade-pesquisador",
        "enunciado": "A historiografia contemporânea recusa a premissa positivista da neutralidade absoluta do pesquisador porque reconhece que:",
        "opts": {
            "a": "Historiadores profissionais são proibidos por estatuto acadêmico de expressar rigor técnico em suas pesquisas.",
            "b": "Todo pesquisador está situado em seu próprio tempo histórico, possuindo gênero, classe social, cultura e visões de mundo que orientam suas indagações.",
            "c": "A produção historiográfica equivale a panfletos partidários sem qualquer compromisso com evidências empíricas.",
            "d": "Os documentos do passado revelam seus significados sem exigir nenhuma mediação interpretativa por parte do leitor.",
            "e": "O trabalho científico nas Ciências Humanas dispensa o cotejamento entre teses divergentes e dados bibliográficos."
        },
        "gabarito": "b",
        "resolucao": "A neutralidade absoluta é uma ilusão metodológica; o historiador é sujeito histórico situado social e culturalmente em seu presente. O rigor científico decorre da transparência conceitual e do controle empírico das fontes, e não de uma impossível isenção afetiva."
    })

    # Q33 -> C
    questions.append({
        "num": 33,
        "habilidade": "EM13CHS106",
        "dificuldade": "intermediario",
        "objeto": "critica-visao-linear-progresso",
        "enunciado": "A crítica à visão linear e finalista da História consiste na rejeição da ideia de que:",
        "opts": {
            "a": "Acontecimentos pretéritos exerceram qualquer influência sobre a formação das instituições jurídicas contemporâneas.",
            "b": "Povos que habitavam a bacia do rio Amazonas praticavam agricultura de corte e queima na época pré-cabralina.",
            "c": "A humanidade caminha inevitavelmente em direção a um fim supremo pré-determinado de progresso civilizatório contínuo culminando no Ocidente.",
            "d": "Guerras mundiais provocaram crises demográficas severas em países do continente europeu e asiático.",
            "e": "Monarquias feudais utilizavam laços de suserania e vassalagem para estruturar exércitos de nobres cavaleiros."
        },
        "gabarito": "c",
        "resolucao": "Essa perspectiva supõe uma finalidade pré-definida e progressiva na história humana, postulando que todas as sociedades deveriam trilhar um caminho pré-estabelecido em direção ao modelo ocidental. A história crítica recusa essa visão determinista."
    })

    # Q34 -> D
    questions.append({
        "num": 34,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "fontes-digitais-desafios-contemporaneos",
        "enunciado": "A expansão de documentos em formato digital (e-mails, postagens em redes sociais, mensagens instantâneas e bancos de dados) impõe novos desafios ao trabalho do historiador, destacando-se:",
        "opts": {
            "a": "A certeza de que suportes magnéticos e servidores virtuais são indestrutíveis e dispensam cuidados de preservação física.",
            "b": "A impossibilidade técnica de aplicar qualquer método de crítica documental a mensagens produzidas na internet.",
            "c": "O fim definitivo do debate teórico sobre autoria, visto que redes digitais eliminam completamente os perfis falsos.",
            "d": "A extrema volatilidade dos suportes eletrônicos, o risco de obsolescência tecnológica de formatos e a proliferação desordenada de dados não catalogados.",
            "e": "A total facilidade de acesso irrestrito a todos os servidores criptografados de corporações multinacionais privadas."
        },
        "gabarito": "d",
        "resolucao": "O arquivo digital enfrenta o paradoxo da hiperabundância combinada à efemeridade: formatos de arquivos tornam-se obsoletos rapidamente, links expiram e servidores privados podem ser deletados, exigindo novas estratégias de custódia e crítica."
    })

    # Q35 -> E
    questions.append({
        "num": 35,
        "habilidade": "EM13CHS106",
        "dificuldade": "intermediario",
        "objeto": "sambaquis-mito-terra-sem-historia",
        "enunciado": "As escavações em sítios de sambaquis no litoral do Brasil desmantelam o discurso colonial que retratava o continente americano como uma 'terra virgem sem história' porque:",
        "opts": {
            "a": "Apresentam registros escritos em caracteres gregos clássicos gravados em blocos de mármore branco importado.",
            "b": "Comprovam que a extração de borracha em grande escala já abastecia indústrias automobilísticas no século X a.C.",
            "c": "Demonstram que o território estava despovoado até que expedições ibéricas trouxessem as primeiras mudas de cana-de-açúcar.",
            "d": "Atestam a presença de fortalezas renascentistas construídas por engenheiros genoveses contratados por corsários bretões.",
            "e": "Evidenciam a presença de sociedades sedentárias milenares com rituais funerários elaborados e técnicas sofisticadas de adaptação ecológica costeira."
        },
        "gabarito": "e",
        "resolucao": "Os sítios de sambaquis revelam ocupação humana contínua e milenar (4.000 a 2.000 anos antes do presente) com complexas estruturas cerimoniais, destruindo a tese colonialista de que a América era um território desprovido de história antes de 1500."
    })

    # Q36 -> A
    questions.append({
        "num": 36,
        "habilidade": "EM13CHS101",
        "dificuldade": "intermediario",
        "objeto": "marc-bloch-oficio-historiador-problema",
        "enunciado": "Marc Bloch, em *Apologia da História*, utilizou a metáfora de que o historiador assemelha-se ao 'ogro da lenda: onde fareja carne humana, sabe que ali está a sua presa'. Essa famosa formulação expressa:",
        "opts": {
            "a": "A centralidade das ações, dramas, valores e práticas cotidianas dos seres humanos como objeto primordial da investigação histórica.",
            "b": "A necessidade de os historiadores realizarem autópsias forenses nos corpos de monarcas medievais enterrados em catedrais.",
            "c": "A condenação moral das práticas canibais descritas por cronistas europeus em relação aos povos nativos do Novo Mundo.",
            "d": "A preferência dos pesquisadores pelo estudo de fósseis de dinossauros em detrimento de arquivos manuscritos estatais.",
            "e": "O isolamento do cientista em gabinetes fechados sem interesse pelas contradições das sociedades reais."
        },
        "gabarito": "a",
        "resolucao": "A metáfora do ogro em Bloch reforça que a vocação da história não é o culto inerte a datas ou decretos em papel por si mesmos, mas sim a busca viva pela presença humana, pelas experiências e dramas dos homens no tempo."
    })

    # Q37 -> B
    questions.append({
        "num": 37,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "walter-benjamin-anjo-historia",
        "enunciado": "Em suas *Teses sobre o Conceito de História*, Walter Benjamin descreve o quadro *Angelus Novus* de Paul Klee como o 'anjo da história'. De acordo com essa alegoria filosófica:",
        "opts": {
            "a": "O anjo contempla com admiração a harmonia perfeita e o progresso pacífico proporcionado pelo desenvolvimento da indústria ocidental.",
            "b": "O anjo tem o rosto voltado para o passado, onde enxerga uma catástrofe contínua que acumula ruínas sobre ruínas, enquanto uma tempestade chamada progresso o arrasta para o futuro.",
            "c": "O anjo anuncia a coroação de imperadores europeus destinados a governar as Américas sob a autoridade incontestada do papado.",
            "d": "O anjo simboliza a vitória final do método positivista e a consolidação dos arquivos cartoriais como fonte exclusiva da verdade.",
            "e": "O anjo orienta os governos modernos a banirem museus e bibliotecas em nome da conservação estrita de memórias orais."
        },
        "gabarito": "b",
        "resolucao": "A célebre alegoria do Angelus Novus de Walter Benjamin retrata o anjo da história contemplando o acúmulo de escombros e catástrofes deixados pelo cortejo dos dominadores, empurrado irremediavelmente em direção ao futuro pela tempestade do progresso."
    })

    # Q38 -> C
    questions.append({
        "num": 38,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "patrimonio-historico-como-construcao-politica",
        "enunciado": "A definição do que constitui ou não 'Patrimônio Cultural' de uma nação por órgãos estatais envolve decisões políticas e culturais porque:",
        "opts": {
            "a": "Leis federais de tombamento são aplicadas automaticamente por computadores sem nenhuma deliberação humana.",
            "b": "Apenas edificações de arquitetura neoclássica construídas no século XIX possuem densidade histórica para preservação.",
            "c": "A seleção dos bens a serem tombados ou registrados expressa quais identidades e narrativas do passado um Estado decide valorizar ou desvalorizar.",
            "d": "Comunidades tradicionais quilombolas e ribeirinhas recusam a proteção legal de seus saberes e tradições orais.",
            "e": "Monumentos históricos tombados deixam de pertencer à memória coletiva da sociedade civil e das comunidades locais."
        },
        "gabarito": "c",
        "resolucao": "O tombamento ou registro de um patrimônio não é uma operação puramente técnica: envolve escolhas ideológicas sobre quais memórias merecem salvaguarda oficial e recursos públicos, historicamente privilegiando o patrimônio monumental das elites em detrimento da cultura popular."
    })

    # Q39 -> D
    questions.append({
        "num": 39,
        "habilidade": "EM13CHS106",
        "dificuldade": "intermediario",
        "objeto": "silenciamento-historiografico-haiti-trouillot",
        "enunciado": "A análise de Michel-Rolph Trouillot a respeito do silenciamento da Revolução Haitiana na historiografia ocidental demonstra que:",
        "opts": {
            "a": "Os escravizados de Saint-Domingue não conseguiram fundar uma estrutura estatal duradoura e retornaram ao jugo espanhol.",
            "b": "Historiadores franceses sempre dedicaram mais capítulos ao Haiti do que aos episódios da Tomada da Bastilha em 1789.",
            "c": "A vitória negra no Haiti ocorreu sem conflito bélico graças à generosidade humanitária dos generais de Napoleão Bonaparte.",
            "d": "O evento foi silenciado porque a ordem intelectual eurocêntrica recusava-se a conceber a população negra como sujeito político capaz de teorizar e conquistar a liberdade.",
            "e": "Tratados comerciais assinados com Londres asseguraram a rápida difusão de manuais escolares haitianos nas academias de Paris."
        },
        "gabarito": "d",
        "resolucao": "Trouillot argumenta que a Revolução Haitiana desafiou as categorias mentais do racismo científico ocidental da época; por ser impensável para os teóricos coloniais que negros escravizados pudessem derrotar superpotências militares, o evento foi metidocamente reduzido e silenciado nos relatos canônicos."
    })

    # Q40 -> E
    questions.append({
        "num": 40,
        "habilidade": "EM13CHS101",
        "dificuldade": "intermediario",
        "objeto": "superacao-anacronismo-historico",
        "enunciado": "Na prática profissional da pesquisa histórica, o conceito de 'anacronismo' refere-se ao erro metodológico consistente em:",
        "opts": {
            "a": "Consultar jornais de época em arquivos digitais em vez de manusear os exemplares de papel originais.",
            "b": "Cruzar depoimentos de testemunhas orais com relatórios demográficos elaborados por órgãos de estatística pública.",
            "c": "Estudar a cultura material de sítios arqueológicos costeiros utilizando datações por radioisótopos de carbono.",
            "d": "Investigar as relações familiares camponesas em diálogo interdisciplinar com conceitos da Antropologia cultural.",
            "e": "Projetar valores, ideias, moralidades e conceitos do presente para julgar comportamentos e mentalidades de agentes do passado."
        },
        "gabarito": "e",
        "resolucao": "O anacronismo é considerado o maior pecado capital do historiador: consiste em julgar as ações, crenças e pensamentos de homens do passado com base nas réguas morais, nas categorias conceituais e nos valores do presente."
    })

    # -------------------------------------------------------------
    # DIFÍCIL (41 a 60) - gabaritos ciclo A, B, C, D, E
    # Formato de Resolução Detalhada com Etapa 1, Etapa 2, Etapa 3
    # -------------------------------------------------------------
    # Q41 -> A
    questions.append({
        "num": 41,
        "habilidade": "EM13CHS101",
        "dificuldade": "dificil",
        "objeto": "annales-evolucao-geracoes-bloch-braudel",
        "enunciado": "Analise a evolução das gerações da Escola dos Annales ao longo do século XX: a primeira geração (Marc Bloch e Lucien Febvre) consolidou a crítica ao positivismo metódico e a defesa da história-problema; a segunda geração (Fernand Braudel) formulou a teoria das múltiplas temporalidades (tempo curto, médio e longa duração). Sobre as implicações metodológicas dessa virada historiográfica para a análise das sociedades, avalie a alternativa correta:",
        "opts": {
            "a": "A virada dos Annales deslocou o eixo da história do evento superficial para as dinâmicas sociais profundas, demonstrando que as decisões individuais no tempo curto estão condicionadas por ciclos econômicos e estruturas de longa duração.",
            "b": "A abordagem braudeliana abandonou em definitivo o exame de arquivos estatais para concentrar-se exclusivamente em especulações teológicas sobre o destino das almas.",
            "c": "A história-problema de Marc Bloch prescreveu que os documentos devem ditar diretamente as conclusões científicas, dispensando perguntas elaboradas pelo pesquisador.",
            "d": "A análise das múltiplas temporalidades inviabilizou o estudo de transformações agrárias e ecológicas, fixando o foco disciplinar exclusivamente no plano parlamentar.",
            "e": "A escola dos Annales restabeleceu a primazia da crônica dos reis franceses, afirmando a insignificância das camadas camponesas na conformação da sociedade ocidental."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Contextualizar a ruptura provocada pela Escola dos Annales em relação ao positivismo do século XIX, enfatizando o conceito de história-problema formulado por Marc Bloch e Lucien Febvre.",
            "Examinar a formulação de Fernand Braudel sobre a superposição de temporalidades (tempo curto do evento, tempo médio da conjuntura econômica e longa duração das estruturas materiais e mentais).",
            "Concluir que a integração das três temporalidades permite compreender que os acontecimentos pontuais da política derivam de condicionantes conjunturais e estruturais seculares, validando a alternativa A."
        ]
    })

    # Q42 -> B
    questions.append({
        "num": 42,
        "habilidade": "EM13CHS106",
        "dificuldade": "dificil",
        "objeto": "critica-eurocentrismo-construcao-narrativa-universal",
        "enunciado": "A crítica pós-colonial e decolonial contemporânea questiona o estatuto de universalidade atribuído à narrativa histórica ocidental. Autores como Michel-Rolph Trouillot demonstram que o modelo eurocêntrico operou uma dupla exclusão: produziu o apagamento de processos históricos fundamentais protagonizados por povos do Sul Global e impôs esquemas interpretativos particulares da Europa como métrica universal do desenvolvimento humano. Considerando esse debate teórico, assinale a alternativa que reflete corretamente essa crítica:",
        "opts": {
            "a": "O eurocentrismo é um fenômeno puramente geográfico e linguístico que jamais afetou a produção de conceitos ou a montagem dos acervos bibliográficos mundiais.",
            "b": "A universalização dos marcos temporais ocidentais subalternizou outras trajetórias civilizatórias ao enquadrá-las como cópias atrasadas ou imperfeitas do modelo europeu moderno.",
            "c": "As civilizações asiáticas e ameríndias só passaram a existir como objeto de investigação científica a partir de sua inclusão formal no Tratado de Versalhes de 1919.",
            "d": "A escrita alfabética europeia constitui o único meio técnico fidedigno pelo qual qualquer comunidade humana pode expressar noções de tempo e causalidade.",
            "e": "O silenciamento de insurreições de trabalhadores escravizados resultou de impedimentos climáticos que inviabilizaram a conservação de tintas nas ilhas caribenhas."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Identificar a essência da crítica ao eurocentrismo, que denuncia a projeção de marcos e categorias ocidentais como norma universal de progresso e civilização.",
            "Analisar como a periodização tradicional e os esquemas lineares subordinaram sociedades asiáticas, africanas e ameríndias à condição de atrasadas ou sem história.",
            "Confirmar que a desconstrução desse modelo revela que as trajetórias de outros povos possuem legitimidade própria e dinâmicas temporais autônomas, validando a alternativa B."
        ]
    })

    # Q43 -> C
    questions.append({
        "num": 43,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "braudel-longa-duracao-racismo-estrutural",
        "enunciado": "Considere a tese de Fernand Braudel de que a longa duração compreende as estruturas que operam como 'limites dos quais o homem e suas experiências não conseguem se libertar' e aplique esse conceito sociológico à história da formação social brasileira. A persistência de traços como a extrema concentração de terras e o racismo estrutural contra a população negra após o fim formal da escravidão em 1888 comprova que:",
        "opts": {
            "a": "As transformações na legislação institucional imediata eliminam de modo automático todos os costumes e hierarquias sociais pretéritos.",
            "b": "O tempo histórico brasileiro desenrola-se exclusivamente no tempo curto, imune a quaisquer continuidades do período colonial monárquico.",
            "c": "As estruturas mentais senhoriais e as relações de propriedade agrária operam na longa duração, resistindo a reformas jurídicas e alternâncias de governos no tempo curto.",
            "d": "A abolição da escravidão em 1888 constituiu uma ruptura estrutural tão profunda que equiparou de imediato os níveis de renda de brancos e afrodescendentes.",
            "e": "A história das mentalidades no Brasil depende estritamente de decretos emitidos pelo poder executivo federal em mandatos presidenciais regulares."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Definir o conceito braudeliano de longa duração como o ritmo de transformação secular das mentalidades, sistemas ecológicos e estruturas socioeconômicas.",
            "Articular a definição com a realidade brasileira pós-1888, na qual a abolição formal (evento no tempo curto) não desfez a concentração fundiária e a mentalidade senhorial racista forjadas em mais de três séculos.",
            "Concluir que o racismo e a desigualdade na posse da terra exemplificam com precisão a resistência e persistência das estruturas de longa duração, validando a alternativa C."
        ]
    })

    # Q44 -> D
    questions.append({
        "num": 44,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "trouillot-producao-silencios-revolucao-haiti",
        "enunciado": "Ao analisar a Revolução Haitiana (1791-1804), Michel-Rolph Trouillot demonstra como o discurso colonial construiu o 'impensável': as elites políticas e filosóficas ocidentais eram incapazes de aceitar que homens e mulheres escravizados pudessem organizar uma estratégia revolucionária vitoriosa e formular ideais universais de emancipação. No plano historiográfico, essa recusa traduziu-se em:",
        "opts": {
            "a": "Ampla circulação de biografias apologéticas de Toussaint Louverture e Jean-Jacques Dessalines em jornais britânicos da época.",
            "b": "Adoção imediata da Constituição haitiana de 1805 como parâmetro doutrinário pelas assembleias legislativas do sul dos Estados Unidos.",
            "c": "Proibição expressa de textos de pensadores iluministas nos territórios metropolitanos da Grã-Bretanha e da França napoleônica.",
            "d": "Práticas sistemáticas de apagamento documental, omissão bibliográfica e redução da vitória dos escravizados a distúrbios violentos ou complôs externos.",
            "e": "Substituição universal das comemorações da tomada da Bastilha pela celebração da independência de Saint-Domingue em manuais escolares."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Compreender o conceito de impensável em Trouillot: aquilo para o qual as categorias mentais e filosóficas vigentes de uma época não oferecem espaço discursivo.",
            "Constatar que o racismo institucional das elites euro-americanas via nos africanos corpos dóceis ou bárbaros destituídos de capacidade racional autônoma de formulação política.",
            "Identificar a reação historiográfica do poder, que consistiu em diminuir o levante haitiano a mero motim sangrento ou apagar o fato dos manuais escolares ocidentais por quase dois séculos, validando a alternativa D."
        ]
    })

    # Q45 -> E
    questions.append({
        "num": 45,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "walter-benjamin-cortejo-vencedores-barbarie",
        "enunciado": "Na VII Tese sobre o Conceito de História, Walter Benjamin afirma: 'Todos os que até hoje venceram participam do cortejo triunfal em que os dominadores de hoje pisam os corpos dos que estão hoje prostrados no chão. [...] Não há monumento de cultura que não seja também um monumento de barbárie.' A partir da análise benjaminiana, assinale a inferência correta:",
        "opts": {
            "a": "As grandes obras arquitetônicas do passado foram executadas graças ao esforço voluntário e desinteressado de artesãos livres plenamente remunerados.",
            "b": "O historiador deve alinhar-se à celebração entusiástica das glórias dos imperadores para manter a imparcialidade científica disciplinar.",
            "c": "O conceito de barbárie aplica-se exclusivamente a povos que não erigiram pirâmides de pedra ou palácios aristocráticos murados.",
            "d": "Os acervos artísticos dos museus metropolitanos guardam apenas expressões pacíficas do espírito humano desprovidas de conflito social.",
            "e": "Os bens culturais consagrados pelas classes dominantes repousam sobre a exploração, a violência e o sofrimento silenciado das massas trabalhadoras subalternas."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Examinar a crítica materialista e dialética de Walter Benjamin em relação à celebração ufanista dos monumentos de civilização.",
            "Analisar a conexão estabelecida por Benjamin entre as realizações materiais e artísticas monumentais (catedrais, palácios, impérios) e a carga incalculável de servidão, escravidão e opressão que sustentou sua construção física.",
            "Reconhecer que ver o monumento de cultura como monumento de barbárie exige desvelar o sofrimento das classes trabalhadoras exploradas que ergueram tais monumentos, confirmando a alternativa E."
        ]
    })

    # Q46 -> A
    questions.append({
        "num": 46,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "arqueologia-sambaquis-critica-fontes-materiais",
        "enunciado": "O sítio arqueológico do Sambaqui da Tarioba (Rio de Janeiro), com datações radiométricas entre 4.000 e 2.000 anos antes do presente, forneceu ossadas humanas intencionalmente sepultadas, restos de peixes e moluscos, fogueiras e lâminas de machado em pedra polida. No âmbito da teoria e metodologia da história, a correta interpretação desses vestígios materiais exige:",
        "opts": {
            "a": "Compreender o sambaqui não como mero depósito residual utilitário de restos alimentares, mas como uma estrutura simbólica funerária e territorial construída por populações costeiras complexas.",
            "b": "Descartar os ossos e conchas como evidências históricas por não possuírem inscrições fonéticas em línguas de matriz indo-europeia.",
            "c": "Enquadrar os grupos construtores de sambaquis como sociedades primitivas desprovidas de qualquer percepção da morte ou rituais transcendentais.",
            "d": "Afirmar que a colonização portuguesa do século XVI apenas encontrou territórios desabitados em toda a extensão da faixa costeira meridional.",
            "e": "Submeter a análise dos sambaquis exclusivamente a parâmetros arquitetônicos romanos, exigindo a presença de arcos de alvenaria e argamassa de cal."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Identificar a natureza dos sambaquis como monumentos antrópicos e sua relevância para a arqueologia pré-cabralina brasileira.",
            "Contrastar a interpretação antiga e simplista (mero lixão de restos de moluscos) com a visão científica contemporânea, que reconhece o sambaqui como sítio ritual funerário e espaço sagrado intencional.",
            "Confirmar que a análise da cultura material demonstra a existência de grupos caçadores-coletores com rica cosmologia e complexa adaptação ambiental, validando a alternativa A."
        ]
    })

    # Q47 -> B
    questions.append({
        "num": 47,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "jacques-le-goff-construcao-memoria-esquecimento",
        "enunciado": "Em *História e Memória*, Jacques Le Goff destaca a relação indissociável entre a memória e as estratégias de poder: 'Tornar-se senhor da memória e do esquecimento é uma das maiores preocupações das classes que dominaram e dominam as sociedades históricas'. A manipulação do esquecimento pelos aparelhos de dominação concretiza-se fundamentalmente através de:",
        "opts": {
            "a": "Programas governamentais de apoio irrestrito à circulação de jornais de oposição comunitária nas periferias.",
            "b": "Destruição deliberada de arquivos contrários à ordem constituída, expurgo de currículos escolares e imposição de narrativas comemorativas oficiais.",
            "c": "Incentivo universal à catalogação pública das tradições orais de povos indígenas sem interferência do Estado.",
            "d": "Abertura integral e irrestrita dos arquivos de serviços secretos policiais para livre consulta de historiadores investigativos.",
            "e": "Tombamento simultâneo e equilibrado de todos os acampamentos populares em conflito com o grande capital imobiliário."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Recuperar a tese de Le Goff sobre a natureza política da memória coletiva e o papel estratégico do esquecimento controlado.",
            "Analisar como Estados e classes dirigentes instituem políticas de esquecimento: queima de documentos comprometedores, censura a livros didáticos e celebração de efemérides patrióticas que calam a dissidência.",
            "Concluir que a produção do esquecimento é uma ferramenta ativa de controle e pacificação social pela desmobilização da memória de lutas populares, confirmando a alternativa B."
        ]
    })

    # Q48 -> C
    questions.append({
        "num": 48,
        "habilidade": "EM13CHS101",
        "dificuldade": "dificil",
        "objeto": "escola-metodica-langlois-seignobos-positivismo",
        "enunciado": "No final do século XIX, metodologistas da Escola Metódica como Langlois e Seignobos publicaram manuais sustentando que 'a história se faz com documentos; onde não há documentos, não há história'. A crítica teórica contemporânea a essa máxima consagrou que:",
        "opts": {
            "a": "O documento oficial impresso em papel pelo Estado permanece como a única fonte provida de rigor analítico aceitável pelo meio científico.",
            "b": "A ausência de documentos cartoriais impede em definitivo que antropólogos e arqueólogos investiguem o passado humano.",
            "c": "Essa fórmula reduzia a história ao documento oficial escrito, excluindo do campo do saber histórico os povos e camadas sociais ágrafas ou marginalizadas da escrita burocrática.",
            "d": "A escrita alfabética é um elemento universal compartilhado por todas as sociedades humanas desde o surgimento dos primeiros grupos de hominídeos.",
            "e": "A pesquisa documental deve limitar-se à reprodução fac-similar de tratados diplomáticos sem interpretação das entrelinhas pelo pesquisador."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Identificar a máxima de Langlois e Seignobos como expressão do positivismo documental oitocentista da Escola Metódica.",
            "Avaliar a consequência elitista e excludente dessa premissa: sem documento escrito do Estado, populações indígenas, escravizadas, camponesas e orais eram descartadas do estudo histórico.",
            "Reconhecer a crítica dos Annales e da história social, que alargou a noção de documento para abarcar qualquer testemunho humano, desfazendo a limitação positivista e validando a alternativa C."
        ]
    })

    # Q49 -> D
    questions.append({
        "num": 49,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "maurice-halbwachs-memoria-coletiva-sociologia",
        "enunciado": "Maurice Halbwachs, em *A Memória Coletiva*, estabelece uma distinção essencial entre a memória viva de um grupo social e a história escrita. Para Halbwachs, enquanto a história procura unificar e ordenar a multiplicidade dos eventos pretéritos em uma narrativa cronológica comum, a memória coletiva caracteriza-se por:",
        "opts": {
            "a": "Preservar intactas as datas precisas e os dados estatísticos de transações comerciais ocorridas há séculos.",
            "b": "Ser totalmente desvinculada dos ritos, celebrações e hábitos cotidianos praticados pelas comunidades no presente.",
            "c": "Adotar um método universal de dúvida cética e cruzamento arquivístico similar aos manuais de perícia judicial.",
            "d": "Ser múltipla, contínua e enraizada nas vivências e sentimentos afetivos de grupos sociais particulares que a reconstroem segundo as necessidades do presente.",
            "e": "Manter-se invariável e petrificada mesmo quando a comunidade originária que a sustentava é inteiramente desfeita."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Distinguir a abordagem sociológica da memória coletiva em Halbwachs da escrita analítica da história.",
            "Compreender que a memória coletiva é plural (há tantas memórias quantos são os grupos sociais: operários, famílias, militares, congregações religiosas) e atua na preservação da identidade de grupo no presente.",
            "Confirmar que a memória vive da reconstrução afetiva e orgânica das experiências do grupo, em oposição à operação intelectual crítica e descontinuidade da história, validando a alternativa D."
        ]
    })

    # Q50 -> E
    questions.append({
        "num": 50,
        "habilidade": "EM13CHS106",
        "dificuldade": "dificil",
        "objeto": "critica-quadripartite-universalidade-falsa",
        "enunciado": "A crítica histórica contemporânea adverte que o modelo tradicional ocidental colonizou a temporalidade mundial ao impor a sua própria trajetória como se fosse a história universal. Um dos mecanismos centrais dessa imposição é a clássica periodização que divide a trajetória humana a partir de marcos como 476 d.C. (queda de Roma) e 1453 (queda de Constantinopla). Do ponto de vista de uma história plural e descolonizada, essa periodização revela-se inadequada porque:",
        "opts": {
            "a": "Os eventos em questão foram totalmente esquecidos pelos cronistas europeus que viveram na própria bacia do mar Mediterrâneo.",
            "b": "O colapso do Império Romano do Ocidente provocou simultaneamente a ruína das cidades da dinastia Gupta no subcontinente indiano.",
            "c": "A tomada de Constantinopla em 1453 foi conduzida por frotas navais organizadas exclusivamente por chefias indígenas da América do Sul.",
            "d": "A derrocada dos césares romanos resultou da adoção de técnicas de mineração de carvão importadas da Inglaterra moderna.",
            "e": "Projeta acontecimentos geopolíticos regionais do Mediterrâneo e da Europa como divisores de águas para civilizações que possuíam ciclos históricos inteiramente autônomos."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Compreender a crítica à universalização dos acontecimentos europeus no ensino tradicional de história.",
            "Avaliar o impacto real de 476 d.C. e 1453: foram acontecimentos relevantes para o espaço eurasiático e mediterrânico, mas sem reflexo causal nas civilizações mesoamericanas, andinas ou na África subsaariana.",
            "Reconhecer que elevar tais marcos a divisões mundiais constitui uma imposição ideológica eurocêntrica que apaga a autonomia das demais civilizações, confirmando a alternativa E."
        ]
    })

    # Q51 -> A
    questions.append({
        "num": 51,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "fernand-braudel-geohistoria-estruturas",
        "enunciado": "Na primeira parte de sua tese sobre Filipe II, Fernand Braudel dedica centenas de páginas à análise geográfica — o exame do relevo, do clima, das rotas marítimas, das ilhas e das montanhas do Mediterrâneo. Esse procedimento inovador fundou a análise estrutural da história porque:",
        "opts": {
            "a": "Demonstrou que o meio geográfico e a relação secular da sociedade com a natureza estabelecem estruturas materiais duradouras que condicionam o ritmo dos acontecimentos políticos imediatos.",
            "b": "Subordinou o estudo da humanidade às teorias do determinismo biológico oitocentista que postulavam a superioridade dos povos de clima temperado.",
            "c": "Anulou a relevância da ação humana ao conceber a geografia como um sistema imutável e despovoado de seres sociais conscientes.",
            "d": "Propôs a substituição dos arquivos manuscritos diplomáticos pela leitura de mapas turísticos desenhados por viajantes do século XX.",
            "e": "Restringiu as explicações das crises agrícolas medievais a castigos sobrenaturais prescritos em manuais de teologia patrística."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Identificar a contribuição da análise geográfica braudeliana para a teoria das temporalidades.",
            "Analisar como Braudel articula a geografia física e humana (relevo, costas marinhas, regimes de chuvas) com a vida dos homens, compondo o estrato mais lento da longa duração.",
            "Concluir que a abordagem braudeliana não é determinismo mecânico, mas o reconhecimento de que os homens operam sobre um solo e limites ecológicos de transformação milenar, validando a alternativa A."
        ]
    })

    # Q52 -> B
    questions.append({
        "num": 52,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "patrimonio-imaterial-salvaguarda-quilombos",
        "enunciado": "A política de registro do Patrimônio Imaterial no Brasil, consolidada pelo Decreto Federal nº 3.551/2000, permitiu reconhecer manifestações como o Jongo no Sudeste, as Matrizes do Samba no Rio de Janeiro e o Ofício das Baianas de Acarajé. Do ponto de vista da valorização da memória e das fontes históricas, essa política institucional representa:",
        "opts": {
            "a": "A desvalorização das tradições de matriz africana em prol da conservação exclusiva de prédios da corte imperial lusitana.",
            "b": "A ampliação do conceito de patrimônio nacional, superando a exclusividade da arquitetura de pedra e cal das elites e salvaguardando a memória de grupos marginalizados.",
            "c": "A interdição da prática pública desses ritos em praças para confiná-los estritamente ao interior de bibliotecas acadêmicas.",
            "d": "A equiparação obrigatória das celebrações festivas populares a peças estáticas de museus sem direito à mutação cultural.",
            "e": "O cancelamento da proteção de bens materiais, autorizando a demolição indiscriminada de centros históricos coloniais."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Contextualizar a evolução da noção de patrimônio no Brasil, originalmente focada no patrimônio edificado de pedra e cal da aristocracia e da Igreja Católica.",
            "Avaliar a inovação do registro de bens imateriais (Decreto 3.551/2000 e Convenção da UNESCO de 2003), que protege celebrações, saberes, cantos e fazeres populares de matriz afro-brasileira e indígena.",
            "Confirmar que a salvaguarda do patrimônio imaterial é um mecanismo de reconhecimento da diversidade cultural e das memórias coletivas historicamente silenciadas, validando a alternativa B."
        ]
    })

    # Q53 -> C
    questions.append({
        "num": 53,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "historia-oral-memoria-trauma-testemunho",
        "enunciado": "Na investigação de contextos marcados por regimes autoritários, guerras ou traumas coletivos (como a ditadura militar brasileira de 1964-1985 ou a Segunda Guerra Mundial), o recurso metodológico aos testemunhos da História Oral enfrenta particularidades teóricas complexas. O pesquisador deve atuar:",
        "opts": {
            "a": "Rejeitando os relatos das vítimas por considerá-los incapazes de qualquer distanciamento analítico neutro exigido pela ciência.",
            "b": "Tratando as palavras de qualquer depoente como expressão acabada da verdade sem necessidade de cotejamento com arquivos documentais.",
            "c": "Acolhendo a dimensão subjetiva e traumática do testemunho, contextualizando os silêncios, dores e lapsos de memória no confronto com outras fontes da época.",
            "d": "Exigindo que sobreviventes de torturas reproduzam com exatidão matemática o número dos artigos do código penal militar violados durante as sessões de interrogatório.",
            "e": "Descartando entrevistas orais sempre que a narrativa do depoente discordar das versões oficiais publicadas em boletins das Forças Armadas."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Compreender os debates metodológicos da história oral e do testemunho em contextos de violência de Estado e trauma coletivo.",
            "Reconhecer que o testemunho da vítima não é mero depósito factual de datas, mas uma fonte densa de significados sobre a experiência vivida, o trauma, o luto e a resistência.",
            "Concluir que o trabalho rigoroso consiste em cruzar o depoimento oral com fontes escritas e materiais, respeitando a dor subjetiva e compreendendo os silêncios e recalques da memória, validando a alternativa C."
        ]
    })

    # Q54 -> D
    questions.append({
        "num": 54,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "trouillot-criacao-do-fato-e-poder",
        "enunciado": "Michel-Rolph Trouillot assinala que a primeira fase de produção de silêncios históricos ocorre no momento da 'criação do fato' (*making of sources*). Isso significa que, no próprio instante em que um evento social se desenrola:",
        "opts": {
            "a": "Todas as pessoas presentes participam igualmente da redação das atas que serão arquivadas para a posteridade.",
            "b": "A tecnologia de comunicação assegura a transmissão em tempo real das falas dos soldados rasos e camponeses iletrados.",
            "c": "O evento histórico é automaticamente registrado com imparcialidade absoluta por peritos nomeados por comitês neutros internacionais.",
            "d": "As assimetrias sociais determinam quem possui o poder e a autoridade pública para produzir o registro e quem tem a sua voz silenciada na raiz do acontecimento.",
            "e": "A verdade factual pura impõe-se de modo tão evidente que impede a elaboração de versões distorcidas ou tendenciosas pelas classes no poder."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Analisar a primeira etapa da cadeia de silenciamento identificada por Trouillot em *Silenciando o Passado*: a criação das fontes primárias no momento do acontecimento.",
            "Constatar que o poder político, econômico e cultural define quem tem a escrita, quem controla a imprensa e quem lavra os autos cartoriais, enquanto escravizados, servos e operários raramente deixam registros escritos.",
            "Confirmar que a desigualdade social penetra no interior da fonte histórica logo no instante de sua emissão inaugural, tornando a fonte um artefato de poder, validando a alternativa D."
        ]
    })

    # Q55 -> E
    questions.append({
        "num": 55,
        "habilidade": "EM13CHS101",
        "dificuldade": "dificil",
        "objeto": "lucien-febvre-combates-pela-historia",
        "enunciado": "Lucien Febvre, em *Combates pela História*, argumentou veementemente contra a ilusão de que a história é feita apenas de documentos em pergaminho ou atas de Estado: 'Faz-se a história com documentos escritos, sem dúvida. Quando eles existem. Mas pode-se fazê-la, deve-se fazê-la sem documentos escritos, se não os houver. Com tudo o que o engenho do historiador pode permitir-lhe utilizar para fabricar o seu mel, à falta das flores habituais.' Essa formulação consagrou:",
        "opts": {
            "a": "A prescrição de que a literatura ficcional e a poesia moderna devem substituir integralmente os acervos de bibliotecas e museus.",
            "b": "O imperativo de que os historiadores abandonem arquivos públicos para produzir crônicas fundamentadas exclusivamente em convicções íntimas.",
            "c": "A proibição do exame de textos legais escritos em latim nos cursos superiores de Ciências Humanas.",
            "d": "A redução da história à pura especulação teológica sem necessidade de diálogo com evidências empíricas concretas.",
            "e": "O alargamento radical do conceito de documento e a legitimidade das fontes visuais, orais, paisagísticas e materiais na reconstrução do passado humano."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Situar a declaração de Lucien Febvre no contexto da batalha dos Annales contra o fechamento da Escola Metódica positivista.",
            "Examinar a metáfora do mel e das flores: onde não houver textos oficiais em papel, o historiador deve recorrer a paisagens, toponímias, utensílios materiais, canções e arqueologia para interrogar o passado.",
            "Reconhecer a legitimação teórica da pluralidade de vestígios e a criatividade do método histórico perante a ausência da escrita oficial, confirmando a alternativa E."
        ]
    })

    # Q56 -> A
    questions.append({
        "num": 56,
        "habilidade": "EM13CHS106",
        "dificuldade": "dificil",
        "objeto": "critica-visao-quadripartite-eurocentrismo-consequencias",
        "enunciado": "Considere o debate teórico contemporâneo sobre a divisão quadripartite tradicional da História (Antiga, Média, Moderna e Contemporânea). A crítica formulada pela historiografia das relações de poder demonstra que essa periodização opera uma naturalização ideológica porque:",
        "opts": {
            "a": "Apresenta a trajetória civilizatória da Europa Ocidental como a linha mestra evolutiva e universal da espécie humana, convertendo os tempos das demais sociedades em desvios periféricos ou atrasos civilizatórios.",
            "b": "Exclui totalmente a participação das potências ocidentais nas rotas mercantis ultramarinas do século XVI.",
            "c": "Confere primazia absoluta aos marcos políticos das dinastias chinesas como eixos centrais de divisão das épocas mundiais.",
            "d": "Determina que todas as revoluções sociais devem ser obrigatoriamente precedidas por períodos de servidão feudal idênticos ao modelo normando.",
            "e": "Impede o reconhecimento das transformações operadas pela Revolução Francesa e pela Revolução Industrial no continente europeu."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Desconstruir a suposta neutralidade da Linha do Tempo tradicional do ensino de história.",
            "Observar que cada marco (Invenção da escrita na Mesopotâmia, 476, 1453, 1789) elege crises europeias para organizar o tempo do planeta, projetando a Europa como o sujeito único e universal da história.",
            "Confirmar que a crítica desconstrói a naturalização desse esquema, afirmando a pluralidade das experiências temporais e civilizatórias do planeta, validando a alternativa A."
        ]
    })

    # Q57 -> B
    questions.append({
        "num": 57,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "disputa-memoria-monumentos-colonialismo",
        "enunciado": "A preservação de monumentos e estátuas de personalidades coloniais no espaço público contemporâneo suscita debates entre a salvaguarda patrimonial e a justiça histórica reparatória. Do ponto de vista da teoria da história e da sociologia da memória, as intervenções críticas ou a remoção dessas estátuas revelam que:",
        "opts": {
            "a": "O espaço público urbano é uma arena desprovida de qualquer carga política, estética ou ideológica.",
            "b": "Os monumentos não são registros neutros do passado factual, mas atos celebrativos que legitimam relações de dominação, estando sujeitos à contestação social no presente.",
            "c": "A remoção de uma estátua implica o cancelamento automático de todos os livros didáticos publicados na cidade em que o monumento se encontrava.",
            "d": "A historiografia acadêmica apoia irrestritamente a manutenção eterna de quaisquer bustos de bronze independentemente dos crimes atribuídos aos homenageados.",
            "e": "A sociedade contemporânea perde completamente o acesso ao conhecimento sobre a escravidão caso as homenagens comemorativas a traficantes sejam deslocadas para museus."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Distinguir a história crítica do ato de ereção de monumentos e estátuas cívicas no espaço público compartilhado.",
            "Analisar a função dos memoriais públicos: eles foram construídos por elites em momentos determinados para consagrar heróis e consolidar narrativas cívicas dominantes.",
            "Reconhecer que a contestação contemporânea questiona a celebração e a honra cívica conferida a escravocratas e colonizadores violentos, provando que a memória é campo de disputa ativa, validando a alternativa B."
        ]
    })

    # Q58 -> C
    questions.append({
        "num": 58,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "fernand-braudel-interacao-tres-duracoes",
        "enunciado": "Fernand Braudel afirmou que 'o historiador não pode fechar os olhos diante de uma das três temporalidades sem mutilar a compreensão da totalidade'. Ao analisar a formação da economia açucareira e escravista no Nordeste colonial brasileiro sob a ótica braudeliana, as três temporalidades articulam-se corretamente da seguinte maneira:",
        "opts": {
            "a": "Tempo curto: a formação da zona da mata litorânea e do solo de massapê; tempo médio: a abolição da escravidão em 1888; longa duração: as invasões holandesas sob o governo de Maurício de Nassau.",
            "b": "Tempo curto: os ciclos de alta do açúcar no mercado de Amsterdã; tempo médio: o decreto de fundação de Salvador em 1549; longa duração: as batalhas nos Montes das Tabocas.",
            "c": "Tempo curto: a assinatura de um decreto ou a ocorrência de uma batalha pontual; tempo médio: os ciclos de alta e queda nos preços do açúcar e frotas atlânticas (décadas); longa duração: o ecossistema da Mata Atlântica e a secular estrutura social patriarcal e escravista.",
            "d": "Tempo curto: o sistema de plantation mercantilista de séculos; tempo médio: as guerras de conquista territorial; longa duração: as trocas de governadores-gerais em Salvador a cada triênio.",
            "e": "Tempo curto: a conformação geológica das bacias sedimentares do litoral; tempo médio: a fundação de aldeamentos jesuíticos; longa duração: a morte de dom Sebastião na batalha de Alcácer-Quibir em 1578."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Definir a escala das três temporalidades de Braudel: tempo curto (acontecimento político-militar pontual), tempo médio (conjuntura socioeconômica de 10 a 50 anos) e longa duração (geografia, mentalidades e estruturas seculares).",
            "Aplicar as escalas à economia canavieira colonial: eventos como a troca de um governador ou uma batalha situam-se no tempo curto; os ciclos de preços do açúcar em décadas pertencem ao tempo médio da conjuntura; o solo de massapê, a geografia costeira e a estrutura patriarcal/escravista operam na longa duração.",
            "Constatar que a alternativa C sintetiza com exatidão científica a articulação e as proporções entre as três temporalidades, validando-a integralmente."
        ]
    })

    # Q59 -> D
    questions.append({
        "num": 59,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "walter-benjamin-historicismo-materialismo-historico",
        "enunciado": "Nas *Teses sobre o Conceito de História*, Walter Benjamin estabelece um confronto direto entre a atitude empática do historicismo tradicional perante os dominadores e a perspectiva do materialismo histórico crítico. De acordo com Benjamin, o historicismo oitocentista erra ao adotar a empatia com os vencedores porque:",
        "opts": {
            "a": "Inviabiliza a cobrança de impostos alfandegários sobre livros e revistas importados das capitais europeias.",
            "b": "Obriga o pesquisador a abandonar a filologia clássica para adotar estudos genéticos de esqueletos paleolíticos.",
            "c": "Proíbe a redação de biografias acadêmicas sobre personalidades que exerceram a liderança de impérios absolutistas.",
            "d": "Essa postura empática conduz inevitavelmente à celebração daqueles que dominam o presente, tornando o historiador cúmplice do cortejo de barbárie sobre as classes oprimidas.",
            "e": "O método historicista recusa a leitura de fontes diplomáticas para dedicar-se à confecção de relatos orais de operários rebeldes."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Analisar a crítica benjaminiana ao historicismo tradicional (Ranke e sucessores), que professava a empatia com a época estudada.",
            "Desmascarar essa empatia: entrar em empatia com uma era significa, inevitavelmente, entrar em empatia com os vencedores daquela era, ou seja, com quem exerceu o domínio e a opressão.",
            "Reconhecer a exigência benjaminiana de interromper essa cumplicidade, assumindo a perspectiva das vítimas e derrotados históricos ('escovar a história a contrapelo'), confirmando a alternativa D."
        ]
    })

    # Q60 -> E
    questions.append({
        "num": 60,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "sintese-teorias-memoria-historia-ciencias-humanas",
        "enunciado": "A consolidação da História como ciência no século XXI assenta-se na superação das certezas mecanicistas do positivismo, na desconstrução crítica do eurocentrismo e no diálogo tenso e produtivo com a memória social. Avalie as seguintes proposições sobre os fundamentos teóricos contemporâneos da disciplina histórica:\n\nI. A História é uma construção crítica sempre aberta a novas interpelações a partir das urgências e lutas do presente.\nII. A ampliação do estatuto das fontes históricas confere validade científica a vestígios materiais, iconográficos, orais e digitais, desde que submetidos à rigorosa crítica documental.\nIII. A memória coletiva e a história científica são esferas idênticas e intercambiáveis, devendo o historiador reproduzir os relatos comemorativos sem questionamentos.\nIV. A crítica ao eurocentrismo não nega a relevância da história europeia, mas recusa sua imposição como medida universal exclusiva da experiência temporal humana.\n\nEstão corretas apenas as proposições:",
        "opts": {
            "a": "I e III.",
            "b": "II e III.",
            "c": "III e IV.",
            "d": "I, II e III.",
            "e": "I, II e IV."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Avaliar os itens I e II: o item I é verdadeiro (a história é problematização a partir do presente); o item II é verdadeiro (todas as fontes são legítimas, desde que criticadas metodologicamente).",
            "Avaliar o item III: é falso, pois História e Memória não são idênticas; a memória é subjetiva e afetiva, enquanto a história é uma operação científica crítica que analisa a memória como objeto.",
            "Avaliar o item IV: é verdadeiro, pois desconstruir o eurocentrismo significa provincializar a Europa, reconhecendo a legitimidade das outras trajetórias humanas sem desconsiderar o Ocidente. Logo, I, II e IV estão corretas, confirmando a alternativa E."
        ]
    })

    # Agora montar o arquivo markdown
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

- BENJAMIN, Walter. *Magia e Técnica, Arte e Política: Ensaios sobre Literatura e História da Cultura*. São Paulo: Brasiliense, 1987.
- BLOCH, Marc. *Apologia da História ou O Ofício de Historiador*. Rio de Janeiro: Jorge Zahar, 2001.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Etapa Ensino Médio*. Brasília: MEC, 2018.
- BRAUDEL, Fernand. *Escritos sobre a História*. São Paulo: Perspectiva, 1992.
- BURKE, Peter. *A Escola dos Annales (1929-1989): A Revolução Francesa da Historiografia*. São Paulo: EdUSP, 1997.
- HALBWACHS, Maurice. *A Memória Coletiva*. São Paulo: Vértice, 1990.
- LE GOFF, Jacques. *História e Memória*. Campinas: Editora da Unicamp, 1990.
- NORA, Pierre. *Entre Memória e História: A Problemática dos Lugares*. In: Projeto História, São Paulo, n. 10, 1993.
- TROUILLOT, Michel-Rolph. *Silenciando o Passado: Poder e a Produção da História*. Huia Editora, 2016.
""")

    return "\n".join(md)

if __name__ == "__main__":
    content = build_content()
    with open("temp_draft_c36.md", "w", encoding="utf-8") as f:
        f.write(content)
    print("Rascunho temp_draft_c36.md gerado com sucesso!")

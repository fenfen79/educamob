# -*- coding: utf-8 -*-
"""
Script de Geração e Validação das 60 Questões de Língua Portuguesa - Ensino Médio
Capítulo 53: A Segunda Fase do Modernismo: O Romance de 30 e o Regionalismo Crítico do Nordeste
Objeto: em-lp-c53-obj1-romance-de-30-graciliano-jorge-amado-rachel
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
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "O Romance de 30 consagrou-se no Modernismo brasileiro por inaugurar a vertente do regionalismo crítico, caracterizada por:",
        "alternativas": {
            "a": "Denunciar com realismo documental as contradições sociais, a opressão fundiária e a miséria humana do sertão e dos canaviais.",
            "b": "Retratar as paisagens rurais como paraísos idílicos povoados por pastores bucólicos que cantavam cantigas medievais.",
            "c": "Celebrar os barões cafeeiros do Sudeste como heróis abnegados que distribuíam terras aos imigrantes europeus.",
            "d": "Compor narrativas sentimentais focadas exclusivamente nos bailes de gala da alta aristocracia imperial.",
            "e": "Exaltar o desenvolvimento científico das grandes capitais através de relatórios de engenharia sanitária."
        },
        "gabarito": "a",
        "resolucao": "O Romance de 30 rompeu com o pitoresco romântico para desmistificar o mundo rural, expondo a violência do coronelismo e o abandono dos retirantes e operários da terra."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A obra 'O Quinze' (1930), que abriu com brilhantismo a prosa da Geração de 30, foi escrita pela jovem cearense:",
        "alternativas": {
            "a": "Rachel de Queiroz.",
            "b": "Cecília Meireles.",
            "c": "Clarice Lispector.",
            "d": "Maria Firmina dos Reis.",
            "e": "Adélia Prado."
        },
        "gabarito": "a",
        "resolucao": "Rachel de Queiroz projetou-se aos dezenove anos com 'O Quinze', romance inaugural do ciclo de 30 que retrata o flagelo da grande seca de 1915 no Ceará."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "No romance 'Vidas Secas' (1938), de Graciliano Ramos, a família de retirantes que foge da estiagem é liderada pelo vaqueiro:",
        "alternativas": {
            "a": "Fabiano.",
            "b": "Chico Bento.",
            "c": "Paulo Honório.",
            "d": "Pedro Bala.",
            "e": "Mestre José Amaro."
        },
        "gabarito": "a",
        "resolucao": "Fabiano é o protagonista de 'Vidas Secas', acompanhado de sua mulher Sinhá Vitória, dois filhos pequenos e a leal cachorra Baleia."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "Uma das características mais marcantes da construção estética de 'Vidas Secas' é a inversão de papéis humanos e animais que se expressa em:",
        "alternativas": {
            "a": "A zoomorfização do vaqueiro Fabiano e a comovente humanização dos sentimentos da cachorra Baleia.",
            "b": "A transformação mágica de camponeses em seres angelicais dotados de asas reluzentes.",
            "c": "A vitória pacífica dos retirantes contra as tropas federais por meio de sermões religiosos.",
            "d": "O enriquecimento repentino da família graças à descoberta de pepitas de ouro no rio seco.",
            "e": "O desaparecimento voluntário dos sertanejos nas cavernas profundas da floresta amazônica."
        },
        "gabarito": "a",
        "resolucao": "Enquanto Fabiano é rebaixado à condição de bicho pela falta de fala e pela opressão social, a cachorra Baleia pensa, sonha e demonstra compaixão humana."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "No romance 'São Bernardo' (1934), o narrador-personagem Paulo Honório personifica a seguinte postura social:",
        "alternativas": {
            "a": "A obsessão capitalista pela posse de terras que coisifica os seres humanos e destrói o casamento com Madalena.",
            "b": "O idealismo abolicionista de um bacharel que renuncia à sua fazenda para fundar colônias agrícolas.",
            "c": "A resignação religiosa de um monge capuchinho que dedica seus dias à oração na capela local.",
            "d": "A defesa apaixonada das reformas sindicais operárias nas linhas de montagem industriais.",
            "e": "A fuga sonhadora de um poeta lírico que viaja pelo mundo colecionando tecidos orientais."
        },
        "gabarito": "a",
        "resolucao": "Paulo Honório enxerga a vida exclusivamente pela lógica do lucro e do domínio; ao tentar tratar a esposa Madalena como propriedade, leva-a ao suicídio e termina na mais amarga solidão."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "Em 'Memórias do Cárcere' (1953), Graciliano Ramos registra com sobriedade testemunhal o seguinte fato de sua biografia:",
        "alternativas": {
            "a": "Sua prisão arbitrária pelo governo de Getúlio Vargas em 1936 e o confinamento nos porões de navios e presídios.",
            "b": "Sua participação armada como oficial de artilharia durante os confrontos da Guerra do Paraguai.",
            "c": "Sua fuga espetacular para a Europa a bordo de um submarino clandestino durante a Primeira Guerra.",
            "d": "Sua eleição vitoriosa para o cargo de governador de Alagoas com apoio dos coronéis do sertão.",
            "e": "Sua atuação como capelão militar na catequese de indígenas da bacia do Alto Xingu."
        },
        "gabarito": "a",
        "resolucao": "'Memórias do Cárcere' narra os meses em que Graciliano esteve preso sem acusação formal pelo regime varguista, convivendo com o horror carcerário e com outros perseguidos políticos."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "No romance 'Capitães da Areia' (1937), de Jorge Amado, o refúgio comunitário dos meninos em situação de rua de Salvador é:",
        "alternativas": {
            "a": "Um velho trapiche abandonado nas praias da cidade.",
            "b": "O porão luxuoso da mansão de um comendador de escravos.",
            "c": "Uma biblioteca pública desativada no centro histórico.",
            "d": "O reformatório juvenil administrado pela polícia militar.",
            "e": "Uma carruagem de trem que circulava na ferrovia suburbana."
        },
        "gabarito": "a",
        "resolucao": "Os Capitães da Areia habitam um trapiche abandonado nas areias da praia, onde constroem laços fraternos de solidariedade para sobreviver à miséria e à perseguição policial."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "O líder dos meninos no romance 'Capitães da Areia', que ao final da narrativa ingressa na militância sindical operária, é:",
        "alternativas": {
            "a": "Pedro Bala.",
            "b": "Chico Bento.",
            "c": "Fabiano.",
            "d": "Paulo Honório.",
            "e": "Ricardo Coração dos Outros."
        },
        "gabarito": "a",
        "resolucao": "Pedro Bala lidera o bando do trapiche e, ao amadurecer, canaliza sua revolta contra as injustiças sociais ingressando na luta operária revolucionária como militante da liberdade."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "No ciclo do cacau de Jorge Amado, o romance clássico que retrata a guerra sangrenta pela posse das terras de Ilhéus é:",
        "alternativas": {
            "a": "'Terras do Sem-Fim'.",
            "b": "'Vidas Secas'.",
            "c": "'O Quinze'.",
            "d": "'Fogo Morto'.",
            "e": "'São Bernardo'."
        },
        "gabarito": "a",
        "resolucao": "'Terras do Sem-Fim' (1943) narra a epopeia dramática e violenta da disputa pela mata virgem do Sequeiro Grande entre os coronéis Horácio da Silveira e Sinhô Badaró."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "Em 'O Quinze', a narrativa acompanha dois núcleos fundamentais que se entrelaçam durante a grande seca:",
        "alternativas": {
            "a": "O drama dos retirantes chefiados por Chico Bento e o romance problemático entre a professora Conceição e seu primo Vicente.",
            "b": "A revolta dos marinheiros da esquadra de guerra e as disputas diplomáticas entre diplomatas europeus.",
            "c": "A saga de garimpeiros clandestinos no sertão de Goiás e as conspirações monarquistas na corte.",
            "d": "A travessia de imigrantes alemães no porto de Santos e a fundação de fábricas de tecidos finos.",
            "e": "A peregrinação religiosa de eremitas nas montanhas do Tibete e o estudo de templos budistas."
        },
        "gabarito": "a",
        "resolucao": "Rachel de Queiroz une o sofrimento cruel da migração sertaneja na estrada à análise psicológica e afetiva de Conceição, mulher independente que desafia os costumes da época."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "Em 'O Quinze', os retirantes que chegam esfarrapados a Fortaleza são confinados pelas autoridades públicas em:",
        "alternativas": {
            "a": "'Campos de concentração' cercados por arame farpado e sentinelas armadas no bairro do Alagadiço.",
            "b": "Hotéis de luxo mantidos pela caridade das famílias ricas da aristocracia litorânea.",
            "c": "Navios mercantes fretados pelo governo britânico para transporte de operários para a Europa.",
            "d": "Fazendas estatais modelo com moradia de alvenaria e assistência médica universal gratuita.",
            "e": "Mosteiros católicos de portas abertas onde todos recebiam terras agricultáveis imediatamente."
        },
        "gabarito": "a",
        "resolucao": "Rachel registra o episódio histórico vergonhoso dos campos de concentração criados em Fortaleza para isolar as massas flageladas pela seca e mantê-las longe da vista dos ricos."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A protagonista Conceição, de 'O Quinze', destaca-se como marco pioneiro na literatura brasileira por:",
        "alternativas": {
            "a": "Afirmar sua autonomia intelectual e recusar o casamento convencional que exigiria submissão patriarcal.",
            "b": "Defender a prisão imediata de todos os operários grevistas das indústrias da capital cearense.",
            "c": "Dedicar-se exclusivamente ao bordado de tecidos e à obediência cega aos chefes políticos locais.",
            "d": "Renunciar à leitura de livros socialistas e feministas para se casar por conveniência financeira.",
            "e": "Fundar uma ordem armada de voluntárias para expulsar retirantes das praias de Fortaleza."
        },
        "gabarito": "a",
        "resolucao": "Conceição é uma mulher emancipada, professora e leitora crítica, que cuida dos desvalidos da seca e recusa abdicar de sua liberdade mental ao lado do conservador primo Vicente."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "O romancista paraibano José Lins do Rego celebrizou-se na literatura nacional por compor o ciclo de obras sobre:",
        "alternativas": {
            "a": "O Ciclo da Cana-de-Açúcar e a decadência dos engenhos banguês na Zona da Mata nordestina.",
            "b": "O ciclo da mineração de prata e esmeraldas nas galerias subterrâneas de Ouro Preto.",
            "c": "O ciclo da exploração da borracha amazônica nas matas profundas do território do Acre.",
            "d": "O ciclo do café nos casarões da Avenida Paulista durante as reformas de Pereira Passos.",
            "e": "O ciclo da navegação baleeira nas águas geladas da costa de Santa Catarina."
        },
        "gabarito": "a",
        "resolucao": "José Lins do Rego retratou a agonia do mundo patriarcal dos velhos engenhos de açúcar perante o avanço impessoal das usinas industriais modernas ('Menino de Engenho', 'Fogo Morto')."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A obra-prima definitiva de José Lins do Rego, publicada em 1943 e estruturada ao redor de três personagens trágicos, intitula-se:",
        "alternativas": {
            "a": "'Fogo Morto'.",
            "b": "'Vidas Secas'.",
            "c": "'Terras do Sem-Fim'.",
            "d": "'Capitães da Areia'.",
            "e": "'O Quinze'."
        },
        "gabarito": "a",
        "resolucao": "'Fogo Morto' constrói um magistral painel da ruína do patriarcalismo canavieiro na Paraíba através das trajetórias de Mestre José Amaro, Coronel Lula de Holanda e Capitão Vitorino."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "Em 'Fogo Morto', a expressão 'fogo morto' alude metaforicamente a:",
        "alternativas": {
            "a": "A chaminé do engenho que parou de moer cana e de deitar fumaça, marcando a falência do senhor de terras.",
            "b": "O incêndio acidental que destruiu a capela barroca da paróquia de Santa Fé durante a noite.",
            "c": "O calor sufocante das queimadas florestais provocadas por madeireiros estrangeiros no sertão.",
            "d": "A revolta armada de marinheiros que bombardearam as caldeiras a vapor dos navios da armada.",
            "e": "O fim da temporada de festas juninas nos arraiais populares da comarca de Pilar."
        },
        "gabarito": "a",
        "resolucao": "O engenho que vira 'fogo morto' é aquele cujas fornalhas se apagaram pela ruína econômica, simbolizando a morte histórica da aristocracia rural açucareira."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "No romance 'Fogo Morto', o personagem Capitão Vitorino Carneiro da Cunha ('Papa-Rabo') destaca-se como:",
        "alternativas": {
            "a": "Uma figura nobre e empobrecida, zombada como louca, mas a única com coragem ética para desafiar a tirania dos coronéis.",
            "b": "O delegado sanguinário responsável pela prisão e tortura de todos os lavradores sem-terra da várzea.",
            "c": "O proprietário bilionário que comprou todas as usinas de açúcar do estado da Paraíba à vista.",
            "d": "Um soldado desertor que roubou as joias da sacristia da igreja matriz para fugir para a capital.",
            "e": "Um pregador religioso fanático que anunciava o apocalipse cósmico para o final do ano corrente."
        },
        "gabarito": "a",
        "resolucao": "Vitorino é o 'Dom Quixote do Nordeste': montado em seu cavalo manco e esfarrapado, tem a grandeza moral de levantar a voz contra delegados corruptos em defesa dos injustiçados."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A linguagem empregada por Graciliano Ramos em seus romances é consagrada na literatura por seu traço de:",
        "alternativas": {
            "a": "Secura verbal, eliminação cirúrgica de adjetivos supérfluos e precisão contundente das palavras.",
            "b": "Prolixidade barroca cheia de metáforas ornatórias e trocadilhos bíblicos medievais.",
            "c": "Uso obrigatório de redondilhas em prosa poética para imitar cantigas pastoris lusitanas.",
            "d": "Preciosismos acadêmicos com abuso de mesóclises raras e arcaísmos latinos eruditos.",
            "e": "Incorporação desordenada de gírias modernas em língua estrangeira em todos os parágrafos."
        },
        "gabarito": "a",
        "resolucao": "Graciliano praticou a 'estética da secura': frases curtas, enxutas e desprovidas de sentimentalismo oco, onde cada vocábulo carrega o peso exato e doloroso da realidade."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP49",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "Em 'Vidas Secas', a relação de Fabiano com o fazendeiro patrão demonstra que o vaqueiro é explorado principalmente através de:",
        "alternativas": {
            "a": "Contas fraudulentas no papel que Fabiano não consegue conferir por desconhecer a matemática e a escrita formal.",
            "b": "Descontos salariais compulsórios para financiar viagens de lazer dos capatazes à Europa.",
            "c": "Obrigatoriedade de comprar joias de ouro importadas para presentear os juízes da comarca.",
            "d": "Multas abusivas aplicadas pelo governo federal sobre a exportação de couros bovinos tratados.",
            "e": "Desapropriação armada de seus cavalos de raça registrados no cartório de títulos e documentos."
        },
        "gabarito": "a",
        "resolucao": "A ignorância da escrita desarma Fabiano: o patrão branco põe 'um traço no papel' e inventa dívidas, forçando o vaqueiro a abaixar a cabeça e se conformar com a extorsão."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP48",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A queima pública de exemplares de 'Capitães da Areia' e de outros livros de Jorge Amado em 1937 decorreu de:",
        "alternativas": {
            "a": "A perseguição ideológica e censura implacável imposta pela ditadura do Estado Novo contra obras de teor social e revolucionário.",
            "b": "Uma revolta de livreiros comerciais que exigiam a devolução do dinheiro pago pelas edições impressas.",
            "c": "A acusação de que o autor havia copiado integralmente romances de cavalaria da Idade Média ibérica.",
            "d": "Um decreto municipal sanitário que determinava a destruição de papéis contaminados por febre tifóide.",
            "e": "O repúdio de sindicatos de estivadores que não admitiam a presença de crianças nas praias de Salvador."
        },
        "gabarito": "a",
        "resolucao": "Com o golpe do Estado Novo em 1937, o governo de Vargas queimou centenas de exemplares de 'Capitães da Areia' em praça pública em Salvador, tachando o livro de ameaça à ordem social."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A principal diferença entre a ficção do Romance de 30 e os romances naturalistas do final do século XIX reside no fato de que em 30:",
        "alternativas": {
            "a": "As personagens não são tratadas como aberrações biológicas determinadas pelo instinto animal, mas como seres com dignidade e consciência social.",
            "b": "Os autores defendiam a superioridade das leis da hereditariedade física sobre as escolhas morais dos indivíduos.",
            "c": "As narrativas abandonaram os problemas sociais para retratar unicamente dilemas místicos e teológicos da corte.",
            "d": "Os protagonistas conquistavam o enriquecimento fácil através de casamentos arranjados com fidalgos portugueses.",
            "e": "A natureza foi descrita como um paraíso mágico onde os trabalhadores rurais viviam em perfeita harmonia divina."
        },
        "gabarito": "a",
        "resolucao": "O Romance de 30 superou a frieza do Naturalismo: o sofrimento de Fabiano, Chico Bento e Pedro Bala decorre da injustiça política e fundiária, e não de taras genéticas incuráveis."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # ==========================================
    {
        "id": "q21",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A estrutura de 'Vidas Secas' como narrativa desmontável (treze capítulos que operam de modo quase autônomo) reflete estilisticamente:",
        "alternativas": {
            "a": "A fragmentação da própria existência dos retirantes, cujos dias se repetem em ciclos desconexos de fuga e sobrevivência.",
            "b": "A incapacidade de Graciliano Ramos de planejar romances longos com enredos lineares convencionais.",
            "c": "A exigência dos jornais diários que compravam contos semanais sem se importar com a continuidade temática.",
            "d": "A cópia deliberada de fábulas pastoris orientais traduzidas por viajantes da corte imperial inglesa.",
            "e": "O desejo de agradar aos censores do Estado Novo para evitar a apreensão das matrizes tipográficas da obra."
        },
        "gabarito": "a",
        "resolucao": "Cada capítulo é um quadro fechado da itinerância sertaneja; a descontinuidade narrativa traduz a falta de perspectiva histórica e a vida partida da família de Fabiano."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "No capítulo 'Cadeia', de 'Vidas Secas', a prisão de Fabiano pelo Soldado Amarelo evidencia que:",
        "alternativas": {
            "a": "O aparelho estatal e suas forças repressivas operavam como agentes arbitrários de intimidação e desumanização do homem pobre.",
            "b": "O vaqueiro fora detido por liderar uma facção armada de cangaceiros procurada pela justiça em três províncias.",
            "c": "A polícia agia estritamente dentro da legalidade para proteger o patrimônio público contra furtos de animais.",
            "d": "O confronto resultou de desavenças comerciais sobre a venda de terras registradas na comarca metropolitana.",
            "e": "O soldado agiu em legítima defesa após ter sido desarmado e ferido gravemente por uma foice de colheita."
        },
        "gabarito": "a",
        "resolucao": "Fabiano é preso simplesmente por ter encarado a autoridade fardada e hesitado em um jogo; a arbitrariedade do Soldado Amarelo simboliza a violência impune do Estado contra o sertanejo desarmado."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "O desfecho incerto de 'Vidas Secas' ('E a cidade grande os engoliria...') afasta o romance de ilusões ufanistas porque:",
        "alternativas": {
            "a": "Sugere que a migração para o Sul apenas substituirá a servidão do latifúndio rural pela marginalização nas favelas urbanas.",
            "b": "Garante que Fabiano e Sinhá Vitória se tornarão proprietários industriais prósperos no centro da capital paulista.",
            "c": "Comprova que o êxodo sertanejo foi solucionado com sucesso pela criação de vilas agrícolas estatais na serra.",
            "d": "Mostra que a família encontrou refúgio imediato em mansões burguesas que lhes garantiram pensões vitalícias.",
            "e": "Afirma o triunfo definitivo dos trabalhadores sobre todas as dificuldades materiais por meio da fé religiosa."
        },
        "gabarito": "a",
        "resolucao": "Graciliano não oferece saídas mágicas: a cidade grande não é a terra prometida de fartura; é a nova engrenagem que explorará os corpos dos retirantes nas periferias metropolitanas."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "Em 'São Bernardo', a incapacidade de Paulo Honório em compreender os sentimentos de Madalena decorre do fato de que:",
        "alternativas": {
            "a": "Ele foi deformado pela lógica capitalista predatória e tenta enquadrar a subjetividade humana nos moldes de contratos contábeis.",
            "b": "Madalena pertencia a uma quadrilha de falsificadores de moeda que tentava usurpar a fazenda da família.",
            "c": "O casal compartilhava a mesma obsessão fanática por ritos litúrgicos que exigiam o silêncio perpétuo no lar.",
            "d": "Paulo Honório desejava abandonar as terras para se dedicar aos estudos da botânica na Amazônia Ocidental.",
            "e": "A esposa recusava-se a aprender a ler e escrever para manter-se na ignorância sobre os negócios agrícolas."
        },
        "gabarito": "a",
        "resolucao": "Paulo Honório comprou tudo na vida: terras, bois, juízes e capatazes. Quando se casa com Madalena, espera que ela funcione como mais um bem de sua fazenda; sua lucidez moral o desespera e o enlouquece de ciúmes."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A representação da infância marginalizada em 'Capitães da Areia' desafia a moral conservadora da época porque:",
        "alternativas": {
            "a": "Mostra que a delinquência dos menores é consequência direta do abandono familiar, da fome e da negligência do Estado burguês.",
            "b": "Afirma que os meninos de rua nasceram naturalmente desprovidos de sentimentos humanos de amizade ou compaixão.",
            "c": "Defende a ampliação dos castigos físicos no reformatório como única técnica pedagógica eficaz de correção moral.",
            "d": "Comprova que as crianças praticavam roubos com o objetivo premeditado de comprar ingressos para espetáculos de ópera.",
            "e": "Sustenta que as famílias nobres de Salvador deveriam deportar os órfãos para trabalhos em minas de carvão no Sul."
        },
        "gabarito": "a",
        "resolucao": "Jorge Amado expõe a raiz social do problema: ninguém nasce bandido; as crianças do trapiche furtam para comer e sobrevivem como podem em uma cidade que lhes fechou todas as portas legítimas."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A presença das entidades e rituais do Candomblé na ficção de Jorge Amado (como em 'Capitães da Areia') exerce a função de:",
        "alternativas": {
            "a": "Valorizar a sabedoria ancestral e a rede de acolhimento e resistência espiritual das populações negras de Salvador.",
            "b": "Demonstrar a superioridade das leis eclesiásticas do catolicismo romano sobre quaisquer cultos populares de rua.",
            "c": "Ridicularizar as práticas tradicionais afro-brasileiras como heresias perigosas que deveriam ser banidas pela polícia.",
            "d": "Comprovar que as divindades das religiões de matriz africana eram criações fictícias inventadas por viajantes europeus.",
            "e": "Desestimular a organização política dos trabalhadores estivadores através da pregação do conformismo passivo."
        },
        "gabarito": "a",
        "resolucao": "O candomblé em Jorge Amado é força viva de identidade e abrigo: Iemanjá é a mãe protetora dos desvalidos, e Ogum guia a coragem das lutas populares contra a prepotência dos poderosos."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A cena da morte da criança que come raiz de mandioca-brava em 'O Quinze', de Rachel de Queiroz, sintetiza no romance:",
        "alternativas": {
            "a": "A extrema violência biológica imposta pela fome aos retirantes durante a travessia das estradas secas.",
            "b": "O sucesso de campanhas de vacinação infantil organizadas pela diretoria de higiene pública de Fortaleza.",
            "c": "A imprudência de pais abastados que permitiam que seus herdeiros brincassem nas matas sem supervisão de amas.",
            "d": "A descoberta de novas espécies vegetais comestíveis para abastecer os mercados atacadistas da comarca.",
            "e": "O castigo divino enviado à família por ter abandonado as práticas piedosas da paróquia sertaneja."
        },
        "gabarito": "a",
        "resolucao": "O episódio é de uma crueza cortante: a fome extrema obriga a criança a comer a raiz venenosa por puro desespero biológico, revelando o martírio sem filtro a que a seca submetia os flagelados."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "Em 'O Quinze', o distanciamento afetivo final entre Conceição e seu primo Vicente apoia-se em:",
        "alternativas": {
            "a": "A incompatibilidade de projetos de vida: Conceição preza sua autonomia intelectual e crítica, enquanto Vicente é apegado ao tradicionalismo patriarcal da terra.",
            "b": "A recusa de Vicente em aceitar que uma mulher de sua família soubesse ler e escrever tratados de matemática.",
            "c": "A traição financeira de Conceição que vendeu clandestinamente o gado da fazenda da avó para comerciantes ingleses.",
            "d": "A expulsão de Vicente da comarca pelo comissário de polícia em virtude de dívidas de jogo contraídas na capital.",
            "e": "A decisão de ambos de ingressarem simultaneamente em ordens monásticas de clausura no interior do Ceará."
        },
        "gabarito": "a",
        "resolucao": "O desencontro não é melodramático: Conceição compreende que casar-se com Vicente significaria ser engolida pela rotina provinciana e pelo papel submisso da esposa de fazendeiro, optando por sua soberania interior."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A postura do senhor de engenho Coronel Lula de Holanda em 'Fogo Morto' representa sociologicamente:",
        "alternativas": {
            "a": "A agonia e a ruína da aristocracia rural tradicional do açúcar que se recusou a modernizar seus métodos produtivos.",
            "b": "O triunfo inovador de fazendeiros que implantaram turbinas elétricas modernas nas caldeiras banguês.",
            "c": "A solidariedade entre patrões e trabalhadores que dividiam igualmente os lucros das colheitas no final da safra.",
            "d": "O compromisso cívico de homens de negócios que financiaram a construção de hospitais públicos na Paraíba.",
            "e": "A liderança operária combativa que organizou as primeiras ligas camponesas contra o latifúndio monocultor."
        },
        "gabarito": "a",
        "resolucao": "Lula de Holanda é a caricatura amarga da decadência: doente, fanático e orgulhoso de títulos mortos, assiste passivamente à falência do Engenho Santa Fé enquanto as usinas modernas dominam a região."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "O drama pessoal do seleiro Mestre José Amaro em 'Fogo Morto' reflete a contradição social do artesão que:",
        "alternativas": {
            "a": "Orgulha-se de não se dobrar perante os poderosos, mas reproduz a violência e o autoritarismo dentro de seu próprio lar.",
            "b": "Enriquece rapidamente com a fabricação industrial de arreios e compra as terras de todos os coronéis da várzea.",
            "c": "Lidera greves pacíficas de sapateiros para exigir aposentadoria estatal na comarca do Pilar.",
            "d": "Abandona sua oficina para se dedicar exclusivamente à pintura sacra nas paredes da capela local.",
            "e": "Converte-se em conselheiro diplomático dos governadores republicanos durante as revoltas de quartéis."
        },
        "gabarito": "a",
        "resolucao": "José Amaro tem a dignidade de quem não lambe as botas dos coronéis, mas seu rancor de classe vira veneno doméstico: massacra psicologicamente a mulher e a filha Sinhá, terminando na mais trágica desolação."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "Em 'Terras do Sem-Fim', a disputa armada pela posse da mata do Sequeiro Grande demonstra que:",
        "alternativas": {
            "a": "A riqueza da economia do cacau foi erguida sobre a violência sangrenta do latifúndio, a grilagem e a impunidade dos coronéis.",
            "b": "O cultivo das lavouras no sul da Bahia seguiu estritamente as determinações das leis trabalhistas democráticas.",
            "c": "A ocupação das terras férteis realizou-se pacificamente por meio de doações filantrópicas da cúria metropolitana.",
            "d": "Os posseiros pobres foram indenizados com vultosas quantias em dinheiro pagas pelos bancos estrangeiros.",
            "e": "O governo federal interveio militarmente para desarmar os jagunços e distribuir terras aos pequenos camponeses."
        },
        "gabarito": "a",
        "resolucao": "Jorge Amado expõe a gênese do poder coronelista no Sul da Bahia: o sangue dos posseiros e o trabuco dos jagunços adubaram a terra da qual brotaram a opulência dos palacetes de Ilhéus."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "No capítulo 'O Menino Mais Velho', de 'Vidas Secas', a curiosidade da criança sobre o significado da palavra 'inferno' revela:",
        "alternativas": {
            "a": "A carência de mediação cultural e educacional no ambiente do sertão, onde a linguagem formal é território inacessível.",
            "b": "A erudição teológica precoce da criança que debatia tratados filosóficos com o vigário da paróquia.",
            "c": "A intenção premeditada da mãe de matricular o filho em seminários eclesiásticos da capital federal.",
            "d": "O medo de que a fazenda fosse atacada por espíritos malignos anunciados pelas profecias populares.",
            "e": "O sucesso de programas governamentais de alfabetização infantil nas áreas rurais do Nordeste."
        },
        "gabarito": "a",
        "resolucao": "A criança ouve a palavra 'inferno' e quer saber o que é; a mãe Sinhá Vitória, ignorante e ocupada na lida bruta, responde com um cascudo, mostrando que a miséria priva o sertanejo até da curiosidade da infância."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A morte da cachorra Baleia em 'Vidas Secas' ganha dimensão de tragédia cósmica porque:",
        "alternativas": {
            "a": "O animal era o elo afetivo mais puro e luminoso da família, sacrificado pelo dono em um ato doloroso de desespero.",
            "b": "A cadela era um cão pastor premiado importado da Europa para vigiar os rebanhos da comarca.",
            "c": "A família pretendia vender o animal para proprietários de circos que excursionavam pela capital.",
            "d": "O sacrifício foi ordenado formalmente pelo juiz de paz em virtude de queixas de vizinhos fazendeiros.",
            "e": "Fabiano cometeu o ato com frieza sádica para demonstrar coragem e força física aos filhos."
        },
        "gabarito": "a",
        "resolucao": "Baleia era como uma filha para Sinhá Vitória e a amiga dos meninos; Fabiano atira nela com o coração sangrando de culpa, temendo a hidrofobia. O delírio da cadela morrendo é o ápice da compaixão graciliânica."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A adaptação cinematográfica de 'Vidas Secas' (1963), dirigida por Nelson Pereira dos Santos, consolidou na cultura nacional:",
        "alternativas": {
            "a": "A 'Estética da Fome' do Cinema Novo, filmando com luz natural estourada e realismo cru as feridas do subdesenvolvimento.",
            "b": "O cinema de aventuras fantasiosas nos moldes das superproduções coloridas dos estúdios norte-americanos.",
            "c": "A criação de documentários turísticos para promover a venda de imóveis rurais a investidores estrangeiros.",
            "d": "A substituição dos atores profissionais por desenhos animados cômicos destinados ao público infantil.",
            "e": "O elogio à modernização das fazendas e à harmonia pacífica entre vaqueiros e grandes latifundiários."
        },
        "gabarito": "a",
        "resolucao": "O filme de Nelson Pereira dos Santos levou a prosa despojada de Graciliano para a tela grande: sem maquiagem, sob o sol implacável da caatinga, inaugurando a linguagem visceral do Cinema Novo."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A personagem Dora, que ingressa no grupo dos 'Capitães da Areia', exerce sobre os meninos uma influência de:",
        "alternativas": {
            "a": "Afeto maternal, ternura humana e dignidade, preenchendo a carência emocional que a orfandade lhes impusera.",
            "b": "Incentivo à violência armada para planejar assassinatos de membros da congregação católica local.",
            "c": "Espionagem a serviço do reformatório policial para entregar o esconderijo do trapiche às autoridades.",
            "d": "Tentativa de desviar os recursos obtidos pelo bando para comprar roupas de gala em lojas do centro.",
            "e": "Pregação de que todos os órfãos deveriam abandonar a cidade de Salvador para trabalhar no garimpo."
        },
        "gabarito": "a",
        "resolucao": "Dora traz a delicadeza e a ternura para o trapiche: ela cuida dos doentes, limpa os ferimentos e se torna a mãe e a irmã dos meninos abandonados, sendo respeitada como sagrada por todo o bando."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "Em 'Fogo Morto', a atitude de Capitão Vitorino perante o sargento da polícia na feira do Pilar comprova que:",
        "alternativas": {
            "a": "A dignidade cidadã e a coragem ética de defender um fraco não dependem de armas, riqueza material ou aprovação social.",
            "b": "Os militares exerciam suas funções com moderação exemplar e respeito irrestrito aos direitos individuais.",
            "c": "A população local apoiava unanimemente as ordens de prisão sumária sem julgamento na feira pública.",
            "d": "Vitorino desejava impressionar as senhoras ricas da comarca para obter empréstimos bancários a juros baixos.",
            "e": "Os coronéis da várzea haviam autorizado expressamente o seleiro a desarmar os destacamentos da capital."
        },
        "gabarito": "a",
        "resolucao": "Vitorino enfrenta o fuzil da autoridade a peito aberto: enquanto a elite acovarda-se, o homem esfarrapado e tido por doido afirma os direitos de um irmão humilhado, salvando a honra da humanidade."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP49",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "No romance 'Angústia' (1936), de Graciliano Ramos, o sufocamento psíquico do protagonista Luís da Silva decorre de:",
        "alternativas": {
            "a": "A mediocridade do funcionalismo público mal remunerado, a perda da mulher amada e o rancor de classe contra o rival burguês.",
            "b": "A perseguição movida por credores internacionais em virtude da falência de suas fábricas automotivas.",
            "c": "O desespero de um jovem monarquista que pretendia restaurar o império através de revoltas armadas na Bahia.",
            "d": "A ingestão involuntária de substâncias químicas em experimentos realizados em laboratórios universitários.",
            "e": "A convocação compulsória para comandar pelotões de infantaria em guerras nas fronteiras platinas."
        },
        "gabarito": "a",
        "resolucao": "'Angústia' disseca a mente torturada do pequeno-burguês provinciano que vive de esmolas salariais e vê seu rival Julião Tavares ostentar dinheiro e seduzir Marina, explodindo no crime trágico."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "O cenário dos 'campos de concentração' descrito em 'O Quinze' evidencia que o poder público brasileiro historicamente tratava a miséria como:",
        "alternativas": {
            "a": "Caso de polícia e problema de ordem pública que devia ser reprimido, isolado e escondido das elites urbanas.",
            "b": "Prioridade humanitária atendida com reformas estruturais imediatas na distribuição de terras produtivas.",
            "c": "Oportunidade cívica para promover o pleno emprego industrial com salários dignos a todos os retirantes.",
            "d": "Acontecimento temporário solucionado com a concessão graciosa de passagens gratuitas de navio para a Europa.",
            "e": "Motivo de celebração patriótica com banquetes públicos oferecidos nas praças centrais de Fortaleza."
        },
        "gabarito": "a",
        "resolucao": "A segregação do Alagadiço expõe a faceta higienista do Estado: em vez de socorrer os cidadãos feridos pela seca, cerca-os com arame farpado para que sua visão miserável não perturbe a elite da capital."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP48",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A trajetória do menino Sem-Pernas em 'Capitães da Areia' ilustra o drama da marginalidade que engendra:",
        "alternativas": {
            "a": "O ódio profundo contra a sociedade opressora que o mutilou e perseguiu, culminando em sua escolha de morrer antes de se entregar à polícia.",
            "b": "O enriquecimento vertiginoso por meio de investimentos no mercado financeiro da bolsa de Salvador.",
            "c": "A reconciliação pacífica com o diretor do reformatório que o adotou legalmente como herdeiro universal.",
            "d": "A fundação de uma congregação religiosa dedicada à oração pacífica pelas almas de policiais corruptos.",
            "e": "A partida voluntária para estudar direito penal nas faculdades tradicionais do continente europeu."
        },
        "gabarito": "a",
        "resolucao": "Sem-Pernas é a ferida aberta da injustiça: manco, espancado desde cedo, finge ser órfão desamparado para roubar os ricos e se atira no abismo do morro rindo da polícia antes de deixar que o prendam novamente."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A relevância coletiva do Romance de 30 para a historiografia literária brasileira fundamenta-se no fato de que essas obras:",
        "alternativas": {
            "a": "Constituíram a mais vigorosa e desmistificadora radiografia das desigualdades estruturais e das lutas sociais do interior do país.",
            "b": "Convenceram o governo federal a suspender todas as atividades industriais para restabelecer a economia colonial de subsistência.",
            "c": "Provaram que a literatura de ficção devia ater-se à imitação dos romances psicológicos franceses do século dezenove.",
            "d": "Foram rejeitadas pelo público leitor por utilizarem termos excessivamente eruditos e latinizantes em todas as páginas.",
            "e": "Demonstraram a inutilidade de discutir a questão fundiária e a cidadania dos trabalhadores em livros de arte."
        },
        "gabarito": "a",
        "resolucao": "O Romance de 30 foi a consciência crítica do Brasil: desnudou o latifúndio, a seca, a miséria dos menores de rua e o fim dos engenhos, transformando o romance em instrumento cívico de combate social."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # ==========================================
    {
        "id": "q41",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A alienação linguística e social de Fabiano no capítulo 'Mudança' de 'Vidas Secas' desdobra-se em duas etapas interpretativas:",
        "alternativas": {
            "a": "Demonstra como a privação do código escrito impede o vaqueiro de fiscalizar as contas do fazendeiro e evidencia que a linguagem formal atua como instrumento de dominação de classe.",
            "b": "Comprova que o protagonista recusava a instrução escolar por considerar a escrita uma invenção prejudicial à lida com os rebanhos.",
            "c": "Revela o plano do vaqueiro de falsificar títulos da dívida pública para adquirir o domínio judicial de todas as terras da bacia do rio.",
            "d": "Confirma que os proprietários rurais do sertão remuneravam os trabalhadores com moedas de ouro importadas do continente europeu.",
            "e": "Evidencia a tentativa do coronel de ensinar latim clássico aos filhos dos empregados para integrá-los à diplomacia imperial."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Constatar a vulnerabilidade cognitiva imposta: Fabiano é um trabalhador eficiente na caatinga, mas sua fala é rústica e fragmentada; ele não sabe fazer contas complexas no papel, dependendo da boa-fé do patrão.\n- **Etapa 2:** Analisar a violência simbólica do poder: o patrão branco, que usa terno e relógio e 'sabe latim', trapaceia nas contas da colheita; ao ser confrontado, humilha Fabiano, provando que o monopólio da escrita pelas elites serve para perpetuar a exploração econômica do sertanejo analfabeto."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A construção do narrador em primeira pessoa em 'São Bernardo' (Paulo Honório) articula-se em duas etapas de análise psicológica e social:",
        "alternativas": {
            "a": "Expõe a brutalização de um proprietário que venceu pela violência da acumulação primitiva e revela a tragédia de sua lucidez tardia ao perceber-se desumanizado pela própria ganância.",
            "b": "Celebra a harmonia pacífica entre patrão e meeiros e comprova o sucesso das cooperativas agrícolas comunitárias no interior alagoano.",
            "c": "Mostra a conversão religiosa voluntária do fazendeiro que doa todos os seus bens para mosteiros beneditinos da capital.",
            "d": "Limita o relato a um manual técnico de contabilidade rural desprovido de conflitos éticos ou reflexões dramáticas íntimas.",
            "e": "Afirma a vitória moral de Paulo Honório sobre a aristocracia arruinada através do casamento harmonioso e eterno com Madalena."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Investigar a gênese do carrasco: Paulo Honório começou de baixo, foi preso, puxou faca e usou calúnias e agiotagem para comprar a fazenda São Bernardo; para ele, tudo no mundo tem um preço e deve produzir dividendos.\n- **Etapa 2:** Evidenciar o colapso subjetivo: ao tentar domesticar Madalena como se ela fosse um lote de terras ou uma junta de bois, ele a empurra para o suicídio; ao final, sozinho na casa escura, ele escreve o livro para tentar entender como se transformou em uma fera oca e desgraçada."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A evolução ideológica de Pedro Bala ao longo de 'Capitães da Areia' estrutura-se em duas etapas de conscientização política:",
        "alternativas": {
            "a": "Transita dos pequenos delitos marginais de sobrevivência individual para a liderança consciente da luta operária e grevista por emancipação coletiva.",
            "b": "Abandona os companheiros do trapiche para ingressar na guarda civil como comissário especial de perseguição a menores.",
            "c": "Enriquece através de transações de câmbio negro no porto e passa a financiar campanhas de candidatos da oligarquia baiana.",
            "d": "Decide recolher-se a conventos de clausura na Itália para se dedicar exclusivamente à pintura de afrescos sacros.",
            "e": "Converte-se em advogado particular de comerciantes ricos de Salvador encarregado de expulsar famílias dos cortiços urbanos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Despertar da solidariedade no trapiche: no início, Pedro Bala lidera as ações do bando para garantir comida e abrigo aos órfãos, atuando nos limites da criminalidade marginal permitida pela sobrevivência imediata.\n- **Etapa 2:** Integrar a revolta à história social: ao compreender que a polícia e o reformatório são braços da ordem burguesa que condena os pobres, Pedro descobre as assembleias operárias, assumindo a herança do pai (líder grevista assassinado no cais) e tornando-se comandante da revolução proletária pela liberdade real."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A tensão entre fatalidade climática e determinação social em 'O Quinze' analisa-se em duas etapas críticas:",
        "alternativas": {
            "a": "A seca opera como o detonador imediato do sofrimento físico e a estrutura fundiária excludente desvela-se como a verdadeira causa da miséria e expulsão dos retirantes.",
            "b": "A estiagem é demonstrada como a única e exclusiva responsável por todas as desigualdades econômicas existentes no Nordeste.",
            "c": "O poder público revela-se exemplarmente generoso ao distribuir títulos de terras irrigadas a todas as famílias flageladas da capital.",
            "d": "As mortes nas estradas decorrem exclusivamente da recusa dos retirantes em aceitar os alimentos oferecidos pelas autoridades civis.",
            "e": "Os fazendeiros sertanejos dividem igualmente suas reservas financeiras com os vaqueiros para impedir a migração rumo ao litoral."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Constatar o rigor da natureza: o sol inclemente seca os pastos, queima o gado e esteriliza o solo, tornando a vida biológica impossível no sertão e impelindo Chico Bento à marcha desesperada.\n- **Etapa 2:** Desmascarar a raiz política da tragédia: a seca é um fato meteorológico natural, mas o abandono de Chico Bento na estrada, a fome das crianças e o confinamento desumano no campo de concentração de Fortaleza são construções sociais das elites governantes que negam terra e dignidade ao povo humilde."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A dimensão quixotesca do Capitão Vitorino Carneiro da Cunha em 'Fogo Morto' articula-se em duas etapas interpretativas:",
        "alternativas": {
            "a": "Enfrenta a zombaria da comunidade montado em seu cavalo manco e afirma uma coragem moral desinteressada que destrona a autoridade ilegítima dos poderosos da várzea.",
            "b": "Utiliza uma armadura de ferro medieval para atacar moinhos mecânicos instalados nas margens do Rio Paraíba do Norte.",
            "c": "Trai a confiança dos camponeses pobres ao vender seus cavalos de carga aos generais da infantaria republicana.",
            "d": "Foge covardemente da feira pública ao primeiro sinal de aproximação das tropas enviadas pelo governador do estado.",
            "e": "Defende que os senhores de engenho deveriam restabelecer o comércio negreiro atlântico para aumentar a safra de açúcar."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Assumir a máscara do ridículo: com a casaca velha cheia de remendos, sapatos furados e montado em um pangaré manco, Vitorino é chamado de louco e de 'Papa-Rabo' por toda a gente do Pilar, parecendo uma figura cômica e inofensiva.\n- **Etapa 2:** Resgatar a nobreza da ética pura: quando a injustiça acontece diante de seus olhos, sua figura agiganta-se; ele peita o sargento armado e o coronel tirano, arriscando a própria vida para defender um desvalido e provando que a verdadeira nobreza está na coragem civil de quem não se cala diante do crime."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A técnica do discurso indireto livre empregada por Graciliano Ramos em 'Vidas Secas' desdobra-se em duas etapas de inovação estilística:",
        "alternativas": {
            "a": "Fundir a voz austera do narrador às hesitações rudimentares da consciência do vaqueiro sem marcas gráficas rígidas e conferir dignidade interior a um homem privado da fala formal.",
            "b": "Exigir o uso de diálogos em versos decassílabos heroicos cantados em coro pelos trabalhadores rurais da fazenda.",
            "c": "Separar formalmente com aspas e notas de rodapé eruditas cada exclamação emitida pelas personagens no romance.",
            "d": "Proibir qualquer referência aos pensamentos íntimos das figuras femininas para manter o foco exclusivo no protagonista masculino.",
            "e": "Substituir a narrativa em terceira pessoa por transcrições de laudos psiquiátricos emitidos por médicos do litoral."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desarmar a fronteira narrativa: o narrador em terceira pessoa de Graciliano não olha Fabiano de cima como um cientista burguês; ele mergulha nas dores íntimas do vaqueiro, fazendo as perguntas e angústias de Fabiano ressoarem diretamente na tessitura da prosa.\n- **Etapa 2:** Dar voz ao silenciado: porque Fabiano não domina o português dos doutores, a sociedade o julga incapaz de pensar; o discurso indireto livre resgata a complexidade psicológica e o lirismo doloroso que habitam a alma do sertanejo por trás de sua mudez aparente."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "O contraste ético e estético entre Madalena e Paulo Honório em 'São Bernardo' desdobra-se em duas etapas críticas:",
        "alternativas": {
            "a": "Opõe a sensibilidade humana solidária com os trabalhadores agrícolas à ganância patrimonial desalmada e revela a incompatibilidade entre o amor e a tirania do lucro.",
            "b": "Comprova que as mulheres letradas eram incapazes de gerenciar orçamentos domésticos em propriedades rurais do interior.",
            "c": "Demonstra a união perfeita de objetivos comerciais entre duas personalidades que buscavam unicamente a acumulação financeira.",
            "d": "Evidencia o desinteresse de Madalena pela sorte dos colonos e sua exigência de reformas luxuosas na sede da fazenda.",
            "e": "Afirma a superioridade da força física do fazendeiro sobre quaisquer tentativas de modernização pedagógica da região."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer o choque de visões de mundo: Madalena é uma professora culta, generosa e atenta à miséria dos empregados da fazenda (o pequeno Marciano, as crianças sem escola), defendendo a dignidade dos humildes; Paulo Honório enxerga os trabalhadores como meros braços mecânicos de colheita.\n- **Etapa 2:** O desfecho trágico da coisificação: incomodado pela independência moral da esposa, o fazendeiro cerca-a de espionagens e humilhações; a morte de Madalena é o preço terrível que comprova que o afeto e a consciência não podem ser comprados ou escravizados pelo dinheiro."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A crítica contundente às instituições disciplinares e ao reformatório em 'Capitães da Areia' analisa-se em duas etapas:",
        "alternativas": {
            "a": "Desmascara o reformatório como masmorra de tortura física que corrompe e brutaliza a infância e aponta a comunidade do trapiche como o verdadeiro espaço de afeto e cidadania.",
            "b": "Elogia a dedicação dos guardas policiais que ensinavam noções de etiqueta e línguas clássicas aos menores infratores.",
            "c": "Demonstra que as instituições carcerárias eram mantidas por donativos generosos oferecidos por comerciantes operários de Salvador.",
            "d": "Comprova que as crianças do trapiche preferiam o confinamento nas celas do Estado à vida em liberdade nas praias baianas.",
            "e": "Sustenta que a repressão policial sobre os menores abandonados extinguiu em definitivo os índices de violência urbana na Bahia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desvelar a hipocrisia carcerária: o Reformatório oficial é retratado por Jorge Amado como um inferno de humilhação, chibata, comida podre e isolamento sombrio, criado não para educar, mas para vingar a sociedade burguesa contra os órfãos que ela própria gerou.\n- **Etapa 2:** Consagrar o trapiche libertário: é na praia, ao lado dos companheiros de abandono, sob o amor de Dora e as cantigas de violão, que esses meninos experimentam a honra, a lealdade e a fraternidade que as instituições do Estado lhes negaram."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A recusa de Conceição ao matrimônio com Vicente em 'O Quinze' desdobra-se em duas etapas de sentido emancipatório:",
        "alternativas": {
            "a": "Rompe com o destino doméstico compulsório imposto à mulher pelo patriarcalismo sertanejo e afirma o direito à realização pessoal autônoma pelo trabalho e pelo estudo.",
            "b": "Demonstra a aversão da protagonista ao convívio social e seu desejo de viver isolada em fazendas desertas do sertão.",
            "c": "Comprova que as mulheres letradas da época deveriam ingressar compulsoriamente na vida religiosa para preservar sua honra.",
            "d": "Confirma que Conceição planejava mudar-se para a Europa com o objetivo exclusivo de contrair matrimônio com fidalgos monarquistas.",
            "e": "Afirma a superioridade financeira da família de Vicente sobre as rendas obtidas pela professora nas escolas públicas da corte."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desafiar a convenção social: na sociedade agrária do início do século XX, o casamento era visto como o único destino honroso para a mulher, à custa de sua total submissão aos desmandos do marido.\n- **Etapa 2:** Consagrar a independência intelectual: Rachel de Queiroz cria uma protagonista forte que ama o primo, mas tem a clareza de não sacrificar seus livros, suas ideias socialistas e sua liberdade por um casamento provinciano, adotando uma criança flagelada e afirmando sua soberania como mulher moderna."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A crise do artesanato tradicional personificada por Mestre José Amaro em 'Fogo Morto' analisa-se em duas etapas históricas:",
        "alternativas": {
            "a": "Retrata o esmagamento do pequeno produtor independente pela mecanização das usinas industriais e evidencia sua amargura impotente perante as transformações econômicas.",
            "b": "Celebra o enriquecimento rápido dos fabricantes de arreios de couro que monopolizaram as ferrovias estaduais.",
            "c": "Demonstra que os seleiros do interior recebiam subsídios financeiros generosos outorgados pela Coroa portuguesa.",
            "d": "Comprova a superioridade das oficinas manuais sobre os modernos complexos industriais de moagem de cana-de-açúcar.",
            "e": "Afirma a harmonia fraterna e pacífica estabelecida entre os artesãos da vila e os grandes proprietários de terras da várzea."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a obsolescência material: Mestre José Amaro é um seleiro primoroso, mas o mundo dos cavalos de sela e dos senhores patriarcais está morrendo perante o avanço impessoal das usinas a vapor e dos transportes modernos.\n- **Etapa 2:** Analisar a revolta psíquica: sem terra, sem dinheiro e sem poder, o seleiro recusa a vassalagem servil aos coronéis, mas sua revolta vira fel e rancor; incapaz de mudar as estruturas históricas, ele autodestrói sua família em um espasmo trágico de desamparo e orgulho ferido."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A agonia da cachorra Baleia no capítulo homônimo de 'Vidas Secas' desdobra-se em duas etapas de maestria narrativa:",
        "alternativas": {
            "a": "Adota o ponto de vista sensorial e afetivo do animal moribundo e projeta um paraíso de preás gordos como denúncia poética da brutalidade do cativeiro da fome na terra.",
            "b": "Limita o relato à descrição anatômica dos efeitos clínicos da hidrofobia segundo compêndios de medicina veterinária.",
            "c": "Transcreve diálogos rimados entre a cadela e os santos católicos que descem dos céus para confortar os retirantes.",
            "d": "Comprova que o sacrifício do animal decorreu do desejo de Fabiano de vender a pele do cão a curtumes da capital.",
            "e": "Afirma a indiferença moral do vaqueiro diante da morte de seres vivos que não produziam rendimentos agrícolas diretos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Mergulhar na alma do bicho: Graciliano realiza o prodígio lírico de narrar a morte a partir da perspectiva de Baleia; a cadela sente o peso do chumbo, lambe as patas, olha para o dono com amor perdoador e não compreende por que foi ferida por quem sempre protegeu.\n- **Etapa 2:** Erigir a utopia do paraíso: no delírio da morte, Baleia não sonha com riquezas humanas; sonha com preás gordos correndo em uma caatinga farta onde ninguém passa fome; sua morte comovente acusa a violência dos homens e a crueldade do mundo com uma força lírica inesquecível."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "O choque dramático entre a natureza e a ganância humana em 'Terras do Sem-Fim' estrutura-se em duas etapas:",
        "alternativas": {
            "a": "Apresenta a floresta equatorial como força telúrica imensa e hostil e desvenda como a corrida pelo enriquecimento do cacau transforma homens em feras assassinas ensopadas de sangue.",
            "b": "Descreve a mata do Sequeiro Grande como um jardim botânico pacífico cultivado por monges beneditinos da corte.",
            "c": "Comprova que os coronéis de Ilhéus agiam movidos exclusivamente por sentimentos humanitários de preservação ambiental.",
            "d": "Demonstra a vitória pacífica dos pequenos posseiros através de acordos judiciais homologados pelo Supremo Tribunal Federal.",
            "e": "Afirma que o cultivo do cacau foi abandonado pelos fazendeiros em favor da pecuária leiteira extensiva na serra."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Pintar a grandeza trágica da mata: a floresta do Sequeiro Grande é uma muralha verde colossal, impenetrável, chuvosa e cheia de perigos naturais, desafiando a presunção dos desbravadores.\n- **Etapa 2:** Expor a ferocidade da cobiça: na ânsia de derrubar as árvores e plantar o fruto de ouro do cacau, os coronéis armam jagunços, queimam casebres e degolam famílias inteiras de caboclos; o cacau que brota doce para exportação é amargo do sangue dos que morreram sob as árvores tombadas."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A abordagem sociológica do fenômeno da seca na obra de Rachel de Queiroz desdobra-se em duas etapas:",
        "alternativas": {
            "a": "Recusa o melodrama lacrimoso piegas e expõe com contenção documental como o flagelo climático revela a fratura social entre as elites indiferentes e os desvalidos da terra.",
            "b": "Afirma que a ausência de chuvas no Ceará foi uma invenção de jornais de oposição para desestabilizar o governo da República.",
            "c": "Comprova que os retirantes possuíam poupanças bancárias seguras que lhes permitiram comprar passagens de primeira classe em paquetes a vapor.",
            "d": "Propõe que a população sertaneja seja convertida a cultos místicos para atrair chuvas miraculosas por meio de danças rituais.",
            "e": "Sustenta que as famílias flageladas deveriam permanecer em suas terras calcinadas para não incomodar os veranistas das praias de Fortaleza."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Despir a narrativa de sentimentalismo fácil: Rachel escreve com a sobriedade de quem testemunhou a seca aos cinco anos de idade; suas frases são limpas, contidas e diretas, sem adjetivações excessivas ou choradeiras retóricas.\n- **Etapa 2:** Evidenciar o abismo de classes: o livro mostra o retirante bebendo água de lama enquanto os ricos passeiam de automóvel na cidade alta; a secura do estilo torna o choque das desigualdades ainda mais perturbador e indiscutível."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A decadência física e mental do Coronel Lula de Holanda em 'Fogo Morto' analisa-se em duas etapas de sentido alegórico:",
        "alternativas": {
            "a": "Seus ataques de epilepsia e autoritarismo fanático simbolizam a degeneração biológica e moral de uma classe senhorial que perdeu sua função histórica e econômica.",
            "b": "Revelam o sucesso de suas políticas públicas sanitárias que erradicaram epidemias de febre amarela nas terras do engenho Santa Fé.",
            "c": "Comprovam sua dedicação incansável ao trabalho manual na lavoura ao lado de colonos e trabalhadores assalariados.",
            "d": "Demonstram a conversão pacífica do proprietário aos ideais do anarquismo operário após viagens formativas à Europa.",
            "e": "Evidenciam sua capacidade inovadora de renegociar dívidas bancárias e modernizar as caldeiras da fábrica de açúcar."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Mapear a decrepitude do patriarca: Lula de Holanda vive de aparências em um casarão caindo aos pedaços, trancado com sua bíblia e atormentado por convulsões epilépticas, enquanto trata com grosseria a esposa e os vizinhos.\n- **Etapa 2:** Decodificar a alegoria do banguê: a ruína do senhor é a ruína do próprio sistema do engenho banguê arcaico; incapaz de se adaptar às usinas mecanizadas, a aristocracia senhorial apodrece em seu orgulho estéril até que suas chaminés se apaguem para sempre."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A postura de Fabiano no capítulo 'O Mundo Coberto de Penas' em 'Vidas Secas' estrutura-se em duas etapas de desespero trágico:",
        "alternativas": {
            "a": "Contempla a chegada das aves migratórias (arribações) como anúncio fatal da nova seca e toma a dolorosa decisão de abandonar novamente a terra antes da aniquilação total.",
            "b": "Comemora a aproximação dos pássaros como sinal milagroso de chuvas torrenciais que fecundarão as pastagens do vale.",
            "c": "Decide vender todos os seus rebanhos para construir um santuário religioso dedicado a São Francisco nas montanhas.",
            "d": "Confirma a intenção de sua família de permanecer na fazenda mesmo sem água potável ou alimentos para o gado.",
            "e": "Afirma a confiança inabalável do vaqueiro na proteção legal das autoridades policiais da comarca metropolitana."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer o presságio da morte: ao ver os bandos de arribações descendo para beber a pouca água da cacimba e devorar as sementes que restavam, Fabiano atira nas aves, mas percebe o horror inevitável: elas são o aviso alado de que a seca está de volta.\n- **Etapa 2:** Reiniciar o ciclo infernal da retirada: não há trégua para os desvalidos; juntando a trouxa magra de farinha e os filhos esqueléticos, a família põe o pé na poeira da estrada novamente, condenada a uma fuga sem fim sob o sol causticante."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP48",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "O destino individual de cada um dos membros dos 'Capitães da Areia' ao final do romance desdobra-se em duas etapas de sentido sociológico:",
        "alternativas": {
            "a": "Distribui os jovens por diferentes caminhos da vida social (a luta operária, o sacerdócio, as artes plásticas, a malandragem urbana e o crime) e demonstra que a infância periférica encerra potências múltiplas sufocadas pela opressão de classe.",
            "b": "Obriga todos os meninos a ingressarem compulsoriamente nas academias de oficiais da Marinha de Guerra do Brasil.",
            "c": "Comprova que todas as crianças abandonadas terminam inevitavelmente nas penitenciárias de segurança máxima do Estado.",
            "d": "Revela o enriquecimento homogêneo de todo o grupo através da herança de títulos territoriais na comarca de Ilhéus.",
            "e": "Mostra a decisão coletiva dos órfãos de abandonarem a cidade para viver em aldeias indígenas isoladas no sertão baiano."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Diversificar os caminhos dos excluídos: Jorge Amado não reduz os meninos a um estereótipo único; Pedro Bala vai para o sindicato; Professor torna-se um grande pintor que retrata a dor de seu povo; Pirulito vira padre; Volta Seca ingressa no cangaço de Lampião; Gato vira malandro de cassino.\n- **Etapa 2:** Resgatar a dignidade dos marginalizados: essa dispersão comprova a tese central do livro: os meninos do trapiche eram seres cheios de talento, sensibilidade e imaginação que só precisavam de uma oportunidade justa para brilhar na sociedade."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A linguagem despojada de 'O Quinze', despida de adjetivos melodramáticos, analisa-se em duas etapas de intenção comunicativa:",
        "alternativas": {
            "a": "Potencializa a gravidade e o horror da estiagem ao confiar na força nua dos fatos descritos e aproxima a prosa de ficção do testemunho documental inquestionável.",
            "b": "Demonstra a falta de vocabulário da jovem autora que desconhecia as regras de concordância sintática da língua culta.",
            "c": "Pretende imitar as bulas de remédios e manuais farmacêuticos importados da Alemanha pela cúria episcopal.",
            "d": "Afirma a superioridade dos relatórios contábeis sobre as obras de criação literária ou reflexão artística.",
            "e": "Busca evitar a censura governamental suprimindo qualquer referência aos acontecimentos reais ocorridos no Ceará."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A força da secura documental: em vez de dizer ao leitor como ele deve se sentir com adjetivos sentimentais ('terrível', 'monstruoso', 'pavoroso'), Rachel apenas mostra o fato nu: o menino chupando o seio murcho que só deita pus, a trouxa de farinha acabando, a poeira cobrindo os pés em sangue.\n- **Etapa 2:** O impacto ético da verdade: a frieza cirúrgica da descrição desmascara qualquer tentativa de dourar a pílula; a realidade sertaneja fala por si mesma com uma gravidade que dispensa qualquer artifício de retórica."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP49",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A representação das relações de trabalho no campo em 'São Bernardo' e 'Vidas Secas' articula-se em duas etapas de crítica à ordem fundiária:",
        "alternativas": {
            "a": "Desmascara as práticas de endividamento forçado, a ausência de direitos e a violência física e simbólica como pilares de sustentação do latifúndio no Brasil.",
            "b": "Comprova o funcionamento harmônico e exemplar dos contratos de trabalho regidos pelas leis de proteção social da época imperial.",
            "c": "Demonstra que os camponeses e vaqueiros eram os verdadeiros proprietários dos lucros gerados pela colheita do algodão e do milho.",
            "d": "Elogia o papel da polícia militar como mediadora neutra e pacífica nas disputas entre fazendeiros e colonos rurais.",
            "e": "Afirma a necessidade de transferir todas as terras produtivas para o controle de corporações financeiras estrangeiras."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Revelar a engrenagem do cativeiro por dívida: tanto em São Bernardo quanto na fazenda onde Fabiano trabalha, o trabalhador nunca consegue juntar um tostão; o patrão cobra pela comida, cobra pelo rancho, altera os cadernos de contas e mantém o homem eternamente preso à terra alheia.\n- **Etapa 2:** Desvelar a cumplicidade do Estado: se o vaqueiro ou o meeiro tenta reclamar seus direitos, a resposta do patrão é a polícia ou o capanga; o romance de 30 foi o primeiro a provar que a escravidão formal acabou em 1888, mas continuou viva nas estruturas semifeudais do latifúndio brasileiro."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "O conflito trágico de classes em 'Fogo Morto' através da figura de Mestre José Amaro estrutura-se em duas etapas de tensão social:",
        "alternativas": {
            "a": "O seleiro encarna a recusa altiva da submissão servil aos senhores de engenho e, ao mesmo tempo, experimenta o desespero e o isolamento de quem não tem poder econômico para transformar a ordem opressiva.",
            "b": "O artesão enriquece através de transações de gado e torna-se o novo senhor do Engenho Santa Fé com aplausos de toda a várzea.",
            "c": "José Amaro converte-se em espião das forças policiais encarregado de delatar os planos de fuga de camponeses pobres.",
            "d": "O protagonista aceita pacientemente as humilhações impostas pelos coronéis em troca de doações para a festa da padroeira.",
            "e": "O artesão lidera um movimento armado vitorioso que desapropria todas as usinas industriais de açúcar da Paraíba."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** A revolta da dignidade plebeia: José Amaro diz na cara dos poderosos que não tem rabo preso com ninguém, não pede favores ao coronel Lula e não se curva diante da empáfia dos latifundiários, afirmando o valor de seu ofício honrado.\n- **Etapa 2:** O beco sem saída do individualismo rancoroso: sozinho, sem organização política coletiva e amargurado pela decadência, o seleiro é esmagado pelo isolamento social; sua recusa vira ódio destrutivo dentro de casa, provando a tragédia de um homem com consciência de classe, mas sem horizonte histórico de libertação."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "romance-de-30-graciliano-jorge-amado-rachel",
        "enunciado": "A atualidade sociológica e política do Romance de 30 no Brasil do século XXI analisa-se em duas etapas de reflexão crítica:",
        "alternativas": {
            "a": "Constata a permanência da concentração fundiária, da vulnerabilidade da infância periférica e da violência institucional e reafirma essas obras como patrimônio indispensável de conscientização e cidadania.",
            "b": "Demonstra que todas as questões agrárias e desigualdades urbanas retratadas na década de 1930 foram integralmente erradicadas no país.",
            "c": "Comprova que a literatura regionalista perdeu qualquer interesse formativo após a industrialização completa da agricultura contemporânea.",
            "d": "Afirma que os romances da Geração de 30 devem ser lidos unicamente como peças de entretenimento exótico sobre o folclore do passado.",
            "e": "Sustenta que as narrativas de Graciliano e Jorge Amado devem ser substituídas por manuais de gestão corporativa e finanças digitais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a atualidade dolorosa das feridas sociais: o Brasil do século XXI ainda convive com o trabalho escravo contemporâneo no campo, com a violência policial nas favelas contra jovens negros parecidos com os Capitães da Areia e com o desamparo de famílias sem teto como a de Fabiano.\n- **Etapa 2:** Celebrar o poder transformador da literatura: ler Graciliano Ramos, Jorge Amado, Rachel de Queiroz e José Lins do Rego não é olhar para o passado; é adquirir lucidez crítica e empatia ética para lutar por um país verdadeiramente justo, onde nenhuma criança tenha de chorar de fome em um trapiche abandonado e nenhum vaqueiro seja tratado como bicho."
    }
]

def balancear_questoes():
    distribuicao = collections.Counter(GABARITO_ALVO)
    print(f"Distribuição de Gabarito Cap 53: {dict(distribuicao)}")
    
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
    md.append('objeto_de_conhecimento: "O Romance de 30 e o Regionalismo Crítico (Graciliano Ramos, Jorge Amado, Rachel de Queiroz e José Lins do Rego)"')
    md.append('ebook_fonte: "em-lp-c53-obj1-romance-de-30-graciliano-jorge-amado-rachel.md"')
    md.append('habilidades: "EM13LP46, EM13LP48, EM13LP49, EM13LP52"')
    md.append('total_exercicios: 60')
    md.append('distribuicao:')
    md.append('  basico: 20')
    md.append('  intermediario: 20')
    md.append('  dificil: 20')
    md.append("---\n")
    
    md.append("# Exercícios: O Romance de 30 e o Regionalismo Crítico do Nordeste\n")
    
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
    md.append("- AMADO, Jorge. *Capitães da areia*. Rio de Janeiro: José Olympio, 1937. Edição comemorativa: São Paulo: Companhia das Letras, 2008.")
    md.append("- AMADO, Jorge. *Terras do sem-fim*. São Paulo: Martins, 1943. Edição comentada: São Paulo: Companhia das Letras, 2009.")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC): Ensino Médio*. Brasília: MEC/SEB, 2018.")
    md.append("- CANDIDO, Antonio. *Ficção e confissão: ensaio sobre Graciliano Ramos*. Rio de Janeiro: Editora 34, 1992.")
    md.append("- CANDIDO, Antonio. *Os bichos do subterrâneo*. In: *Tese e antítese*. 5. ed. Rio de Janeiro: Ouro sobre Azul, 2004.")
    md.append("- QUEIROZ, Rachel de. *O Quinze*. Fortaleza: Estabelecimento Gráfico Urânia, 1930. Edição comemorativa: Rio de Janeiro: José Olympio, 2015.")
    md.append("- RAMOS, Graciliano. *Vidas secas*. Rio de Janeiro: José Olympio, 1938. Edição comentada: Rio de Janeiro: Record, 2019.")
    md.append("- RAMOS, Graciliano. *São Bernardo*. Rio de Janeiro: Ariel, 1934. Edição crítica: Rio de Janeiro: Record, 2018.")
    md.append("- REGO, José Lins do. *Fogo morto*. Rio de Janeiro: José Olympio, 1943. Edição crítica: São Paulo: Global, 2015.")
    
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
    draft_path = "temp_draft_lp_em_c53.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # 5. Executar o Validador Oficial da Educamob
    target_path = "content/medio/volume-unico/lingua-portuguesa/cap-53-modernismo-2-fase-romance-30-nordeste/ebooks/em-lp-c53-obj1-romance-de-30-graciliano-jorge-amado-rachel-exercicios.md"
    cmd = ["python", "validador_educamob.py", draft_path, target_path]
    print(f"Executando validador: {' '.join(cmd)}")
    
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print("STDERR:\n", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n[SUCESSO] Capítulo 53 validado e salvo com sucesso em {target_path}!")

if __name__ == "__main__":
    validar_e_gerar()

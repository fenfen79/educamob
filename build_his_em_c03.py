# -*- coding: utf-8 -*-
"""
Builder para Lista de Exercícios - História Ensino Médio - Capítulo 03
Objeto: A Centralização do Poder e o Absolutismo Monárquico na Idade Moderna
Destino: content/medio/volume-unico/historia/eixo-1-poder-cidadania/cap-03-centralizacao-poder-absolutismo-moderno/ebooks/em-his-c03-centralizacao-poder-absolutismo-moderno-exercicios.md
"""

import os
import sys
import re
import subprocess
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

dir_base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
caminho_final = os.path.join(dir_base, r"content\medio\volume-unico\historia\eixo-1-poder-cidadania\cap-03-centralizacao-poder-absolutismo-moderno\ebooks\em-his-c03-centralizacao-poder-absolutismo-moderno-exercicios.md")
arquivo_temporario = os.path.join(dir_base, "temp_draft_c03.md")

slug_objeto = "a-centralizacao-do-poder-e-o-absolutismo-monarquico"

# 20 Básicas (q01-q20)
# Gabaritos: C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B
basicas = [
    # q01 - Gab C
    (
        "EM13CHS101",
        "Qual transformação militar facilitou a quebra da autonomia dos senhores feudais e o fortalecimento das monarquias?",
        [
            "O retorno exclusivo de arqueiros a cavalo em substituição às armaduras pesadas de ferro.",
            "A proibição papal da criação de regimentos regulares de infantaria em todo o continente.",
            "A introdução da artilharia com pólvora e a formação de exércitos permanentes financiados pela Coroa.",
            "O desarmamento voluntário dos barões provinciais para apoiarem a expansão das feiras da Champagne.",
            "A contratação de milícias camponesas sem remuneração chefiadas por frades das ordens mendicantes."
        ],
        "C",
        "O custo elevado dos canhões e das tropas regulares transferiu o monopólio da força militar para o Estado monárquico."
    ),
    # q02 - Gab D
    (
        "EM13CHS603",
        "No processo de unificação jurídica dos Estados Nacionais Modernos, qual tradição jurídica foi redescoberta e adotada?",
        [
            "As leis orais dos povos vikings baseadas no duelo físico de chefes guerreiros.",
            "O código tribal germânico que dividia os territórios conquistados por sorteio.",
            "Os costumes feudais locais que proibiam o comércio inter-regional de manufaturas.",
            "O Direito Romano clássico, que conferia autoridade soberana ao governante e protegia a propriedade.",
            "As normas teocráticas babilônicas centradas na aplicação estrita da lei de talião."
        ],
        "D",
        "O Direito Romano fortaleceu a soberania régia centralizada e forneceu segurança para os contratos mercantis da burguesia."
    ),
    # q03 - Gab E
    (
        "EM13CHS101",
        "Quem formava a chamada nobreza de toga (noblesse de robe) criada na administração monárquica francesa?",
        [
            "Cavaleiros medievais que se recusavam a usar roupas de seda durante as campanhas militares.",
            "Sacerdotes bispos que abandonavam a batina para combater revoltas camponesas armadas.",
            "Grandes agricultores rurais que viviam confinados em castelos sem contato com os centros urbanos.",
            "Artesãos assalariados que fabricavam armaduras de aço para a guarda pessoal do rei em Paris.",
            "Burgueses letrados e juristas que compravam cargos burocráticos e administrativos do Estado."
        ],
        "E",
        "A nobreza de toga era composta por funcionários de origem burguesa que ascenderam mediante cargos burocráticos e judiciais."
    ),
    # q04 - Gab A
    (
        "EM13CHS603",
        "Qual tese central sobre a moral política foi inaugurada por Nicolau Maquiavel em sua obra O Príncipe?",
        [
            "A autonomia da política em relação à moral cristã privada, orientada pela Razão de Estado.",
            "A subordinação absoluta de qualquer governante às encíclicas teológicas emitidas pelo bispo de Roma.",
            "O dever de o príncipe governar sempre com ingenuidade e piedade mesmo em contextos de traição.",
            "A defesa da tirania sádica como meta final para agradar divindades pagãs do mar Mediterrâneo.",
            "A proibição do uso de exércitos nacionais em favor de mercenários estrangeiros desarmados."
        ],
        "A",
        "Maquiavel fundou o realismo político moderno, separando a conduta de Estado dos preceitos da moral religiosa individual."
    ),
    # q05 - Gab B
    (
        "EM13CHS605",
        "No vocabulário político maquiaveliano, como se define a interação entre os conceitos de Virtù e Fortuna?",
        [
            "Virtù é a fé cristã nas Escrituras Sagradas, e Fortuna é a riqueza em moedas acumulada pelo comércio.",
            "Virtù é a capacidade estratégica e energia do líder, e Fortuna representa as circunstâncias e o acaso.",
            "Virtù é a obediência cega aos nobres da corte, e Fortuna é a vitória garantida por milagres divinos.",
            "Virtù é o desapego de bens materiais, e Fortuna é o castigo cósmico reservado a generais derrotados.",
            "Virtù é o treinamento físico dos marinheiros, e Fortuna é a posse de caravelas artilhadas com pólvora."
        ],
        "B",
        "Virtù é a capacidade tática de agir conforme o momento, enquanto Fortuna são as condições históricas imprevisíveis."
    ),
    # q06 - Gab C
    (
        "EM13CHS603",
        "Como o jurista francês Jean Bodin definiu a característica essencial da soberania em Os Seis Livros da República?",
        [
            "Um mandato rotativo anual concedido por sindicatos de tecelões das cidades flamengas.",
            "Uma concessão provisória revogável a qualquer instante mediante assembleias populares locais.",
            "O poder supremo, perpétuo e indivisível de dar leis a todos os súditos sem necessidade de consentimento.",
            "A divisão idêntica do comando governamental entre reis católicos e calvinistas huguenotes.",
            "A obrigação de que todos os decretos reais fossem previamente votados por tropas de infantaria."
        ],
        "C",
        "Para Bodin, a soberania é indivisível e absoluta: o soberano faz a lei geral sem depender da aprovação dos súditos."
    ),
    # q07 - Gab D
    (
        "EM13CHS605",
        "De acordo com Thomas Hobbes em Leviatã, como se caracteriza a vida dos homens no chamado Estado de Natureza?",
        [
            "Uma convivência idílica e pacífica onde todos repartem espontaneamente os frutos da terra.",
            "Uma comunidade cristã perfeita governada por mandamentos monásticos de pobreza e caridade.",
            "Um sistema democrático direto inspirado nas assembleias cívicas e praças da Grécia arcaica.",
            "Uma condição de guerra de todos contra todos, marcada pelo medo constante da morte violenta.",
            "Uma rede organizada de comércio marítimo livre de quaisquer impostos ou barreiras fiscais."
        ],
        "D",
        "No Estado de Natureza hobbesiano, a ausência de um poder comum soberano gera insegurança e conflito permanente."
    ),
    # q08 - Gab E
    (
        "EM13CHS603",
        "Por qual motivo os indivíduos decidem celebrar o Contrato Social segundo a teoria política de Hobbes?",
        [
            "Para restaurar as antigas dinastias faraônicas e financiar construções de pirâmides monumentais.",
            "Para eliminar o uso de moedas metálicas e restabelecer a economia de trocas de mercadorias.",
            "Para transferir as fábricas e manufaturas para o controle cooperativo de artesãos urbanos.",
            "Para eleger um colégio de bispos encarregado de redistribuir terras e gado entre camponeses.",
            "Para escapar da violência mútua, transferindo seu poder a um Soberano que garanta a paz civil."
        ],
        "E",
        "O pacto social hobbesiano nasce do cálculo racional de autopreservação: cede-se a liberdade privada em troca de segurança e ordem."
    ),
    # q09 - Gab A
    (
        "EM13CHS603",
        "Qual era o fundamento da autoridade monárquica defendido por Jacques Bossuet na corte francesa de Luís XIV?",
        [
            "A Teoria do Direito Divino, segundo a qual o rei é ministro direto de Deus na Terra.",
            "O consentimento periódico do povo manifestado em plebiscitos anuais realizados na capital.",
            "A vitória eleitoral em disputas parlamentares organizadas pela burguesia financeira.",
            "A submissão do reino às determinações tomadas pelos tribunais de inquisição de Roma.",
            "O poder militar de generais mercenários que comandassem as tropas de cavalaria na fronteira."
        ],
        "A",
        "Bossuet afirmava que a autoridade do rei provém diretamente de Deus, tornando qualquer desobediência um pecado sacrílego."
    ),
    # q10 - Gab B
    (
        "EM13CHS101",
        "Qual sentido político tem a célebre frase 'O Estado sou eu' atribuída ao rei francês Luís XIV?",
        [
            "A admissão de que a monarquia francesa havia sido superada pelo poder de corporações mercantis.",
            "A concentração de toda a autoridade soberana e das decisões governamentais na pessoa do monarca.",
            "A renúncia voluntária do rei em favor de um conselho de nobres eleitos em assembleias provinciais.",
            "A divisão da administração nacional em dezenas de repúblicas autônomas geridas por camponeses.",
            "A subordinação definitiva das leis francesas aos decretos promulgados pelo parlamento britânico."
        ],
        "B",
        "A máxima resume a personificação do Estado no corpo do soberano, ápice da centralização absolutista do Rei-Sol."
    ),
    # q11 - Gab C
    (
        "EM13CHS603",
        "Em seu estudo A Sociedade de Corte, como o sociólogo Norbert Elias explica a função do Palácio de Versalhes?",
        [
            "Como uma fábrica têxtil criada pelo governo para baratear o custo das roupas de linho camponesas.",
            "Como um quartel militar reservado ao treinamento exclusivo de marinheiros da frota ultramarina.",
            "Como um espaço de controle e domesticação da nobreza, endividada e dependente dos favores do rei.",
            "Como um santuário ecológico destinado à preservação de espécies animais ameaçadas de extinção.",
            "Como uma universidade pública aberta a todos os artesãos e camponeses da região de Paris."
        ],
        "C",
        "Elias demonstra que Versalhes atraiu a nobreza guerreira para a corte, transformando-a em nobreza cortesã disciplinada pela etiqueta."
    ),
    # q12 - Gab D
    (
        "EM13CHS101",
        "Como se articulava a aliança entre a monarquia absoluta e a burguesia comercial na Idade Moderna?",
        [
            "A burguesia assumia o comando das tropas de infantaria e o rei fechava as companhias de comércio.",
            "Os comerciantes pagavam tributos em cereais e o rei distribuía terras públicas da Coroa aos camponeses.",
            "O monarca transferia os portos para a Igreja e os banqueiros financiavam construções de mosteiros rurais.",
            "A burguesia financiava a máquina estatal em troca de unificação de mercados e monopólios comerciais.",
            "Os mercadores declaravam greves gerais para obrigar o Estado a extinguir as tarifas alfandegárias."
        ],
        "D",
        "A Coroa concedia segurança jurídica, padronização de moedas e proteção mercantil em troca de receitas e empréstimos burgueses."
    ),
    # q13 - Gab E
    (
        "EM13CHS603",
        "O que caracterizou a política econômica mercantilista adotada pelo ministro Jean-Baptiste Colbert na França?",
        [
            "A abertura total dos portos franceses à entrada de navios e tecidos ingleses sem cobrança de taxas.",
            "A desregulamentação das manufaturas e a proibição da exploração de colônias nas ilhas do Caribe.",
            "A entrega da cobrança de impostos aduaneiros a ligas de camponeses organizadas no interior do país.",
            "O fechamento das minas de prata da América para incentivar a circulação de moedas feitas de cerâmica.",
            "O forte intervencionismo estatal, fomento de manufaturas de luxo e busca de balança comercial favorável."
        ],
        "E",
        "O colbertismo baseava-se no protecionismo aduaneiro, estímulo a produtos manufaturados de exportação e retenção de metais preciosos."
    ),
    # q14 - Gab A
    (
        "EM13CHS101",
        "Qual obra de teoria política reflete criticamente a centralização absolutista em Portugal no final da Idade Média?",
        [
            "A consolidação monárquica pioneira com a Revolução de Avis em 1385, unindo Coroa e burguesia mercantil.",
            "A proclamação da república democrática de camponeses livres em Lisboa sem a presença de nobres.",
            "A divisão do território português em feudos soberanos independentes sob o comando de bispos espanhóis.",
            "A proibição da navegação costeira para impedir que comerciantes estrangeiros comprassem peixes.",
            "A adoção das leis da Magna Carta inglesa para destituir o rei D. João I e fechar os estaleiros."
        ],
        "A",
        "Portugal centralizou precocemente seu Estado com a dinastia de Avis, viabilizando o projeto de expansão marítima."
    ),
    # q15 - Gab B
    (
        "EM13CHS605",
        "Diferentemente da França, por qual razão a Inglaterra não consolidou um absolutismo monárquico pleno no século XVII?",
        [
            "Porque os camponeses ingleses derrotaram os nobres e proclamaram a abolição imediata da Coroa.",
            "Porque o Parlamento inglês barrou pretensões absolutistas dos Stuart, culminando na monarquia constitucional.",
            "Porque o país foi conquistado por exércitos da Espanha católica que impuseram o modelo de vice-reinos.",
            "Porque os bispos anglicanos proibiram a cobrança de quaisquer tributos sobre terras senhoriais da ilha.",
            "Porque a marinha britânica recusou-se a navegar sem autorização direta dos sacerdotes escoceses."
        ],
        "B",
        "As Revoluções Inglesas (Puritana e Gloriosa) limitaram a autoridade régia, subordinando a Coroa às decisões do Parlamento."
    ),
    # q16 - Gab C
    (
        "EM13CHS603",
        "Em Linhagens do Estado Absolutista, o historiador Perry Anderson sustenta que a monarquia absoluta foi:",
        [
            "Uma ditadura operária que visava preparar a revolução socialista nas cidades industriais modernas.",
            "Um governo burguês direto que destruiu por completo os títulos e propriedades da antiga nobreza.",
            "Um aparelho de dominação feudal reorganizado e centralizado para proteger a classe senhorial ameaçada.",
            "Uma confederação pacífica de tribos camponesas dedicadas à preservação de florestas nativas comunais.",
            "Uma extensão das corporações de padeiros que assumiram o poder militar após a Peste Negra de 1348."
        ],
        "C",
        "Anderson argumenta que o absolutismo manteve a supremacia da nobreza sob uma nova carapaça militar centralizada."
    ),
    # q17 - Gab D
    (
        "EM13CHS101",
        "Qual fator desmente a ideia comum de que o rei absolutista podia governar com poder ilimitado e sem restrições?",
        [
            "A existência de satélites espiões e tribunais internacionais que fiscalizavam todas as decisões reais.",
            "A obrigação de que cada lei escrita fosse submetida a referendo popular de homens e mulheres adultos.",
            "A proibição do uso de armas de fogo por soldados do exército régio em territórios habitados por nobres.",
            "Os limites práticos impostos por privilégios fiscais de nobres, costumes locais e lentidão nas comunicações.",
            "A fiscalização diária exercida por embaixadores chineses instalados nos principais palácios europeus."
        ],
        "D",
        "O poder absolutista negociava com elites locais, respeitava isenções da nobreza e enfrentava limitações logísticas concretas."
    ),
    # q18 - Gab E
    (
        "EM13CHS605",
        "Qual foi o impacto da revogação do Édito de Nantes (Édito de Fontainebleau, 1685) decretada por Luís XIV?",
        [
            "A concessão de plena liberdade religiosa a todas as comunidades muçulmanas e judaicas da França.",
            "A renúncia do rei ao título católico de majestade e a conversão de Versalhes em um templo protestante.",
            "A abolição dos impostos cobrados sobre as manufaturas têxteis pertencentes a comerciantes calvinistas.",
            "A proibição do culto católico tradicional em todas as paróquias rurais das províncias do norte.",
            "A proibição do protestantismo e a fuga em massa de huguenotes artesãos e mercadores para outros países."
        ],
        "E",
        "A imposição da uniformidade católica provocou o êxodo de milhares de protestantes qualificados, afetando a economia francesa."
    ),
    # q19 - Gab A
    (
        "EM13CHS101",
        "Na estética barroca de exaltação monárquica, o símbolo do Sol escolhido por Luís XIV expressava:",
        [
            "O centro da ordem do reino, fonte de luz, calor e harmonia que movia todos os corpos da sociedade.",
            "A simpatia do monarca pelas teorias ateias que rejeitavam qualquer influência da fé cristã na corte.",
            "A decisão governamental de trabalhar apenas durante o dia e suspender as reuniões estatais à noite.",
            "A doação de terras férteis no Oriente Médio para cavaleiros franceses que participassem de cruzadas.",
            "A submissão do governante francês às leis astronômicas descobertas por navegadores da América."
        ],
        "A",
        "A metáfora heliocêntrica projetava o rei como astro supremo ordenador de quem dependiam a vida, a justiça e as mercês do reino."
    ),
    # q20 - Gab B
    (
        "EM13CHS603",
        "O que significava a venalidade dos cargos no contexto da administração pública do absolutismo francês?",
        [
            "A escolha de juízes e intendentes exclusivamente por sorteio realizado nos templos católicos da capital.",
            "A venda formal de postos administrativos e jurídicos pela Coroa para arrecadar recursos para o tesouro.",
            "A obrigação de que funcionários públicos prestassem juramento de pobreza e vivessem em mosteiros.",
            "A distribuição gratuita de cargos estatais a camponeses que alfabetizassem seus filhos nas aldeias.",
            "A proibição de que cidadãos enriquecidos comprassem títulos de nobreza ou casas senhoriais de campo."
        ],
        "B",
        "A venalidade permitia ao rei obter receitas imediatas vendendo postos judiciais e fiscais a burgueses ávidos por enobrecimento."
    )
]

# 20 Intermediárias (q21-q40)
# Gabaritos: D, E, A, B, C, D, E, A, B, C, D, E, A, B, C, D, E, A, B, C
intermediarias = [
    # q21 - Gab D
    (
        "EM13CHS101",
        "Ao comparar o feudalismo com o absolutismo, de que maneira a extração do excedente camponês foi reconfigurada?",
        [
            "No absolutismo os camponeses passaram a receber salários industriais pagos em cédulas de papel-moeda.",
            "No feudalismo o excedente era pago em ouro aos banqueiros, enquanto no absolutismo não havia cobrança fiscal.",
            "Em ambos os períodos os senhores rurais eram impedidos de cobrar taxas sobre o cultivo da uva e do trigo.",
            "No feudalismo a coerção era local e dispersa; no absolutismo, a Coroa centralizou a tributação militar nacional.",
            "No absolutismo os nobres perderam todas as terras rurais, que foram entregues em cooperativas a artesãos."
        ],
        "D",
        "A coerção armada deslocou-se do castelo senhorial isolado para o aparelho tributário e militar centralizado da monarquia."
    ),
    # q22 - Gab E
    (
        "EM13CHS603",
        "Qual distinção essencial separa a justificativa absolutista de Thomas Hobbes da fundamentação de Jacques Bossuet?",
        [
            "Hobbes fundamentava o poder em milagres oraculares, enquanto Bossuet rejeitava qualquer vínculo com a religião.",
            "Bossuet afirmava que o poder vinha do parlamento representativo, ao passo que Hobbes defendia o papado romano.",
            "Ambos acreditavam que o rei devia submeter suas leis à aprovação das corporações de padeiros parisienses.",
            "Hobbes considerava a tirania uma heresia punível com excomunhão, enquanto Bossuet apoiava revoltas armadas.",
            "Hobbes formulou uma justificativa laica e contratualista, enquanto Bossuet baseou-se na teologia do Direito Divino."
        ],
        "E",
        "Hobbes partiu do contrato social laico motivado pela segurança; Bossuet derivou a autoridade da unção e vontade direta de Deus."
    ),
    # q23 - Gab A
    (
        "EM13CHS605",
        "Por qual razão Maquiavel advertia em O Príncipe que é melhor para o governante ser temido do que amado?",
        [
            "Porque o amor depende da vontade instável dos homens, enquanto o temor é mantido pelo medo da punição estatal.",
            "Porque os governantes amados são forçados a doar seus castelos particulares para as famílias camponesas.",
            "Porque o medo impede que os cidadãos comprem mercadorias vendidas por navegadores de cidades concorrentes.",
            "Porque a tradição militar de Roma exigia que todos os príncipes fossem generais impiedosos e assassinos.",
            "Porque os sacerdotes católicos só concediam bênçãos litúrgicas a soberanos que executassem prisioneiros de guerra."
        ],
        "A",
        "Os homens rompem os laços de gratidão quando lhes convém, mas o medo do castigo permanece como freio constante."
    ),
    # q24 - Gab B
    (
        "EM13CHS101",
        "Como a etiqueta de Versalhes funcionava como instrumento de contenção da nobreza rebelde segundo Norbert Elias?",
        [
            "Obrigava os duques a passarem o dia nas bibliotecas públicas traduzindo textos do grego antigo para o francês.",
            "Transformava disputas militares perigosas em competições simbólicas de prestígio e proximidade com o rei.",
            "Proibia o uso de carruagens e exigia que todos os cortesãos caminhassem descalços pelas ruas de Paris.",
            "Forçava os nobres a trabalharem como operários nas fábricas reais de espelhos e tapetes da Coroa.",
            "Subordinava os aristocratas às decisões de um júri popular composto exclusivamente por servos rurais."
        ],
        "B",
        "A etiqueta canalizou rivalidades para a disputa de favores cerimoniais, neutralizando rebeliões armadas contra o monarca."
    ),
    # q25 - Gab C
    (
        "EM13CHS603",
        "Qual papel a teoria da soberania de Jean Bodin desempenhou no contexto das Guerras de Religião na França?",
        [
            "Estimulou a criação de milícias armadas independentes tanto para católicos quanto para calvinistas huguenotes.",
            "Propôs a dissolução imediata do Estado francês e sua incorporação ao território do Sacro Império Germânico.",
            "Defendeu uma autoridade régia unificada acima das facções religiosas como única saída contra o caos civil.",
            "Determinou que o parlamento de Paris passaria a eleger o rei a cada quatro anos por sufrágio universal.",
            "Proibiu os monarcas de exercerem o comando dos exércitos em batalhas contra potências estrangeiras."
        ],
        "C",
        "Bodin formulou a soberania absoluta para colocar o monarca acima dos fanatismos confessionais e garantir a paz interna."
    ),
    # q26 - Gab D
    (
        "EM13CHS605",
        "No modelo de Thomas Hobbes, por qual motivo o poder transferido ao soberano precisa ser indivisível e irrevogável?",
        [
            "Porque os generais do exército poderiam confiscar as propriedades de mercadores estrangeiros no porto.",
            "Porque a divisão de poderes incentivava os cidadãos a abandonarem os estudos de ciências exatas nas academias.",
            "Porque os juízes de tribunais populares tinham o poder sagrado de anular decisões do rei no Fórum.",
            "Porque a divisão da autoridade reabriria disputas internas armadas, reconduzindo a sociedade à guerra civil.",
            "Porque os tratados internacionais exigiam que a Inglaterra mantivesse o mesmo modelo de governo da Espanha."
        ],
        "D",
        "Para Hobbes, dividir o poder soberano (por exemplo, entre rei e parlamento) produz conflito de jurisdição e instabilidade mortal."
    ),
    # q27 - Gab E
    (
        "EM13CHS101",
        "Ao analisar a obra A Fabricação do Rei, o historiador Peter Burke conclui que as academias reais criadas por Luís XIV serviam para:",
        [
            "Organizar greves de pintores e escultores que exigiam melhores salários das corporações artesanais.",
            "Permitir que filósofos iluministas debatessem livremente a abolição da monarquia e o fim dos impostos.",
            "Ensinar táticas de combate naval para camponeses recrutados à força nas aldeias do litoral normando.",
            "Substituir todos os livros didáticos franceses por manuscritos em latim aprovados pelo Vaticano.",
            "Construir sistematicamente a imagem pública do monarca como líder virtuoso, invencível e sagrado.",
            "Vender quadros e esculturas para monarcas estrangeiros a fim de financiar a compra de caravelas inglesas."
        ][:5],
        "E",
        "As academias monopolizavam a produção cultural e visual, projetando a propaganda da grandeza triunfal do Rei-Sol."
    ),
    # q28 - Gab A
    (
        "EM13CHS603",
        "Qual era a principal tensão social vivenciada pela burguesia enriquecida no interior do Antigo Regime francês?",
        [
            "Detinha riqueza econômica e cargos burocráticos, mas permanecia subordinada aos privilégios de sangue da nobreza.",
            "Era obrigada a prestar trabalho forçado de corveia nas estradas ao lado dos camponeses mais pobres.",
            "Não podia adquirir propriedades rurais nem celebrar casamentos formais com bênção da Igreja Católica.",
            "Sofria perseguição judicial por parte dos intendentes reais em razão de não falar a língua francesa oficial.",
            "Tinha seus bens confiscados a cada sucessão dinástica para pagar dívidas pessoais dos soberanos ingleses."
        ],
        "A",
        "A burguesia financiava o reino e comprava títulos (nobreza de toga), mas continuava inferiorizada perante a aristocracia tradicional."
    ),
    # q29 - Gab B
    (
        "EM13CHS101",
        "Como a Guerra dos Cem Anos (1337-1453) contribuiu historicamente para a centralização monárquica na França?",
        [
            "Provocou a falência dos estaleiros de Rouen e a perda definitiva de todas as províncias agrícolas do sul.",
            "Estimulou o sentimento de identidade nacional e exigiu a criação de impostos regulares e exército permanente.",
            "Fortaleceu a autonomia armada dos barões feudais, que passaram a governar seus castelos sem prestar contas ao rei.",
            "Subordinou a dinastia Valois ao controle parlamentar exercido pelos mercadores da cidade de Londres.",
            "Eliminou a necessidade de burocracia letrada ao transformar todos os nobres em juízes itinerantes do reino."
        ],
        "B",
        "A longa guerra exigiu organização tributária contínua e forças armadas profissionais, superando o antigo modelo feudal."
    ),
    # q30 - Gab C
    (
        "EM13CHS605",
        "O que significava o conceito maquiaveliano de 'verdade efetiva das coisas' exposto no Capítulo XV de O Príncipe?",
        [
            "A submissão de todas as leis civis às revelações sobrenaturais transmitidas pelos profetas bíblicos.",
            "A busca de um modelo utópico perfeito de sociedade onde a violência estatal fosse totalmente banida.",
            "O estudo da política a partir de como os homens realmente agem na prática, e não de como deveriam agir idealmente.",
            "A certeza matemática de que todo governante cristão será recompensado com a vitória militar em combate.",
            "A obrigação de que os diplomatas registrassem em atas públicas todas as conversas mantidas com reis vizinhos."
        ],
        "C",
        "Maquiavel recusa idealismos moralistas medievais: o príncipe precisa compreender as paixões e interesses reais para manter o poder."
    ),
    # q31 - Gab D
    (
        "EM13CHS603",
        "Por que o absolutismo espanhol sob os Habsburgos não conseguiu transformar o ouro americano em desenvolvimento manufatureiro?",
        [
            "Porque os reis espanhóis doaram todas as reservas metálicas para cooperativas de pescadores da Galícia.",
            "Porque o império babilônico reconquistou as rotas mercantis e bloqueou a navegação no oceano Atlântico.",
            "Porque as minas do Peru e do México foram fechadas por determinação dos bispos católicos de Sevilha.",
            "Porque a nobreza esbanjou as riquezas em guerras religiosas e importações, enfraquecendo a burguesia interna.",
            "Porque a população da Espanha recusou-se a utilizar moedas cunhadas com ouro trazido das colônias."
        ],
        "D",
        "A mentalidade aristocrática parasitária e o endividamento crônico da Coroa enriqueceram banqueiros estrangeiros em vez da produção interna."
    ),
    # q32 - Gab E
    (
        "EM13CHS101",
        "No debate sobre o absolutismo, o que o historiador Quentin Skinner destaca a respeito da emergência do conceito moderno de Estado?",
        [
            "A restauração da autoridade dos imperadores persas sobre as repúblicas mercantis do norte da Itália.",
            "A perda total de autoridade dos governantes diante da proliferação de milícias sindicais urbanas armadas.",
            "A proibição do uso da língua latina em tratados jurídicos internacionais assinados por diplomatas.",
            "A entrega da soberania nacional aos conselhos monásticos que cuidavam de hospitais para peregrinos.",
            "A distinção entre a pessoa física temporária do rei e a instituição impessoal e permanente do Estado soberano."
        ],
        "E",
        "O pensamento moderno separou o monarca particular da ordem estatal autônoma, conferindo estabilidade jurídica ao poder público."
    ),
    # q33 - Gab A
    (
        "EM13CHS605",
        "Em Leviatã, qual direito inalienável o indivíduo preserva mesmo após transferir seu poder ao soberano absoluto?",
        [
            "O direito de autodefesa da própria vida quando esta for diretamente ameaçada de morte pela força estatal.",
            "O direito de imprimir moedas privadas para comprar títulos de barão em principados germânicos vizinhos.",
            "A autorização legal para recusar o pagamento de tributos aprovados pelo conselho de intendentes fiscais.",
            "A permissão de fundar religiões secretas que preguem a desobediência civil e a queima de arquivos.",
            "A liberdade de organizar assembleias armadas na praça para destituir o parlamento sem julgamento prévio."
        ],
        "A",
        "Como o pacto foi firmado para autopreservação, nenhum indivíduo pode ser obrigado a tirar a própria vida ou deixar de resistir à morte."
    ),
    # q34 - Gab B
    (
        "EM13CHS603",
        "Como a Fronda (1648-1653) influenciou a estratégia política adotada pelo jovem Luís XIV ao assumir o trono francês?",
        [
            "Levou o rei a nomear generais parlamentares rebeldes para os cargos mais importantes do Ministério da Guerra.",
            "Ensinou a ele a necessidade de afastar a nobreza armada do poder efetivo e concentrar o governo em suas mãos.",
            "Fez com que a monarquia francesa abandonasse os palácios urbanos e passasse a governar a bordo de galés navais.",
            "Convenceu o soberano a renunciar à política mercantilista e liberar o comércio de armas para todos os camponeses.",
            "Obrigou a dinastia Bourbon a dividir o trono com os descendentes dos reis normandos da Inglaterra."
        ],
        "B",
        "O trauma da rebelião da nobreza na Fronda determinou a vigilância estrita de Luís XIV sobre a aristocracia e sua fixação em Versalhes."
    ),
    # q35 - Gab C
    (
        "EM13CHS101",
        "Qual papel os intendentes reais exerciam nas províncias da França durante o apogeu do absolutismo?",
        [
            "Lideravam batalhões de infantaria mercenária em expedições de pirataria no mar do Caribe.",
            "Copiavam manuscritos bíblicos para serem distribuídos gratuitamente a lavradores protestantes.",
            "Fiscalizavam a justiça, recolhiam impostos e faziam cumprir as ordens do rei contra os senhores locais.",
            "Organizavam competições esportivas entre nobres provinciais para arrecadar moedas de ouro para a corte.",
            "Presidiam os cultos religiosos dominicais nas catedrais em substituição aos párocos do clero secular."
        ],
        "C",
        "Os intendentes representavam o braço burocrático direto do rei nas províncias, quebrando a autonomia tradicional dos governadores feudais."
    ),
    # q36 - Gab D
    (
        "EM13CHS605",
        "Como a imagem do frontispício do Leviatã ilustra a relação entre povo e governante na teoria contratualista?",
        [
            "O soberano aparece acorrentado por camponeses armados de foices que exigem a partilha de terras.",
            "A população é representada por animais ferozes que tentam destruir as muralhas de um castelo imperial.",
            "O gigante coroado é atacado por sacerdotes que exigem a entrega imediata das espadas militares à Igreja.",
            "O corpo do governante é composto pelos próprios cidadãos que lhe conferiram autoridade para representá-los.",
            "O monarca distribui moedas de prata para mercadores que juram fidelidade aos preceitos da moral cristã."
        ],
        "D",
        "Os corpos dos cidadãos formam o próprio corpo do Leviatã, simbolizando a união de vontades individuais na soberania do Estado."
    ),
    # q37 - Gab E
    (
        "EM13CHS603",
        "Por qual razão a política mercantilista do Estado Absolutista dependia da manutenção de um exército e de uma marinha fortes?",
        [
            "Para impedir que os artesãos das cidades comprassem tecidos de algodão produzidos na Índia e na China.",
            "Para obrigar os jovens nobres a trabalharem como remadores em barcos comerciais que transportavam vinho.",
            "Para queimar as plantações de cana-de-açúcar coloniais que concorressem com os produtores do continente.",
            "Para financiar viagens de missionários franciscanos dedicados à pregação pacífica entre tribos nômades.",
            "Para proteger rotas de comércio, garantir monopólios coloniais e disputar mercados armados contra nações rivais."
        ],
        "E",
        "O comércio internacional na era moderna era uma continuação da guerra: assegurar colônias e rotas exigia coerção militar permanente."
    ),
    # q38 - Gab A
    (
        "EM13CHS101",
        "No plano fiscal, qual privilégio da nobreza e do clero representou uma contradição estrutural do absolutismo francês?",
        [
            "A isenção do pagamento de impostos diretos como a taille, sobrecarregando camponeses e burgueses.",
            "A obrigação de que duques e bispos pagassem o dobro de tributos sobre suas propriedades rurais de olival.",
            "A proibição legal de que famílias nobres residissem em palácios que tivessem mais de dez cômodos na capital.",
            "O confisco automático de cinquenta por cento das heranças aristocráticas para sustentar escolas públicas.",
            "A exigência de que os sacerdotes entregassem todos os dízimos da colheita para marinheiros da frota naval."
        ],
        "A",
        "A imunidade fiscal das ordens privilegiadas estrangulou as finanças da Coroa e revoltou o Terceiro Estado, gerando a crise de 1789."
    ),
    # q39 - Gab B
    (
        "EM13CHS605",
        "Ao defender a separação entre política e religião, Maquiavel afirmava que o governante deve saber usar a astúcia da raposa e a força do leão porque:",
        [
            "Os generais do exército são animais selvagens que recusam qualquer tipo de disciplina em campanhas.",
            "A força do leão assusta os lobos e a astúcia da raposa reconhece armadilhas de inimigos inescrupulosos.",
            "A caça a animais nos bosques reais constituía a única atividade cívica permitida aos nobres da corte.",
            "As leis da física clássica provavam que os predadores carnívoros eram mais sábios do que os filósofos.",
            "A população humilde só obedece a ordens emitidas por comandantes que usem máscaras de animais dourados."
        ],
        "B",
        "A célebre metáfora maquiaveliana ensina que o líder não pode agir apenas pela força bruta nem apenas pela diplomacia astuta, mas mesclar ambas."
    ),
    # q40 - Gab C
    (
        "EM13CHS603",
        "Como a centralização monárquica modificou a relação entre o rei e as assembleias estamentais (como os Estados Gerais na França)?",
        [
            "O monarca passou a convocar as assembleias semanalmente para votar todas as despesas da corte e do exército.",
            "As assembleias ganharam poder para destituir o rei caso os preços dos cereais subissem acima da média anual.",
            "Os reis absolutistas esvaziaram essas assembleias, governando sem convocá-las durante décadas ou séculos.",
            "Os deputados camponeses assumiram o comando supremo dos tribunais cíveis em todas as capitais de província.",
            "A Coroa aboliu os títulos nobres e substituiu os conselheiros por membros eleitos pelo voto universal secreto."
        ],
        "C",
        "Com a autonomia fiscal e exércitos próprios, os reis absolutistas dispensaram o consentimento estamental (Estados Gerais de 1614 a 1789)."
    )
]

# 20 Difíceis (q41-q60)
# Gabaritos: E, C, B, D, A, E, C, B, D, A, E, C, B, D, A, E, C, B, D, A
dificeis = [
    # q41 - Gab E
    (
        "EM13CHS101",
        "Ao analisar a tese de Perry Anderson em Linhagens do Estado Absolutista, conclui-se que a monarquia absoluta na Europa Ocidental não representou a vitória direta da burguesia sobre a nobreza, mas sim:",
        [
            "A restauração pacífica das assembleias camponesas primitivas descritas pelos filósofos gregos arcaicos.",
            "A criação de um regime comunista onde a propriedade privada fundiária foi extinta em benefício de pescadores.",
            "A entrega voluntária de todos os postos de comando militar da Coroa a capitães da marinha mercantil holandesa.",
            "O desarmamento geral das tropas da infantaria para transferir o orçamento estatal a ordens hospitalares religiosas.",
            "A reorganização política da dominação senhorial sob uma estrutura centralizada diante do fim da servidão pessoal."
        ],
        "E",
        "- **Etapa 1:** Compreender a tese historiográfica marxista de Perry Anderson sobre o Estado Absolutista.\n- **Etapa 2:** Analisar a transição da renda feudal da forma servil tradicional para a forma monetária e tributária centralizada.\n- **Etapa 3:** Identificar que a nobreza manteve a hegemonia de classe, agora protegida pela carapaça militar e fiscal da monarquia centralizada."
    ),
    # q42 - Gab C
    (
        "EM13CHS605",
        "Considere a afirmação de Thomas Hobbes em Leviatã: 'Não é a sabedoria, mas a autoridade que faz a lei'. Do ponto de vista da teoria política e jurídica moderna, esse postulado estabelece que:",
        [
            "Qualquer cidadão comum pode desobedecer a leis que considere moralmente injustas segundo sua crença religiosa pessoal.",
            "As normas jurídicas dependem de milagres oraculares comprovados por cientistas das universidades laicas da capital.",
            "A legitimidade da ordem legal reside na força e soberania do poder constituído, rompendo com o direito natural medieval.",
            "Os generais estrangeiros contratados pela Coroa têm o poder de anular sentenças civis lavradas por juízes de toga.",
            "A legislação do Estado deve ser alterada a cada mudança nas condições climáticas das estações agrícolas do ano."
        ],
        "C",
        "- **Etapa 1:** Analisar a máxima positivista e absolutista hobbesiana ('auctoritas, non veritas, facit legem').\n- **Etapa 2:** Perceber a ruptura com o jusnaturalismo medieval clássico que subordinava a lei dos homens à verdade teológica escolástica.\n- **Etapa 3:** Concluir que a soberania política monopoliza a decisão jurídica coercitiva para garantir a ordem civil."
    ),
    # q43 - Gab B
    (
        "EM13CHS603",
        "No Capítulo VIII de O Príncipe, Maquiavel analisa o uso da violência pelo governante, distinguindo crueldades 'bem usadas' de 'mal usadas'. A lógica interna dessa reflexão demonstra que o autor:",
        [
            "Glorificava o assassinato arbitrário e sádico como fim em si mesmo para satisfazer caprichos de governantes imaturos.",
            "Subordinava o uso excepcional da força à necessidade rápida de estabilizar a ordem pública e proteger a coletividade.",
            "Defendia que o príncipe devia pedir autorização ao Papa antes de punir conspiradores rebeldes no interior do reino.",
            "Proibia o emprego de tropas militares para combater invasões armadas organizadas por príncipes estrangeiros.",
            "Recomendava que a violência contra cidadãos fosse praticada de forma contínua e prolongada ao longo de décadas."
        ],
        "B",
        "- **Etapa 1:** Analisar o fragmento textual de Maquiavel sobre a crueldade aplicada de uma só vez por necessidade extrema.\n- **Etapa 2:** Notar a finalidade política: evitar a escalada de vinganças contínuas e restabelecer a segurança coletiva duradoura.\n- **Etapa 3:** Reconhecer a Razão de Estado que pauta a decisão política pela responsabilidade das consequências práticas."
    ),
    # q44 - Gab D
    (
        "EM13CHS101",
        "A construção do complexo palaciano de Versalhes por Luís XIV expressou uma revolução nas tecnologias de controle social. Segundo Norbert Elias em A Sociedade de Corte, a eficácia desse dispositivo derivava de:",
        [
            "Substituir todos os servidores domésticos da corte por guardas mercenários suíços armados de mosquetes.",
            "Extinguir a cobrança da taille e financiar os custos do palácio com doações anuais feitas por príncipes alemães.",
            "Obrigar os nobres a cultivarem suas próprias hortas nos fundos dos jardins para aprenderem a rotina dos servos.",
            "Enredar a aristocracia em um labirinto de gastos suntuosos e disputas de etiqueta que a tornavam dependente da Coroa.",
            "Transferir a administração de todos os tribunais provinciais para estudantes matriculados nos liceus da capital."
        ],
        "D",
        "- **Etapa 1:** Investigar a sociologia histórica de Norbert Elias aplicada à nobreza cortesã do século XVII.\n- **Etapa 2:** Compreender a armadilha do prestígio social: gastar fortunas para manter status simbólico em Versalhes gerava endividamento aristocrático.\n- **Etapa 3:** Concluir que a dependência de mercês e pensões reais desarmou politicamente a nobreza rebelde da Fronda."
    ),
    # q45 - Gab A
    (
        "EM13CHS605",
        "Ao examinar a teoria do Direito Divino dos Reis formulada por Jacques Bossuet, a historiografia destaca que sua função geopolítica no século XVII visava principalmente:",
        [
            "Imunizar a monarquia francesa contra as pretensões de tutela do papado romano e contra o controle de assembleias estamentais.",
            "Proclamar a conversão da corte de Versalhes ao islamismo para facilitar tratados mercantis com o Império Otomano.",
            "Permitir que os camponeses elegessem bispos locais sem necessidade de aprovação dos intendentes da Coroa.",
            "Subordinar o comércio marítimo da França aos interesses coloniais defendidos pela Companhia Holandesa das Índias.",
            "Revogar a sucessão dinástica hereditária em favor da escolha de novos reis por concurso público de oratória."
        ],
        "A",
        "- **Etapa 1:** Situar a obra de Bossuet no contexto do galicanismo e da centralização do absolutismo bourbônico.\n- **Etapa 2:** Notar a dupla frente de batalha ideológica: contra o Papa (que se pretendia superior aos reis) e contra os Estados Gerais.\n- **Etapa 3:** Concluir que a linhagem direta rei-Deus blindou a Coroa contra qualquer julgamento ou ingerência externa."
    ),
    # q46 - Gab E
    (
        "EM13CHS101",
        "A política mercantilista imposta por Jean-Baptiste Colbert na França evidenciou a relação umbilical entre absolutismo e economia. Do ponto de vista estrutural, o colbertismo caracterizou-se por:",
        [
            "Defender o livre-comércio irrestrito e a abolição imediata de todas as alfândegas portuárias da Europa.",
            "Incentivar a importação maciça de tecidos e produtos de ferro fabricados nas manufaturas inglesas concorrentes.",
            "Doar as colônias francesas do Canadá e das Antilhas para companhias de navegação pertencentes à Espanha.",
            "Proibir o trabalho artesanal assalariado para obrigar toda a população urbana a cultivar trigo nas aldeias.",
            "Mobilizar o poder estatal para proteger a indústria interna, acumular metais preciosos e garantir balança favorável."
        ],
        "E",
        "- **Etapa 1:** Analisar os pilares do mercantilismo clássico francês liderado por Colbert sob Luís XIV.\n- **Etapa 2:** Identificar a criação de manufaturas reais de artigos de luxo e protecionismo tarifário rigoroso.\n- **Etapa 3:** Reconhecer a subordinação do comércio à busca da força financeira e militar do Estado Absolutista."
    ),
    # q47 - Gab C
    (
        "EM13CHS603",
        "A comparação entre o modelo político inglês da dinastia Stuart e o modelo francês de Luís XIV permite concluir que a tentativa dos Stuart de governar sem o Parlamento falhou porque:",
        [
            "A marinha francesa invadiu as cidades litorâneas inglesas e forçou o rei Carlos I a abdicar de seu trono em praça pública.",
            "Os artesãos londrinos haviam adotado o sistema feudal germânico e se recusavam a pagar salários a soldados de infantaria.",
            "Na Inglaterra havia uma sólida tradição parlamentar apoiada pela gentry rural e burguesia mercantil com poder de veto tributário.",
            "Os bispos anglicanos declararam que o papa de Roma deveria ser coroado rei perpétuo de toda a Grã-Bretanha e Irlanda.",
            "A população escocesa exigiu a abolição de todas as leis escritas e o retorno ao julgamento oral por conselhos de anciãos."
        ],
        "C",
        "- **Etapa 1:** Contrastar as trajetórias políticas da França (monarquia centralizada sem convocação dos Estados Gerais) e da Inglaterra.\n- **Etapa 2:** Lembrar a força do Parlamento inglês (Câmara dos Comuns e Lordes) consolidada desde a Magna Carta de 1215.\n- **Etapa 3:** Concluir que a tentativa autoritária dos Stuart colidiu com a resistência armada da burguesia e proprietários da gentry."
    ),
    # q48 - Gab B
    (
        "EM13CHS605",
        "A leitura do frontispício de Leviatã, gravado por Abraham Bosse em 1651, revela que a espada na mão direita e o báculo pastoral na mão esquerda do Soberano representam:",
        [
            "A divisão irrevogável do poder entre os generais do exército de terra e os marinheiros que combatiam nos mares.",
            "A concentração inédita do poder temporal secular e do poder espiritual religioso nas mãos do governante civil.",
            "A submissão do Estado moderno aos decretos dogmáticos lavrados pelos monges franciscanos nas abadias italianas.",
            "A obrigação de que todos os cidadãos ingleses trabalhassem metade do ano na agricultura e metade nos mosteiros.",
            "A renúncia do governante ao uso da força armada em favor de sermões pacíficos pronunciados aos domingos."
        ],
        "B",
        "- **Etapa 1:** Analisar a iconografia política do frontispício hobbesiano encomendado por Thomas Hobbes.\n- **Etapa 2:** Observar os atributos nas mãos do monarca gigante: espada (coerção civil e militar) e báculo (autoridade eclesiástica).\n- **Etapa 3:** Identificar a tese radical de que a paz requer o controle estatal sobre o culto e a teologia pública para evitar guerras civis."
    ),
    # q49 - Gab D
    (
        "EM13CHS101",
        "Ao examinar a venalidade dos cargos e a criação da nobreza de toga na França moderna, a historiografia demonstra que essa prática:",
        [
            "Causou a falência imediata da monarquia por ter distribuído terras rurais gratuitas a marinheiros analfabetos.",
            "Eliminou todas as hierarquias estamentais ao permitir que servos da gleba fossem nomeados generais de cavalaria.",
            "Provocou o fechamento das universidades parisienses que ensinavam Direito Romano e Filosofia Escolástica.",
            "Gerou receitas fiscais para a Coroa e cooptou a alta burguesia letrada, mantendo o rei como árbitro do sistema.",
            "Obrigou os nobres tradicionais de espada a abandonarem o serviço militar para trabalharem no comércio portuário."
        ],
        "D",
        "- **Etapa 1:** Compreender a mecânica institucional da venalidade dos ofícios (venda de cargos públicos da magistratura e finanças).\n- **Etapa 2:** Notar a estratégia monárquica: arrecadar recursos monetários contínuos sem depender da aprovação de novos impostos gerais.\n- **Etapa 3:** Concluir que o rei equilibrava politicamente a nobreza de espada tradicional e a nova nobreza de toga burguesa."
    ),
    # q50 - Gab A
    (
        "EM13CHS603",
        "O pensador florentino Nicolau Maquiavel rejeitou a tradição dos 'espelhos de príncipes' da Idade Média. Essa ruptura manifestou-se na recusa em conceber a virtude política como:",
        [
            "A submissão piedosa do governante aos preceitos da bondade cristã em um mundo marcado por interesses conflitantes.",
            "A capacidade estratégica de articular alianças pragmáticas com reis de outros países para preservar o território.",
            "O cultivo da coragem armada e da sabedoria tática para manter a estabilidade das instituições republicanas.",
            "O estudo da história antiga de Roma e das guerras do Peloponeso para evitar erros cometidos por generais do passado.",
            "A prudência orçamentária na arrecadação de impostos sobre produtos comercializados nas feiras portuárias."
        ],
        "A",
        "- **Etapa 1:** Comparar os manuais medievais de governantes (que exigiam piedade, brandura e submissão aos mandamentos morais) com Maquiavel.\n- **Etapa 2:** Analisar a constatação realista de Maquiavel: quem quer ser bom o tempo todo acaba derrotado por homens que não são bons.\n- **Etapa 3:** Identificar que a Virtù maquiaveliana é eficácia e inteligência de combate, e não santidade cristã."
    ),
    # q51 - Gab E
    (
        "EM13CHS605",
        "Na formulação da soberania por Jean Bodin, o princípio de que o soberano não pode ser subordinado às leis civis decorre do fato de que:",
        [
            "O governante era considerado uma divindade pagã viva e imortal nos mesmos moldes do faraó do Antigo Egito.",
            "As assembleias de camponeses haviam votado a extinção definitiva dos códigos penais em todo o território da França.",
            "Os tratados de paz com a Inglaterra proibiam a existência de juízes profissionais nas cidades do interior do país.",
            "A população francesa não dominava a leitura de leis escritas e preferia obedecer a ordens orais de chefes locais.",
            "O próprio soberano é a fonte criadora da lei positiva, sendo contraditório subordinar o criador à sua própria criatura.",
            "O pontífice de Roma exercia o poder de veto automático sobre qualquer decisão judicial lavrada por intendentes."
        ][:5],
        "E",
        "- **Etapa 1:** Analisar a definição jurídica de soberania em Bodin (*summa in cives ac subditos legibusque soluta potestas*).\n- **Etapa 2:** Compreender a lógica formal: aquele que tem o poder de fazer e revogar leis não pode estar atado por elas no exercício de seu ofício soberano.\n- **Etapa 3:** Concluir que a soberania é absoluta perante as leis civis, embora Bodin reconheça limites nas leis divinas e fundamentais do reino."
    ),
    # q52 - Gab C
    (
        "EM13CHS101",
        "A historiografia de Norbert Elias aponta que o 'processo civilizador' na Europa Moderna esteve indissociavelmente vinculado ao absolutismo porque:",
        [
            "A Coroa aboliu o ensino do latim e proibiu que cidadãos frequentassem espetáculos de teatro e apresentações de ópera.",
            "Os senhores feudais continuaram exercendo a vingança armada privada sem qualquer interferência de tribunais régios.",
            "O monopólio estatal da violência e do fisco forçou as elites a conterem impulsos agressivos e adotarem o autocontrole.",
            "A Peste Negra extinguiu a totalidade das cidades do litoral, restando apenas aldeias agrícolas isoladas nas montanhas.",
            "Os camponeses passaram a comandar os julgamentos sumários de nobres que desrespeitassem os regulamentos da colheita."
        ],
        "C",
        "- **Etapa 1:** Conectar as teses de Norbert Elias em *O Processo Civilizador* com a formação do Estado Absolutista.\n- **Etapa 2:** Constatar que, desprovida de armas para duelos e guerras privadas, a aristocracia precisou refinar suas condutas corporais e discursivas.\n- **Etapa 3:** Reconhecer que a pacificação interna sob a autoridade real moldou padrões de contenção emocional e civilidade cortesã."
    ),
    # q53 - Gab B
    (
        "EM13CHS603",
        "Ao examinar as finanças do absolutismo, percebe-se que as guerras contínuas travadas pelas monarquias europeias provocaram uma crise crônica decorrente de:",
        [
            "Despesas excessivas na construção de hospitais gratuitos para o tratamento exclusivo de camponeses pobres.",
            "Custos astronômicos com exércitos permanentes e armas de fogo que superavam a capacidade tributária de sociedades agrárias.",
            "Doações obrigatórias de lingotes de ouro para mosteiros beneditinos instalados fora das fronteiras do reino.",
            "Proibição do comércio colonial com as Américas por determinação de tribunais constitucionais eleitos na capital.",
            "Queda acentuada na produção agrícola em virtude da conversão de todos os campos de trigo em parques de diversão."
        ],
        "B",
        "- **Etapa 1:** Analisar a base fiscal das monarquias da Era Moderna (manutenção de tropas regulares, artilharia, navios de guerra).\n- **Etapa 2:** Perceber o fosso entre gastos bélicos monumentais e uma arrecadação agrária engessada pela isenção da nobreza e clero.\n- **Etapa 3:** Identificar o endividamento crônico que levou monarquias como a francesa à crise revolucionária no século XVIII."
    ),
    # q54 - Gab D
    (
        "EM13CHS605",
        "No contratualismo de Thomas Hobbes, o homem não é naturalmente um 'animal político' (como afirmava Aristóteles). Para Hobbes, a sociedade civil é:",
        [
            "Uma manifestação espontânea da amizade e da fraternidade inata que une todas as famílias de lavradores.",
            "Um castigo imposto pelos anjos celestiais aos povos que não praticam sacrifícios nos templos da montanha.",
            "Uma ilusão linguística inventada por mercadores italianos para enganar navegadores da rota do mar Báltico.",
            "Uma construção artificial criada pelo pacto dos homens para conter as paixões destrutivas de sua natureza egoísta.",
            "Um organismo biológico perfeito que não necessita de tribunais judiciais nem de regimentos de polícia armada."
        ],
        "D",
        "- **Etapa 1:** Contrastar a antropologia política aristotélica (homem como zoon politikon natural) com a hobbesiana.\n- **Etapa 2:** Verificar a premissa de Hobbes: o homem em estado de natureza é movido por apetites individuais, desconfiança e competição.\n- **Etapa 3:** Concluir que a sociedade civil e o Estado são artifícios mecânicos erguidos pelo contrato para evitar a destruição mútua."
    ),
    # q55 - Gab A
    (
        "EM13CHS101",
        "A diplomacia moderna e as embaixadas permanentes surgiram no período do absolutismo europeu. Esse surgimento atendeu à necessidade de:",
        [
            "Garantir a espionagem mútua, negociar equilíbrios territoriais dinásticos e evitar guerras desnecessárias entre potências rivais.",
            "Converter todos os diplomatas estrangeiros ao catolicismo romano sob pena de expulsão imediata dos portos.",
            "Subordinar as coroas absolutistas a um parlamento internacional sediado na cidade de Genebra na Suíça.",
            "Organizar festas campestres nas florestas para comemorar os nascimentos dos herdeiros reais de dinastias aliadas.",
            "Substituir os comandantes do exército por oradores letrados formados exclusivamente em teologia mística."
        ],
        "A",
        "- **Etapa 1:** Analisar os instrumentos estatais modernos identificados por Perry Anderson (exército, fisco, burocracia, diplomacia).\n- **Etapa 2:** Notar a dinâmica do sistema de Estados europeu: soberanias em competição exigiam vigilância diplomática contínua.\n- **Etapa 3:** Reconhecer na diplomacia permanente uma ferramenta crucial para a manutenção do equilíbrio de poder entre dinastias rivais."
    ),
    # q56 - Gab E
    (
        "EM13CHS603",
        "A comparação entre a centralização monárquica em Portugal (século XIV) e na Espanha (século XV) revela que em ambos os países o pioneirismo estatal vinculou-se à:",
        [
            "Adoção precoce do socialismo utópico nas comunidades rurais produtoras de azeite e cereais do interior.",
            "Destruição de todas as frotas de navegação oceânica para evitar o contato cultural com civilizações pagãs.",
            "Submissão voluntária dos reis católicos aos imperadores germânicos do Sacro Império Romano.",
            "Proibição do uso de armas de ferro pelas tropas reais para preservar as reservas minerais das montanhas.",
            "Guerra de Reconquista contra os mouros, que unificou forças militares e fortaleceu a liderança da Coroa."
        ],
        "E",
        "- **Etapa 1:** Investigar a formação dos Estados Nacionais na Península Ibérica.\n- **Etapa 2:** Identificar o papel aglutinador das campanhas bélicas da Reconquista contra os reinos muçulmanos.\n- **Etapa 3:** Concluir que a militarização da Reconquista acelerou a unificação territorial e a autoridade da Coroa sob apoio mercantil."
    ),
    # q57 - Gab C
    (
        "EM13CHS605",
        "Em seu discurso sobre a razão de Estado, o pensador florentino Nicolau Maquiavel afirma que o governante deve evitar ser odiado pelos súditos. Para escapar do ódio popular, a principal cautela consiste em:",
        [
            "Distribuir todo o tesouro estatal da Coroa para famílias nobres que organizem banquetes no castelo.",
            "Proibir a realização de julgamentos penais nos tribunais municipais das cidades portuárias do litoral.",
            "Abster-se de usurpar os bens e propriedades dos cidadãos e não violentar a honra de suas mulheres.",
            "Obrigar todos os jovens camponeses a aprenderem oratória com professores sofistas da Grécia arcaica.",
            "Renunciar voluntariamente ao comando dos exércitos sempre que enfrentar revoltas armadas no interior."
        ],
        "C",
        "- **Etapa 1:** Ler com atenção as advertências de Maquiavel no Capítulo XIX de *O Príncipe* sobre como evitar o ódio e o desprezo.\n- **Etapa 2:** Notar a regra prática: os homens esquecem mais rápido a morte do pai do que a perda do patrimônio.\n- **Etapa 3:** Identificar que respeitar a propriedade e a família dos súditos garante a sustentação política sem atrair revoltas vingativas."
    ),
    # q58 - Gab B
    (
        "EM13CHS101",
        "A análise iconográfica das pinturas da corte de Luís XIV revela o uso sistemático de vestimentas suntuosas, armaduras reluzentes e perucas volumosas. Esse aparato visual cumpria a função política de:",
        [
            "Facilitar o disfarce do governante quando este precisava caminhar incógnito entre camponeses no mercado.",
            "Construir a dignidade sagrada da monarquia, elevando a pessoa pública do rei acima da vulnerabilidade humana comum.",
            "Demonstrar que o monarca francês pertencia à mesma classe social dos tecelões pobres das cidades do norte.",
            "Ocultar os tesouros de ouro trazidos das colônias para evitar a cobrança de tributos pelo papado de Roma.",
            "Subordinar a moda da corte francesa às orientações dos alfaiates que serviam na corte imperial de Madri."
        ],
        "B",
        "- **Etapa 1:** Analisar a tese de Peter Burke sobre a 'fabricação' da imagem régia na modernidade absolutista.\n- **Etapa 2:** Observar a distinção entre os 'dois corpos do rei' (o corpo físico frágil e o corpo político sagrado imortal).\n- **Etapa 3:** Concluir que a encenação visual reforçava a majestade incomparável da Coroa no imaginário popular e nobiliárquico."
    ),
    # q59 - Gab D
    (
        "EM13CHS603",
        "A crise do absolutismo no final do século XVIII articulou-se à ascensão da filosofia iluminista. O ponto central da contestação iluminista ao modelo absolutista atacou:",
        [
            "A unificação monetária e fiscal promovida pelos reis, exigindo o retorno aos múltiplos pedágios feudais locais.",
            "A utilização do Direito Romano nas faculdades de Direito, propondo o retorno aos duelos tribais germânicos.",
            "A existência de marinha militar para defender as fronteiras territoriais contra invasores estrangeiros.",
            "O fundamento teológico do Direito Divino e o arbítrio régio, defendendo direitos naturais e separação de poderes.",
            "A cobrança de tarifas aduaneiras sobre ferramentas de ferro importadas de cidades da península Itálica."
        ],
        "D",
        "- **Etapa 1:** Situar o embate entre o absolutismo de Antigo Regime e o pensamento filosófico das Luzes (Locke, Montesquieu, Rousseau).\n- **Etapa 2:** Analisar os pilares criticados: privilégios estamentais de nascimento, ausência de constituição e poder sem freios.\n- **Etapa 3:** Reconhecer que o Iluminismo contrapôs ao absolutismo os princípios da igualdade jurídica formal, do contrato liberal e da tripartição funcional de poderes."
    ),
    # q60 - Gab A
    (
        "EM13CHS101",
        "Ao contrastar o Estado Absolutista da Idade Moderna com o Estado Democrático de Direito contemporâneo, a principal ruptura histórica reside no fato de que, na ordem contemporânea:",
        [
            "O poder emana do povo e a soberania subordina-se à Constituição e aos direitos humanos universais inalienáveis.",
            "Os governantes exercem mandatos vitalícios transmitidos hereditariamente para os filhos mais velhos da família.",
            "O clero e a aristocracia proprietária de terras desfrutam de isenção tributária garantida em decretos sagrados.",
            "Os julgamentos criminais são realizados secretamente sem direito à ampla defesa do cidadão perante o júri.",
            "As leis são promulgadas exclusivamente por soberanos absolutistas que concentram o poder executivo e judiciário."
        ],
        "A",
        "- **Etapa 1:** Avaliar a evolução da soberania política da Idade Moderna (personificada no rei) para a contemporaneidade.\n- **Etapa 2:** Analisar o princípio republicano e democrático: o poder não é propriedade de uma dinastia, mas resulta do sufrágio popular.\n- **Etapa 3:** Concluir que o Estado Constitucional contemporâneo subordina a autoridade política à dignidade humana e à legalidade democrática."
    )
]

def montar_documento():
    cabecalho = f"""---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "A Formação dos Estados Nacionais Modernos e a Concentração do Poder Real (Unificação Monetária, Fiscal, Jurídica e Exércitos Permanentes); A Aliança Estratégica entre Monarquia e Burguesia Mercantil e a Subordinação Cortesã da Nobreza Feudal (Debate Historiográfico: Perry Anderson e Norbert Elias); As Teorias Políticas Justificadoras do Absolutismo: Nicolau Maquiavel (O Príncipe, Virtù e Fortuna, Autonomia da Política e Razão de Estado), Thomas Hobbes (Leviatã, Estado de Natureza, Contrato Social e o Soberano Absoluto Protetor), Jean Bodin (Conceito de Soberania Perpétua) e Jacques Bossuet (A Teoria do Direito Divino dos Reis); O Caso Francês: Luís XIV, O Rei-Sol ('O Estado sou eu'), a Sociedade de Corte em Versalhes e o Apogeu do Absolutismo."
ebook_fonte: "em-his-c03-centralizacao-poder-absolutismo-moderno.md"
habilidades: "EM13CHS101, EM13CHS603, EM13CHS605, H6, H11, H12, H21"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# Exercícios — A Centralização do Poder e o Absolutismo Monárquico na Idade Moderna

## Nível Básico (Questões 1-20)
"""
    corpo = [cabecalho]
    
    # 1 a 20
    for idx, (hab, enun, alts, gab, res) in enumerate(basicas, 1):
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: basico | objeto: {slug_objeto} -->"
        letras = ["a)", "b)", "c)", "d)", "e)"]
        alts_fmt = "\n".join([f"{l} {txt}" for l, txt in zip(letras, alts)])
        bloco = f"{tag}\n### Questão {idx}\n{enun}\n\n{alts_fmt}\n\n**Gabarito:** {gab}\n**Resolução:** {res}\n"
        corpo.append(bloco)
        
    corpo.append("## Nível Intermediário (Questões 21-40)\n")
    
    # 21 a 40
    for idx, (hab, enun, alts, gab, res) in enumerate(intermediarias, 21):
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: intermediario | objeto: {slug_objeto} -->"
        letras = ["a)", "b)", "c)", "d)", "e)"]
        alts_fmt = "\n".join([f"{l} {txt}" for l, txt in zip(letras, alts)])
        bloco = f"{tag}\n### Questão {idx}\n{enun}\n\n{alts_fmt}\n\n**Gabarito:** {gab}\n**Resolução:** {res}\n"
        corpo.append(bloco)
        
    corpo.append("## Nível Difícil (Questões 41-60)\n")
    
    # 41 a 60
    for idx, (hab, enun, alts, gab, res) in enumerate(dificeis, 41):
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: dificil | objeto: {slug_objeto} -->"
        letras = ["a)", "b)", "c)", "d)", "e)"]
        alts_fmt = "\n".join([f"{l} {txt}" for l, txt in zip(letras, alts)])
        bloco = f"{tag}\n### Questão {idx}\n{enun}\n\n{alts_fmt}\n\n**Gabarito:** {gab}\n**Resolução Detalhada:**\n{res}\n"
        corpo.append(bloco)
        
    corpo.append("""## Referências

- ANDERSON, Perry. *Linhagens do Estado Absolutista*. Tradução de João Roberto Martins Filho. 3. ed. São Paulo: Brasiliense, 2004.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.
- BURKE, Peter. *A Fabricação do Rei: A Construção da Imagem Pública de Luís XIV*. Tradução de Maria Luiza X. de A. Borges. Rio de Janeiro: Jorge Zahar, 1994.
- ELIAS, Norbert. *A Sociedade de Corte: Investigação sobre a Sociologia da Realeza e da Aristocracia de Corte*. Tradução de Pedro Süssekind. Rio de Janeiro: Jorge Zahar, 2001.
- HOBBES, Thomas. *Leviatã, ou Matéria, Forma e Poder de um Estado Eclesiástico e Civil*. Tradução de João Paulo Monteiro e Maria Beatriz Nizza da Silva. São Paulo: Martins Fontes, 2003.
- MAQUIAVEL, Nicolau. *O Príncipe*. Tradução de Maria Júlia Goldwasser. 4. ed. São Paulo: Martins Fontes, 2010.
- SKINNER, Quentin. *As Fundações do Pensamento Político Moderno*. Tradução de Renato Janine Ribeiro e Laura Teixeira Motta. São Paulo: Companhia das Letras, 1996.
""")
    
    return "\n".join(corpo)

def testar_e_validar():
    conteudo = montar_documento()
    
    # 1. Checagem R$
    assert "R$" not in conteudo, "Símbolo R$ encontrado!"
    
    # 2. Gabaritos
    gabs = re.findall(r'\*\*Gabarito:\*\*\s*([A-E])', conteudo)
    print(f"Total de gabaritos encontrados: {len(gabs)}")
    assert len(gabs) == 60, f"Esperado 60, obtido {len(gabs)}"
    
    contagem = Counter(gabs)
    print(f"Contagem de gabaritos: {contagem}")
    for letra in ['A', 'B', 'C', 'D', 'E']:
        assert 8 <= contagem[letra] <= 16, f"Desbalanceamento na letra {letra}: {contagem[letra]}"
        
    streak = 1
    max_streak = 1
    for i in range(1, len(gabs)):
        if gabs[i] == gabs[i-1]:
            streak += 1
            max_streak = max(max_streak, streak)
        else:
            streak = 1
    print(f"Maior repetição consecutiva: {max_streak}")
    assert max_streak <= 3, f"Streak excedeu 3: {max_streak}"
    
    # 3. Pedantismo / Concursês
    padroes_pedantes_universais = [
        r"\bsupracitad[oa]s?\b", r"\boutrossim\b", r"\bdestarte\b", r"\bprecípu[oa]s?\b",
        r"\bconsubstancia\w*\b", r"\bdepreende-se\b", r"\binfere-se\s+que\s+a\s+assertiva\b",
        r"\bassertiva\b", r"\bmormente\b", r"\bno\s+tocante\s+a\b", r"\batinente\w*\b",
        r"\bconcernente\w*\b", r"\bdirimir\b", r"\benseja\w*\b", r"\bauferir\b",
        r"\bprescind\w*\b", r"\bimprescind\w*\b", r"\binexor\w*\b", r"\bidiossincra\w*\b",
        r"\banátema\b", r"\bprerrogativa\w*\b", r"\bcorrobor\w*\b", r"\bintrínsec[oa]s?\b",
        r"\bextrínsec[oa]s?\b", r"\bdicotomi\w*\b", r"\bsubjacente\w*\b", r"\befêmer[oa]s?\b",
        r"\bmitigar\b", r"\bfomentar\b", r"\bhegemônic\w*\b", r"\bepistemológic\w*\b",
        r"\bontológic\w*\b", r"\baxiológic\w*\b", r"\bteleológic\w*\b", r"\bhermenêutic\w*\b",
        r"\bpropedêutic\w*\b", r"\bvernáculo\b", r"\bqui-la\b", r"\bfi-lo\b", r"\bfizerdes\b",
        r"\baqueloutro\w*\b"
    ]
    corpo_lower = conteudo.lower()
    for pat in padroes_pedantes_universais:
        m_ped = re.search(pat, corpo_lower)
        if m_ped:
            raise SystemExit(f"ERRO: Palavra pedante detectada: '{m_ped.group(0)}'")
            
    # 4. Grava rascunho temporário
    with open(arquivo_temporario, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho gravado em: {arquivo_temporario}")
    
    # 5. Executa validador_educamob.py
    cmd = ["python", os.path.join(dir_base, "validador_educamob.py"), arquivo_temporario, caminho_final]
    print(f"Executando validador oficial...")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=dir_base)
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
        
    if res.returncode != 0:
        raise SystemExit(f"Erro na validação oficial: Exit Code {res.returncode}")
        
    print(f"Sucesso absoluto! Capítulo 03 validado e salvo com Exit Code 0.")

if __name__ == "__main__":
    testar_e_validar()

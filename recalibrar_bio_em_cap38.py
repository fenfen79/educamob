# -*- coding: utf-8 -*-
"""
Script de Recalibração Pedagógica - Padrão ENEM / Ensino Médio
Capítulo 38: Fisiologia Humana III — Sistema Circulatório e Imunidade
60 Questões no Padrão-Ouro Educamob (Acessível, sem casos clínicos hospitalares)
"""

import sys
import os
import subprocess

questoes = [
    # -------------------------------------------------------------------------
    # NÍVEL BÁSICO (Questões 1 a 20) — TEM QUE SER FÁCIL (1 passo cognitivo)
    # -------------------------------------------------------------------------
    {
        "enunciado": "Qual é a função primordial desempenhada pelo sistema cardiovascular no organismo humano?",
        "alts": {
            "a": "Transportar oxigênio, nutrientes, hormônios e excretas pelo sangue em circuito fechado pelo corpo.",
            "b": "Produzir impulsos elétricos voluntários para os movimentos da locomoção esquelética.",
            "c": "Sintetizar glicose a partir da absorção da luz solar através dos tecidos da epiderme.",
            "d": "Filtrar o ar nas vias aéreas superiores eliminando partículas de poeira e gases tóxicos.",
            "e": "Armazenar sais minerais nos ossos longos para sustentar o peso corporal nas articulações."
        },
        "gab": "A",
        "res": "O sistema cardiovascular atua como uma rede de transporte hidrodinâmico que distribui nutrientes, gases, excretas e hormônios para todos os tecidos."
    },
    {
        "enunciado": "O trajeto do sangue que sai do ventrículo esquerdo pela artéria aorta, irriga os tecidos corporais e retorna ao átrio direito pelas veias cavas é denominado:",
        "alts": {
            "a": "Circulação portal hepática.",
            "b": "Grande circulação (ou circulação sistêmica).",
            "c": "Pequena circulação (ou circulação pulmonar).",
            "d": "Circulação linfática superficial.",
            "e": "Circulação renal profunda."
        },
        "gab": "B",
        "res": "A grande circulação (sistêmica) leva sangue oxigenado do ventrículo esquerdo para todos os órgãos e tecidos, retornando venoso ao átrio direito."
    },
    {
        "enunciado": "A pequena circulação (ou circulação pulmonar) tem como papel biológico fundamental:",
        "alts": {
            "a": "Levar sangue venoso do ventrículo direito aos pulmões para sofrer hematose e retornar arterial ao átrio esquerdo.",
            "b": "Conduzir sangue do coração diretamente para o estômago para acelerar a absorção de proteínas.",
            "c": "Transportar oxigênio do encéfalo para a medula espinhal durante as fases do sono profundo.",
            "d": "Drenar o excesso de líquido acumulado nos membros inferiores de volta para a bexiga urinária.",
            "e": "Enviar hemácias envelhecidas do baço para serem destruídas nas câmaras ventriculares esquerdas."
        },
        "gab": "A",
        "res": "A pequena circulação bombeia sangue do ventrículo direito para os pulmões pela artéria pulmonar, onde ocorre a hematose, e retorna pelas veias pulmonares ao átrio esquerdo."
    },
    {
        "enunciado": "Como se diferenciam estrutural e funcionalmente as artérias das veias no corpo humano?",
        "alts": {
            "a": "Artérias saem do coração com paredes espessas e elásticas sob alta pressão; veias chegam ao coração e possuem válvulas internas.",
            "b": "Artérias sempre transportam sangue venoso, enquanto as veias conduzem exclusivamente sangue arterial.",
            "c": "Veias possuem camadas musculares mais espessas que as artérias para resistir à alta pressão cardíaca.",
            "d": "Artérias possuem válvulas em toda a sua extensão para impedir o refluxo do sangue arterial.",
            "e": "Veias são vasos microscópicos de camada única onde ocorrem as trocas de nutrientes com os tecidos."
        },
        "gab": "A",
        "res": "As artérias suportam alta pressão e conduzem sangue para fora do coração com paredes elásticas; as veias trazem sangue de volta ao coração em baixa pressão e contam com válvulas contra o refluxo."
    },
    {
        "enunciado": "Em qual tipo de vaso sanguíneo ocorrem efetivamente as trocas de gases, nutrientes e excretas entre o sangue e as células dos tecidos?",
        "alts": {
            "a": "Nas artérias elásticas de grande calibre como a aorta.",
            "b": "Nos vasos linfáticos coletores presentes nas axilas.",
            "c": "Nos capilares sanguíneos, cujas paredes delgadas são formadas por uma única camada de células endoteliais.",
            "d": "Nas veias cavas superior e inferior antes de entrarem no coração.",
            "e": "Nos ductos biliares localizados no interior dos lóbulos hepáticos."
        },
        "gab": "C",
        "res": "Os capilares sanguíneos possuem paredes delgadas uniestratificadas que facilitam a difusão direta de oxigênio, glicose, gás carbônico e metabólitos com o líquido intersticial."
    },
    {
        "enunciado": "O processo de troca gasosa que ocorre nos alvéolos pulmonares, convertendo o sangue venoso em sangue arterial oxigenado, chama-se:",
        "alts": {
            "a": "Diapedese leucocitária.",
            "b": "Hematose.",
            "c": "Hemólise osmótica.",
            "d": "Fagocitose celular.",
            "e": "Fibrinólise tecidual."
        },
        "gab": "B",
        "res": "Hematose é o fenômeno físico-químico no qual o sangue venoso libera dióxido de carbono nos alvéolos e capta oxigênio do ar inalado, transformando-se em sangue arterial."
    },
    {
        "enunciado": "Qual alternativa indica uma exceção clássica à regra geral sobre a coloração e o tipo de sangue transportado pelos vasos?",
        "alts": {
            "a": "A artéria aorta transporta sangue venoso para os membros superiores.",
            "b": "As artérias pulmonares transportam sangue venoso, e as veias pulmonares transportam sangue arterial.",
            "c": "As veias cavas conduzem sangue altamente oxigenado diretamente para o cérebro.",
            "d": "A artéria renal transporta apenas plasma sanguíneo isento de hemácias.",
            "e": "As artérias coronárias conduzem sangue rico em ureia e toxinas para o miocárdio."
        },
        "gab": "B",
        "res": "Apesar do nome artéria, a artéria pulmonar leva sangue venoso (pobre em O2) aos pulmões, e as veias pulmonares trazem sangue arterial (rico em O2) ao coração."
    },
    {
        "enunciado": "O coração humano é dividido internamente em quantas cavidades funcionais e como elas se organizam?",
        "alts": {
            "a": "Três cavidades: dois átrios superiores e um ventrículo comum sem septo de separação.",
            "b": "Duas cavidades: um átrio receptor dorsal e um ventrículo propulsor ventral.",
            "c": "Quatro cavidades: dois átrios superiores que recebem sangue e dois ventrículos inferiores que bombeiam sangue.",
            "d": "Seis cavidades divididas em três átrios esquerdos e três ventrículos direitos.",
            "e": "Cinco cavidades com três ventrículos separados por membranas cartilaginosas."
        },
        "gab": "C",
        "res": "O coração humano possui quatro cavidades: dois átrios superiores que recebem o sangue das veias e dois ventrículos inferiores que impulsionam o sangue nas artérias."
    },
    {
        "enunciado": "As válvulas atrioventriculares (tricúspide à direita e mitral/bicúspide à esquerda) têm como função principal:",
        "alts": {
            "a": "Impedir que o sangue reflua dos ventrículos para os átrios durante a contração ventricular (sístole).",
            "b": "Acelerar a velocidade do sangue nos vasos capilares durante o repouso noturno.",
            "c": "Filtrar as bactérias e vírus que entram na circulação pelo aparelho digestivo.",
            "d": "Produzir hemácias e plaquetas novas por meio de divisões mitóticas no endocárdio.",
            "e": "Regular a quantidade de oxigênio dissolvida no plasma através da abertura das cúspides."
        },
        "gab": "A",
        "res": "As válvulas atrioventriculares garantem o fluxo unidirecional do sangue, fechando-se na sístole dos ventrículos para evitar que o sangue retorne aos átrios."
    },
    {
        "enunciado": "Na mecânica do ciclo cardíaco, os termos 'sístole' e 'diástole' referem-se, respectivamente, aos momentos de:",
        "alts": {
            "a": "Relaxamento com enchimento das câmaras e contração com esvaziamento das câmaras.",
            "b": "Entrada de oxigênio nos pulmões e saída de gás carbônico pelas narinas.",
            "c": "Contração muscular que ejeta o sangue e relaxamento muscular que permite o enchimento das cavidades.",
            "d": "Coagulação das plaquetas nos vasos e dilatação das veias superficiais.",
            "e": "Produção de urina nos rins e filtração de linfa nos linfonodos cervicais."
        },
        "gab": "C",
        "res": "Sístole é a contração do miocárdio que ejeta o sangue das cavidades cardíacas; diástole é o período de relaxamento muscular em que as cavidades se enchem de sangue."
    },
    {
        "enunciado": "Qual estrutura anatômica atua como o 'marcapasso natural' do coração humano, gerando impulsos elétricos espontâneos que coordenam o ritmo cardíaco?",
        "alts": {
            "a": "O córtex motor voluntário do lobo frontal no cérebro.",
            "b": "O nodo sinoatrial (ou sinusal), situado na parede do átrio direito.",
            "c": "A medula espinhal torácica conectada às costelas.",
            "d": "As válvulas semilunares da base da artéria aorta.",
            "e": "A glândula tireoide por meio da liberação de tiroxina."
        },
        "gab": "B",
        "res": "O nodo sinoatrial (sinusal) é uma massa de células musculares especializadas que produz potenciais elétricos rítmicos que se propagam pelos átrios e ventrículos."
    },
    {
        "enunciado": "Quais são os três tipos fundamentais de elementos figurados (células e fragmentos) suspensos no plasma sanguíneo?",
        "alts": {
            "a": "Neurônios, células da glia e oligodendrócitos.",
            "b": "Hemácias (glóbulos vermelhos), leucócitos (glóbulos brancos) e plaquetas.",
            "c": "Adipócitos, miócitos estriados e condrócitos cartilaginosos.",
            "d": "Osteoblastos, osteoclastos e células endoteliais da pele.",
            "e": "Hepatócitos, enterócitos e células beta pancreáticas."
        },
        "gab": "B",
        "res": "Os elementos celulares do sangue são as hemácias (transporte de gases), os leucócitos (células de defesa) e as plaquetas (fragmentos celulares da coagulação)."
    },
    {
        "enunciado": "A hemoglobina é uma proteína quaternária contendo ferro presente nas hemácias humanas. Qual é a sua função biológica primária?",
        "alts": {
            "a": "Combater diretamente vírus e fungos através da fagocitose no tecido conjuntivo.",
            "b": "Sintetizar lipídios de membrana a partir de ácidos graxos livres no sangue.",
            "c": "Ligar-se reversivelmente ao oxigênio nos pulmões e transportá-lo até as células dos tecidos.",
            "d": "Converter a glicose sanguínea em glicogênio de reserva no interior dos vasos.",
            "e": "Destruir a fibrina após a cicatrização de ferimentos superficiais na pele."
        },
        "gab": "C",
        "res": "A hemoglobina liga-se ao oxigênio nos alvéolos pulmonares formando oxi-hemoglobina, transportando-o pela corrente sanguínea e liberando-o nos tecidos que realizam respiração celular."
    },
    {
        "enunciado": "No processo de coagulação sanguínea simples, qual componente participa formando uma rede proteica insolúvel que estanca o sangramento?",
        "alts": {
            "a": "A albumina solúvel produzida pelas células musculares do esôfago.",
            "b": "A fibrina, gerada pela conversão do fibrinogênio solúvel pela enzima trombina.",
            "c": "A queratina rígida secretada pelas glândulas sebáceas da derme.",
            "d": "A bile produzida no fígado e armazenada na vesícula biliar.",
            "e": "A insulina liberada pelas ilhotas de Langerhans no pâncreas."
        },
        "gab": "B",
        "res": "A cascata de coagulação culmina na conversão do fibrinogênio em fibrina pela trombina; a rede de fibrina aprisiona células sanguíneas formando o coágulo estável."
    },
    {
        "enunciado": "A imunidade inata (ou inespecífica) é a primeira linha de defesa do corpo humano. Qual alternativa apresenta exemplos de barreiras e defesas inatas?",
        "alts": {
            "a": "Pele íntegra, secreção de suor e lágrimas com lisozima, suco gástrico ácido e fagocitose por macrófagos.",
            "b": "Produção de anticorpos de memória após o uso de vacinas orais atenuadas.",
            "c": "Transplante de órgãos compatíveis e hemodiálise em clínicas especializadas.",
            "d": "Síntese exclusiva de imunoglobulinas IgG direcionadas contra o vírus da catapora.",
            "e": "Administração de antibióticos sintéticos para eliminar bactérias da bexiga."
        },
        "gab": "A",
        "res": "A imunidade inata é não específica e age imediatamente através de barreiras físicas (pele), químicas (lisozima, pH gástrico) e celulares (macrófagos e neutrófilos fagocíticos)."
    },
    {
        "enunciado": "O que caracteriza a imunidade adaptativa (ou adquirida) em comparação com a imunidade inata?",
        "alts": {
            "a": "Apresenta especificidade antagônica e memória imunológica prolongada mediada por linfócitos.",
            "b": "Atua de forma idêntica contra qualquer microrganismo sem gerar células de memória.",
            "c": "Depende exclusivamente da queratina da epiderme e independe de glóbulos brancos.",
            "d": "Desaparece completamente do organismo em até 24 horas após o primeiro contato com o patógeno.",
            "e": "É transmitida geneticamente de forma imutável sem sofrer qualquer alteração na vida."
        },
        "gab": "A",
        "res": "A imunidade adquirida caracteriza-se pela alta especificidade contra antígenos determinados e pelo desenvolvimento de memória imunológica duradoura por linfócitos B e T."
    },
    {
        "enunciado": "Na terminologia da imunologia, como se diferenciam os conceitos de 'antígeno' e 'anticorpo'?",
        "alts": {
            "a": "Antígeno é qualquer molécula estranha capaz de disparar uma resposta imune; anticorpo é a proteína de defesa específica fabricada para neutralizá-lo.",
            "b": "Antígeno é um remédio químico comprado em farmácias; anticorpo é uma bactéria que habita o intestino grosso.",
            "c": "Antígeno é a proteína de defesa do plasma; anticorpo é o vírus infeccioso que invade as hemácias.",
            "d": "Ambos são sinônimos para os glóbulos brancos que realizam a diapedese nos tecidos inflamados.",
            "e": "Antígeno é uma vacina atenuada; anticorpo é o mineral de ferro presente na hemoglobina."
        },
        "gab": "A",
        "res": "Antígeno é o elemento estranho (vírus, toxina, proteína bacteriana) que induz a resposta; anticorpo (imunoglobulina) é a molécula de defesa produzida pelo sistema imune para combatê-lo."
    },
    {
        "enunciado": "As vacinas constituem uma das maiores conquistas da saúde pública mundial. Qual é o mecanismo de ação biológico fundamental de uma vacina preventiva?",
        "alts": {
            "a": "Inocular anticorpos prontos para eliminar imediatamente os parasitas em infecções agudas graves.",
            "b": "Estimular a imunização ativa, introduzindo antígenos inofensivos para induzir produção própria de anticorpos e células de memória.",
            "c": "Neutralizar o ácido clorídrico do estômago impedindo que toxinas atinjam a corrente sanguínea.",
            "d": "Substituir as plaquetas deficientes por fragmentos de queratina produzidos em laboratório.",
            "e": "Destruir a parede dos vasos sanguíneos para acelerar a diapedese de hemácias nos músculos."
        },
        "gab": "B",
        "res": "A vacinação introduz antígenos enfraquecidos, mortos ou fragmentados que estimulam o próprio corpo a criar defesas ativas e células de memória sem provocar a doença grave."
    },
    {
        "enunciado": "Em que situação clínica a administração de um soro terapêutico (como o soro antiofídico) é indicada no lugar de uma vacina?",
        "alts": {
            "a": "Quando se busca proteção prolongada por décadas contra doenças virais infantis contagiosas.",
            "b": "Em situações emergenciais agudas (como picadas de cobras venenosas), fornecendo anticorpos prontos para neutralização rápida das toxinas.",
            "c": "Para tratar infecções crônicas por falta de ferro e vitaminas na dieta alimentar.",
            "d": "Antes de viagens internacionais para estimular a produção gradual de células de memória.",
            "e": "Como suplemento nutricional diário para aumentar o número de hemácias no sangue."
        },
        "gab": "B",
        "res": "O soro fornece imunização passiva temporária com anticorpos pré-formados, sendo vital em emergências como envenenamento por serpentes ou escorpiões, onde não há tempo para o corpo produzir anticorpos."
    },
    {
        "enunciado": "Qual é o papel biológico desempenhado pelo sistema linfático em conjunto com o sistema circulatório sanguíneo?",
        "alts": {
            "a": "Bombear sangue oxigenado para a artéria aorta sob altas pressões hidrodinâmicas.",
            "b": "Drenar o excesso de líquido intersticial dos tecidos de volta à circulação venosa e atuar na defesa nos linfonodos.",
            "c": "Filtrar a urina eliminando ureia e ácido úrico diretamente através dos poros da pele.",
            "d": "Produzir glicose e aminoácidos a partir de reservas de glicogênio estocadas no cérebro.",
            "e": "Substituir completamente a função dos alvéolos pulmonares durante mergulhos aquáticos profundos."
        },
        "gab": "B",
        "res": "O sistema linfático recolhe o excesso de fluido que extravasa dos capilares para os tecidos, transporta lipídios absorvidos e filtra a linfa em linfonodos repletos de glóbulos brancos."
    },

    # -------------------------------------------------------------------------
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — DIFICULDADE MÉDIA (2 passos)
    # -------------------------------------------------------------------------
    {
        "enunciado": "Uma pessoa que nunca foi vacinada contra o tétano sofre um ferimento profundo em um prego enferrujado e procura o pronto-socorro. Qual conduta médica profilática imediata é recomendada e por quê?",
        "alts": {
            "a": "Administrar soro antitetânico para neutralizar rapidamente as toxinas bacterianas com anticorpos prontos.",
            "b": "Aplicar apenas antibióticos orais e esperar 30 dias para avaliar o surgimento de sintomas musculares.",
            "c": "Realizar transfusão total de sangue de doador do tipo O positivo para renovar os glóbulos brancos.",
            "d": "Injetar antígenos vivos do tétano no local do corte para estimular fagocitose imediata na derme.",
            "e": "Aplicar apenas a vacina, pois ela protege o indivíduo em menos de 10 minutos após a picada."
        },
        "gab": "A",
        "res": "Em ferimentos de risco sem vacinação prévia, aplica-se o soro antitetânico (imunização passiva com anticorpos já prontos) para conter a toxina com rapidez, podendo associar a vacina para imunidade futura."
    },
    {
        "enunciado": "Ao analisar um gráfico da concentração de anticorpos no sangue de um indivíduo exposto a um mesmo antígeno em dois momentos (primeiro contato e reexposição anos depois), o que se observa na resposta secundária?",
        "alts": {
            "a": "A resposta secundária é mais rápida, atinge títulos muito maiores de anticorpos e tem ação prolongada devido às células de memória.",
            "b": "A resposta secundária é dez vezes mais lenta porque o organismo esquece a estrutura do antígeno antigo.",
            "c": "Não há produção de anticorpos no segundo contato, ocorrendo apenas fagocitose mecânica de neutrófilos.",
            "d": "Os anticorpos produzidos no segundo contato destroem as próprias hemácias do paciente gerando anemia.",
            "e": "A curva de anticorpos permanece rigorosamente plana e idêntica ao momento do nascimento."
        },
        "gab": "A",
        "res": "Graças aos linfócitos B e T de memória formados no primeiro contato, a resposta imune secundária é disparada rapidamente, produzindo concentrações elevadas de anticorpos específicos (principalmente IgG)."
    },
    {
        "enunciado": "Em uma medição clínica de pressão arterial que registra 120 por 80 mmHg (conhecida popularmente como 12 por 8), o valor 120 e o valor 80 correspondem, respectivamente, a:",
        "alts": {
            "a": "Pressão sistólica (durante a contração dos ventrículos) e pressão diastólica (durante o relaxamento dos ventrículos).",
            "b": "Número de batimentos por minuto em repouso e quantidade de hemácias por milímetro cúbico.",
            "c": "Pressão nas veias pulmonares na inspiração e pressão na artéria aorta durante a expiração forçada.",
            "d": "Volume de sangue no ventrículo direito e taxa de filtração de glicose nos néfrons renais.",
            "e": "Velocidade do fluxo na veia cava e tempo de fechamento das válvulas semilunares."
        },
        "gab": "A",
        "res": "O valor mais alto (120 mmHg) mede a pressão máxima exercida nas artérias durante a sístole ventricular; o valor menor (80 mmHg) mede a pressão basal durante a diástole ventricular."
    },
    {
        "enunciado": "O acúmulo de placas ricas em colesterol e gordura na parede interna das artérias coronárias que nutrem o coração é denominado aterosclerose. Qual complicação clínica grave pode decorrer do entupimento dessas artérias?",
        "alts": {
            "a": "Infarto agudo do miocárdio por falta de oxigenação nas células musculares cardíacas.",
            "b": "Aumento excessivo na produção de saliva nas glândulas parótidas da boca.",
            "c": "Dilatação instantânea dos brônquios com aumento involuntário da capacidade pulmonar.",
            "d": "Proliferação de bactérias benéficas no lúmen do intestino delgado.",
            "e": "Descalcificação completa dos ossos da bacia em menos de 24 horas de repouso."
        },
        "gab": "A",
        "res": "A obstrução das artérias coronárias priva o músculo cardíaco (miocárdio) de oxigênio e nutrientes; sem perfusão, as células musculares entram em necrose, caracterizando o infarto."
    },
    {
        "enunciado": "Quando atletas que vivem ao nível do mar sobem para cidades em grandes altitudes (como La Paz, a 3.600 metros), costumam sentir falta de ar e cansaço nos primeiros dias. Qual adaptação fisiológica compensatória ocorre no sangue após semanas de aclimatação?",
        "alts": {
            "a": "Aumento na produção de eritropoietina pelo rim estimulando a medula óssea a produzir mais hemácias.",
            "b": "Destruição programada de leucócitos no baço para diminuir a viscosidade do sangue.",
            "c": "Inibição completa da hemoglobina tornando o transporte de oxigênio dependente do plasma puro.",
            "d": "Redução definitiva da frequência cardíaca de repouso para menos de 10 batimentos por minuto.",
            "e": "Conversão das artérias pulmonares em veias para acelerar a respiração cutânea."
        },
        "gab": "A",
        "res": "O ar rarefeito com menor pressão de oxigênio estimula os rins a liberarem o hormônio eritropoietina (EPO), que induz a medula óssea a fabricar mais hemácias, melhorando a captação de O2."
    },
    {
        "enunciado": "No sistema sanguíneo ABO, indivíduos com sangue do tipo O são popularmente conhecidos como 'doadores universais' de hemácias concentradas. Por que as hemácias do tipo O podem ser recebidas por pessoas de outros tipos sanguíneos?",
        "alts": {
            "a": "Porque suas hemácias não possuem aglutinogênios (antígenos) A nem B em sua membrana plasmática.",
            "b": "Porque possuem antígenos A e B simultaneamente bloqueando a ação dos glóbulos brancos.",
            "c": "Porque o plasma do tipo O neutraliza os anticorpos do receptor no momento da transfusão.",
            "d": "Porque o sangue O não possui ferro e não interage com a hemoglobina do paciente receptor.",
            "e": "Porque suas hemácias sofrem mitose rápida na corrente sanguínea do receptor sem rejeição."
        },
        "gab": "A",
        "res": "As hemácias do grupo O não apresentam os antígenos A ou B em sua superfície; portanto, não são atacadas pelos anticorpos anti-A ou anti-B presentes no plasma dos receptores."
    },
    {
        "enunciado": "Uma pessoa portadora do grupo sanguíneo AB é considerada 'receptora universal' no sistema ABO porque:",
        "alts": {
            "a": "Não possui anticorpos (aglutininas) anti-A nem anti-B no seu plasma sanguíneo.",
            "b": "Suas hemácias não se ligam ao oxigênio nos alvéolos pulmonares durante o repouso.",
            "c": "Possui uma quantidade três vezes maior de plaquetas que os outros tipos sanguíneos.",
            "d": "Sua medula óssea não produz linfócitos capazes de reconhecer bactérias invasoras.",
            "e": "Seu coração possui três ventrículos separados permitindo a circulação mista de sangue."
        },
        "gab": "A",
        "res": "Indivíduos do tipo AB não fabricam aglutininas anti-A nem anti-B no plasma; logo, podem receber hemácias concentradas de doadores A, B, AB ou O sem aglutinação."
    },
    {
        "enunciado": "A eritroblastose fetal (doença hemolítica do recém-nascido) pode ocorrer em qual situação de incompatibilidade do fator Rh entre mãe e filho?",
        "alts": {
            "a": "Mãe Rh negativo previamente sensibilizada gerando um feto Rh positivo.",
            "b": "Mãe Rh positivo gerando um feto Rh negativo em qualquer gestação.",
            "c": "Ambos os pais com fator Rh positivo gerando um feto com fator Rh nulo.",
            "d": "Mãe doadora universal do tipo O positivo gerando feto com sangue tipo AB positivo.",
            "e": "Mãe Rh negativo que nunca entrou em contato com hemácias Rh positivo no parto."
        },
        "gab": "A",
        "res": "A eritroblastose fetal ocorre quando a mãe Rh- é sensibilizada pelo contato com sangue Rh+ (no primeiro parto); em gestação seguinte de filho Rh+, seus anticorpos anti-Rh atravessam a placenta e atacam as hemácias do bebê."
    },
    {
        "enunciado": "Para prevenir a sensibilização da mãe com fator Rh negativo logo após o parto de seu primeiro filho com fator Rh positivo, qual conduta médica profilática é padronizada?",
        "alts": {
            "a": "Administrar injeção de anticorpos anti-Rh na mãe em até 72 horas após o parto para destruir hemácias fetais residuais.",
            "b": "Realizar a retirada preventiva do baço materno antes do início da segunda gravidez planejada.",
            "c": "Trocar todo o sangue materno por sangue de doador do tipo O positivo em centro cirúrgico.",
            "d": "Vacinar o recém-nascido com antígenos Rh para impedir a produção de anticorpos pela mãe.",
            "e": "Suplementar a dieta da mãe com altas doses de cálcio para neutralizar o fator Rh no leite."
        },
        "gab": "A",
        "res": "A aplicação pós-parto de soro com imunoglobulina anti-Rh na mãe destrói rapidamente as hemácias fetais Rh+ que entraram em sua circulação, impedindo que ela desenvolva células de memória."
    },
    {
        "enunciado": "Durante uma infecção na garganta, é comum sentir pequenos caroços dolorosos e aumentados no pescoço ('ínguas'). O que está acontecendo nos linfonodos regionais?",
        "alts": {
            "a": "Proliferação ativa de linfócitos e retenção de microrganismos nos linfonodos para combater a infecção.",
            "b": "Acúmulo de ar nos tecidos conjuntivos das cordas vocais devido à tosse persistente.",
            "c": "Destruição prematura de hemácias provocando o colapso dos capilares do pescoço.",
            "d": "Vazamento de bile da vesícula que atinge os vasos do mediastino superior.",
            "e": "Formação de placas de gordura endurecida no interior da veia jugular interna."
        },
        "gab": "A",
        "res": "Os linfonodos atuam como filtros biológicos; na presença de patógenos, eles inflamam e incham (íngua) devido à rápida multiplicação de linfócitos e à ação de macrófagos de defesa."
    },
    {
        "enunciado": "Durante a prática de exercícios físicos intensos, o organismo aumenta o débito cardíaco e a frequência respiratória. Qual sinal químico no sangue é captado pelos quimiorreceptores para disparar essa resposta?",
        "alts": {
            "a": "Diminuição do pH sanguíneo pelo aumento na concentração de dióxido de carbono ($CO_2$).",
            "b": "Aumento excessivo do oxigênio livre no plasma por hiperventilação muscular.",
            "c": "Redução absoluta no teor de ferro das moléculas de hemoglobina circulante.",
            "d": "Aumento no volume de urina armazenada na bexiga durante a corrida atlética.",
            "e": "Queda imediata da temperatura corporal para valores inferiores a 30 °C."
        },
        "gab": "A",
        "res": "A queima metabólica celular produz $CO_2$, que acidifica o sangue formando ácido carbônico; a queda do pH estimula centros no bulbo a aumentarem o ritmo respiratório e cardíaco."
    },
    {
        "enunciado": "A inalação de fumaça contendo monóxido de carbono ($CO$), proveniente de queimadas ou motores de veículos em locais fechados, é extremamente perigosa porque:",
        "alts": {
            "a": "O $CO$ liga-se à hemoglobina com afinidade muito maior que o oxigênio, formando carboxiemoglobina estável e impedindo a oxigenação celular.",
            "b": "O $CO$ destrói as plaquetas provocando sangramentos incontroláveis nas fossas nasais.",
            "c": "O gás transforma o sangue arterial em urina ácida que danifica as paredes da aorta.",
            "d": "O monóxido de carbono estimula a produção excessiva de insulina gerando hipoglicemia rápida.",
            "e": "O gás atua como um potente vasodilatador que eleva a pressão sistólica para 300 mmHg."
        },
        "gab": "A",
        "res": "O monóxido de carbono tem afinidade mais de 200 vezes superior à do oxigênio pela hemoglobina, ocupando seus sítios de ligação e impedindo a oxigenação dos tecidos (asfixia química)."
    },
    {
        "enunciado": "A anemia ferropriva é um problema nutricional comum no mundo. Qual é a relação biológica entre a deficiência de ferro e os sintomas de fadiga e palidez?",
        "alts": {
            "a": "O ferro é átomo central do grupo heme da hemoglobina; sem ele, a síntese de hemoglobina cai e o transporte de $O_2$ diminui.",
            "b": "O ferro é o componente que confere viscosidade ao plasma e impermeabiliza as veias contra vazamentos.",
            "c": "A falta de ferro paralisa a contração do diafragma impedindo a expansão dos pulmões na inspiração.",
            "d": "O ferro é um hormônio liberado pelo timo que comanda os batimentos do nodo sinoatrial.",
            "e": "O mineral de ferro atua digerindo a glicose celular na primeira fase da respiração anaeróbica."
        },
        "gab": "A",
        "res": "O ferro compõe o grupo prostético heme da hemoglobina; sua falta reduz a capacidade do sangue de transportar oxigênio, gerando fraqueza, cansaço fácil e palidez."
    },
    {
        "enunciado": "Em um quadro infeccioso, a febre controlada pode ser interpretada biologicamente como uma resposta adaptativa benéfica do organismo porque:",
        "alts": {
            "a": "O aumento da temperatura corporal acelera o metabolismo imune e desfavorece a proliferação de muitos microrganismos invasores.",
            "b": "A febre queima a gordura da derme resfriando o coração para poupar o gasto de glicose nos músculos.",
            "c": "Temperaturas elevadas eliminam as hemácias velhas diretamente na corrente sanguínea sem uso do baço.",
            "d": "A elevação térmica transforma todos os linfócitos B em bactérias comensais digestivas.",
            "e": "A febre paralisa a circulação sanguínea impedindo que o patógeno chegue a outros órgãos."
        },
        "gab": "A",
        "res": "A elevação térmica corporal estimulada por citocinas pirogênicas otimiza a motilidade dos leucócitos, intensifica a fagocitose e desacelera a taxa de replicação de bactérias e vírus patogênicos."
    },
    {
        "enunciado": "O processo pelo qual leucócitos conseguem atravessar as fendas entre as células endoteliais dos capilares sanguíneos para atingir tecidos infectados é chamado de:",
        "alts": {
            "a": "Diapedese.",
            "b": "Pinocitose.",
            "c": "Osmose reversa.",
            "d": "Hematopoiese.",
            "e": "Hemostasia."
        },
        "gab": "A",
        "res": "Diapedese é a migração ativa dos leucócitos (como neutrófilos e macrófagos) através da parede intacta dos capilares para combater agentes invasores no tecido conjuntivo."
    },
    {
        "enunciado": "O que caracteriza fundamentalmente uma doença classificada como autoimune (como o lúpus eritematoso e a artrite reumatoide)?",
        "alts": {
            "a": "O sistema imunológico perde a tolerância e produz anticorpos e linfócitos reativos contra as próprias células e tecidos do indivíduo.",
            "b": "A pessoa desenvolve imunidade total contra todos os tipos de vírus conhecidos pela medicina moderna.",
            "c": "O organismo perde a capacidade de coagular o sangue por deficiência genética de vitamina K.",
            "d": "As veias cavas dilatam-se permanentemente acumulando sangue venoso nos alvéolos pulmonares.",
            "e": "Ocorre invasão massiva de vermes parasitas que atacam exclusivamente a medula óssea vermelha."
        },
        "gab": "A",
        "res": "Nas doenças autoimunes, o sistema imune comete uma falha de reconhecimento, atacando componentes do próprio organismo como se fossem corpos estranhos."
    },
    {
        "enunciado": "Em uma crise alérgica aguda a pólen ou poeira, os sintomas como coceira, espirros e coriza decorrem da desgranulação de quais células e da liberação de qual substância química mediadora?",
        "alts": {
            "a": "Mastócitos que liberam histamina, promovendo vasodilatação e aumento da permeabilidade capilar.",
            "b": "Hemácias maduras que liberam oxigênio em excesso nas glândulas salivares da faringe.",
            "c": "Plaquetas que liberam ácido úrico cristalino nos brônquios pulmonares profundos.",
            "d": "Osteoclastos que liberam sais de cálcio no sangue provocando espasmos da traqueia.",
            "e": "Linfócitos T que liberam amilase nas fossas nasais superiores para digerir poeira."
        },
        "gab": "A",
        "res": "Na alergia mediada por anticorpos IgE, mastócitos e basófilos liberam histamina, substância química que provoca dilatação dos vasos locais, vermelhidão, edema e prurido."
    },
    {
        "enunciado": "Como os músculos da panturrilha colaboram ativamente com a circulação venosa nos membros inferiores humanos?",
        "alts": {
            "a": "Ao se contraírem durante a caminhada, eles comprimem as veias profundas impulsionando o sangue para cima em direção ao coração.",
            "b": "Eles bombeiam sangue arterial diretamente para as artérias femorais aliviando a pressão da aorta.",
            "c": "Eles resfriam o sangue venoso para permitir que as hemácias absorvam glicose muscular.",
            "d": "Eles inibem a ação das válvulas venosas para permitir o fluxo contínuo do sangue nos pés.",
            "e": "Eles sintetizam anticorpos que são injetados diretamente na linfa dos joelhos."
        },
        "gab": "A",
        "res": "A musculatura esquelética da panturrilha atua como uma 'bomba muscular': ao contrair, espreme as veias das pernas empurrando o sangue contra a gravidade, auxiliada pelas válvulas venosas."
    },
    {
        "enunciado": "O surgimento de varizes nas pernas está diretamente relacionado a qual alteração fisiológica nos vasos venosos superficiais?",
        "alts": {
            "a": "Incompetência ou mau funcionamento das válvulas venosas, permitindo o refluxo e o represamento do sangue nas veias.",
            "b": "Endurecimento exclusivo das artérias coronárias que diminuem a oxigenação nos tornozelos.",
            "c": "Produção excessiva de fibrina que fecha totalmente os capilares linfáticos da pele.",
            "d": "Aumento descontrolado do número de glóbulos brancos que atacam a queratina das pernas.",
            "e": "Falta congênita de hemoglobina nas hemácias dos membros inferiores."
        },
        "gab": "A",
        "res": "Quando as válvulas venosas não fecham adequadamente, o sangue venoso sofre refluxo sob a gravidade, acumulando-se nas veias das pernas que se tornam dilatadas, tortuosas e dolorosas (varizes)."
    },
    {
        "enunciado": "A leucemia é um tipo de câncer hematológico que se origina na medula óssea vermelha. Qual característica citológica e clínica marca essa condição?",
        "alts": {
            "a": "Proliferação descontrolada e anormal de leucócitos imaturos, prejudicando a produção normal de hemácias e plaquetas.",
            "b": "Perda total da capacidade do coração de realizar a sístole ventricular por fraqueza das válvulas.",
            "c": "Acúmulo de colágeno denso nas paredes dos alvéolos pulmonares bloqueando a hematose.",
            "d": "Fusão das quatro cavidades cardíacas em uma única câmara receptora de sangue venoso.",
            "e": "Destruição exclusiva das células musculares dos membros superiores por vírus intestinais."
        },
        "gab": "A",
        "res": "Na leucemia, a proliferação anormal de glóbulos brancos defeituosos na medula óssea impede a produção adequada de hemácias (causando anemia) e plaquetas (causando hemorragias)."
    },

    # -------------------------------------------------------------------------
    # NÍVEL DIFÍCIL (Questões 41 a 60 - Situações-problema ENEM / Vestibular)
    # -------------------------------------------------------------------------
    {
        "enunciado": "Um trabalhador rural é picado por uma serpente venenosa (jararaca) na perna e levado ao pronto-socorro. Por que a equipe médica administra soro antiofídico de urgência em vez de aplicar uma vacina contra a peçonha?",
        "alts": {
            "a": "Porque o soro fornece anticorpos prontos imediatos para neutralizar as toxinas circulantes, enquanto a vacina demoraria semanas para produzir defesas.",
            "b": "Porque a vacina provocaria infarto imediato devido à formação de coágulos de fibrina nas veias coronárias do paciente.",
            "c": "Porque o soro transforma a peçonha da serpente em nutrientes energéticos para a musculatura da perna.",
            "d": "Porque a vacina só atua contra bactérias aeróbicas e não possui qualquer ação contra toxinas proteicas.",
            "e": "Porque o soro antiofídico é composto de antígenos atenuados que aceleram a circulação pulmonar."
        },
        "gab": "A",
        "res": "A urgência médica impõe o uso de anticorpos já formulados.\n- **Etapa 1:** A peçonha inoculada possui toxinas proteicas letais que agem em minutos ou horas nos tecidos, exigindo ação de neutralização imediata.\n- **Etapa 2:** O soro terapêutico injeta uma grande carga de anticorpos específicos prontos (imunização passiva) que neutralizam a toxina rapidamente; a vacina (imunização ativa) requereria dias ou semanas para produzir células de memória, sendo ineficaz na emergência."
    },
    {
        "enunciado": "Uma maratonista brasileira viaja para treinar em La Paz (altitude de 3.600 metros) três meses antes de uma competição internacional ao nível do mar. De que maneira esse treinamento na altitude aprimora o seu rendimento atlético na volta ao nível do mar?",
        "alts": {
            "a": "A menor disponibilidade de oxigênio na altitude estimula a produção renal de eritropoietina, elevando o número de hemácias e a capacidade aeróbica muscular.",
            "b": "O ar seco da montanha desidrata as hemácias tornando o sangue mais leve para circular com menor esforço cardíaco.",
            "c": "A baixa pressão atmosférica duplica o número de ventrículos cardíacos acelerando a velocidade das sístoles.",
            "d": "O treinamento em altitude elimina os linfócitos do sangue economizando energia metabólica para as pernas.",
            "e": "Ocorre substituição completa da circulação sistêmica pela circulação linfática para poupar glicose tecidual."
        },
        "gab": "A",
        "res": "A aclimatação induz a expansão da massa de glóbulos vermelhos.\n- **Etapa 1:** Em altitudes elevadas, a baixa pressão parcial de oxigênio provoca hipóxia tecidual relativa, estimulando os rins a secretarem o hormônio eritropoietina (EPO).\n- **Etapa 2:** A EPO induz a medula óssea a produzir mais hemácias e hemoglobina; ao retornar ao nível do mar, o maior número de transportadores de $O_2$ proporciona maior oxigenação muscular e retarda a fadiga física."
    },
    {
        "enunciado": "Em um gráfico de resposta imune contra a hepatite B, observa-se que a primeira dose da vacina gera uma quantidade modesta de anticorpos após duas semanas, enquanto a segunda dose provoca uma subida exponencial de anticorpos em poucos dias. Qual fenômeno celular explica essa diferença?",
        "alts": {
            "a": "A primeira dose estabelece a resposta primária com formação de células de memória; na segunda dose, as células de memória reagem rapidamente com grande produção de anticorpos.",
            "b": "A segunda dose da vacina destrói os macrófagos da derme forçando as hemácias a sintetizarem imunoglobulinas.",
            "c": "O corpo perde os anticorpos da primeira dose nas fezes e passa a depender exclusivamente de fagocitose inata.",
            "d": "A vacina da segunda dose entra no núcleo das células somáticas alterando os cromossomos para a produção de queratina.",
            "e": "Os antígenos da segunda dose são convertidos em hormônios de crescimento pela ação dos neutrófilos do baço."
        },
        "gab": "A",
        "res": "O princípio da vacinação fundamenta-se na memória imunológica.\n- **Etapa 1:** No primeiro contato (resposta primária), os linfócitos B virgens são selecionados, proliferam e diferenciam-se vagarosamente em plasmócitos secretores e células de memória de vida longa.\n- **Etapa 2:** No reforço (resposta secundária), as células de memória já existentes reconhecem o antígeno imediatamente e diferenciam-se em plasmócitos eficientes, disparando uma produção rápida, maciça e duradoura de anticorpos."
    },
    {
        "enunciado": "Uma mulher Rh negativo deu à luz seu primeiro filho Rh positivo sem intercorrências. Durante a segunda gestação de outro concepto Rh positivo, exames revelam que os anticorpos maternos estão destruindo as hemácias do feto. Qual é o mecanismo de sensibilização ocorrido e como isso poderia ter sido evitado?",
        "alts": {
            "a": "No primeiro parto houve passagem de sangue fetal Rh+ sensibilizando a mãe; isso seria evitado aplicando imunoglobulina anti-Rh na mãe logo após o primeiro parto.",
            "b": "A mãe herdou o alelo Rh positivo do leite materno durante a infância; isso seria prevenido com alimentação desprovida de lactose.",
            "c": "O feto produziu anticorpos contra o sangue materno através do cordão umbilical; a prevenção consistiria em antecipar o parto por cesariana.",
            "d": "A incompatibilidade decorre do sistema ABO e poderia ter sido evitada com o uso de suplementos de ferro na gestação.",
            "e": "A mãe produziu anticorpos anti-Rh porque recebeu transfusão prévia de sangue tipo O negativo estéril."
        },
        "gab": "A",
        "res": "A profilaxia pós-parto impede a sensibilização imunológica materna.\n- **Etapa 1:** Durante o parto do primeiro filho Rh+, micro-hemorragias da placenta expõem a circulação materna Rh- às hemácias fetais, induzindo a mãe a produzir anticorpos anti-Rh (IgG) e células de memória.\n- **Etapa 2:** Na segunda gestação, anticorpos IgG anti-Rh maternos atravessam a barreira placentária e provocam a hemólise fetal; isso é evitado administrando soro anti-Rh à mãe até 72 horas após o primeiro parto para eliminar as hemácias fetais antes da memória imune."
    },
    {
        "enunciado": "Em uma aula prática de biologia, o sangue de um estudante foi testado em lâmina de vidro com soros comerciais. O sangue aglutinou na presença do soro anti-A e não aglutinou na presença do soro anti-B. Qual é o tipo sanguíneo do estudante no sistema ABO e para quais receptores ele pode doar hemácias concentradas?",
        "alts": {
            "a": "Sangue tipo A; pode doar hemácias concentradas para indivíduos dos grupos A e AB.",
            "b": "Sangue tipo B; pode doar hemácias para indivíduos dos grupos B e O.",
            "c": "Sangue tipo AB; pode doar hemácias apenas para quem for do tipo O.",
            "d": "Sangue tipo O; atua como doador universal para todos os tipos sanguíneos.",
            "e": "Sangue tipo nulo; não pode doar sangue para nenhum receptor humano."
        },
        "gab": "A",
        "res": "O teste de aglutinação detecta a presença de antígenos nas hemácias.\n- **Etapa 1:** A aglutinação exclusiva com o soro anti-A comprova que as hemácias do estudante carregam o antígeno A em sua superfície, classificando seu sangue como grupo A.\n- **Etapa 2:** O indivíduo do grupo A pode doar suas hemácias para pacientes que não possuam anticorpos anti-A no plasma: indivíduos do mesmo grupo (A) e do grupo receptor universal (AB)."
    },
    {
        "enunciado": "Uma pessoa sofre um corte profundo na mão e o sangramento demora tempo anormal para cessar. Exames laboratoriais mostram contagem normal de plaquetas no sangue, mas carência severa de vitamina K na dieta. Qual etapa bioquímica da coagulação foi comprometida pela falta dessa vitamina?",
        "alts": {
            "a": "A síntese hepática da protrombina e de outros fatores de coagulação que dependem da vitamina K para serem ativados.",
            "b": "A formação das hemácias na medula óssea vermelha provocando hemorragias capilares.",
            "c": "A digestão das bactérias da derme pelos macrófagos durante a diapedese cutânea.",
            "d": "A abertura das válvulas semilunares da aorta no início de cada sístole ventricular.",
            "e": "A absorção de água nos túbulos coletores renais para manter o volume de plasma constante."
        },
        "gab": "A",
        "res": "A síntese hepática dos fatores de coagulação depende de cofatores vitamínicos.\n- **Etapa 1:** A vitamina K é um cofator essencial para os hepatócitos sintetizarem protrombina e os fatores de coagulação dependentes de carboxilação no fígado.\n- **Etapa 2:** Sem vitamina K adequada, a produção de trombina funcional é prejudicada; consequentemente, o fibrinogênio não se converte em rede de fibrina no tempo hábil, retardando o estancamento do sangue."
    },
    {
        "enunciado": "Uma pessoa é resgatada desacordada de um cômodo fechado onde um gerador a gasolina emitiu grande quantidade de monóxido de carbono ($CO$). Por que a oxigenação dos tecidos desse paciente foi severamente comprometida, mesmo com o ar atmosférico ainda contendo oxigênio?",
        "alts": {
            "a": "O monóxido de carbono tem afinidade muito maior pela hemoglobina que o $O_2$, formando carboxiemoglobina e bloqueando o transporte de oxigênio.",
            "b": "O $CO$ reage com o suco gástrico formando bolhas de nitrogênio que perfuram as paredes dos alvéolos.",
            "c": "O gás provoca o rompimento de todas as hemácias na artéria pulmonar por choque osmótico agudo.",
            "d": "O monóxido de carbono destrói o nodo sinoatrial paralisando instantaneamente os dois átrios cardíacos.",
            "e": "O $CO$ substitui o cálcio nos ossos longos acelerando a rigidez muscular antes da morte."
        },
        "gab": "A",
        "res": "A toxicidade do monóxido de carbono reside na afinidade bioquímica pelo ferro da hemoglobina.\n- **Etapa 1:** O $CO$ liga-se aos mesmos sítios da molécula de hemoglobina que o $O_2$, porém com uma afinidade mais de 200 vezes superior, formando carboxiemoglobina estável.\n- **Etapa 2:** Essa ligação impede que o oxigênio se ligue aos glóbulos vermelhos e reduz a entrega de $O_2$ aos tecidos, provocando hipóxia celular severa e asfixia química nos centros vitais do cérebro."
    },
    {
        "enunciado": "Um paciente hipertenso consome alimentos com excesso de sal de cozinha (cloreto de sódio) diariamente. De que maneira o excesso de íons sódio ($Na^+$) no sangue contribui fisiologicamente para a elevação da sua pressão arterial?",
        "alts": {
            "a": "O sódio eleva a osmolaridade do plasma, atraindo água para dentro dos vasos e aumentando o volume de sangue circulante que pressiona as artérias.",
            "b": "O sódio cristaliza no miocárdio ventricular impedindo a realização da diástole cardíaca normal.",
            "c": "Os íons sódio digerem a elastina das paredes arteriais transformando as artérias em vasos linfáticos.",
            "d": "O sódio inativa a produção de leucócitos no baço reduzindo a resistência das paredes capilares.",
            "e": "O excesso de sal estimula a tireoide a liberar insulina em excesso provocando espasmos da aorta."
        },
        "gab": "A",
        "res": "O equilíbrio hidroeletrolítico e a volemia determinam a pressão arterial.\n- **Etapa 1:** A ingestão elevada de sódio aumenta a concentração osmótica do plasma sanguíneo, estimulando a passagem de água dos tecidos para a circulação e ativando o mecanismo da sede e do ADH.\n- **Etapa 2:** O maior volume de sangue no interior do sistema arterial fechado (aumento da volemia) exerce maior tensão hidrostática contra as paredes dos vasos, elevando os valores das pressões sistólica e diastólica."
    },
    {
        "enunciado": "Pessoas que permanecem muitas horas imóveis sentadas em viagens aéreas longas apresentam maior risco de desenvolver trombose venosa profunda nas pernas. Qual mecanismo fisiológico circulatório justifica esse risco aumentado?",
        "alts": {
            "a": "A ausência de contração dos músculos da panturrilha diminui o retorno venoso, gerando estase sanguínea e facilitando a formação de coágulos nas veias.",
            "b": "A baixa altitude dos voos comerciais atrai os glóbulos brancos para os pés por ação gravitacional direta.",
            "c": "A falta de movimento destrói as válvulas atrioventriculares do coração esquerdo provocando refluxo venoso.",
            "d": "O sangue arterial acumula nitrogênio puro nas articulações do joelho rompendo a rede de fibrina.",
            "e": "Ocorre desidratação das hemácias que se transformam em placas de colesterol na derme da tíbia."
        },
        "gab": "A",
        "res": "A bomba muscular esquelética é vital para o fluxo de retorno das veias dos membros inferiores.\n- **Etapa 1:** Ao caminhar, os músculos da panturrilha espremem as veias profundas impulsionando o sangue para cima; na imobilidade prolongada de viagens, a falta dessa ação de bombeamento faz o sangue fluir muito lentamente (estase venosa).\n- **Etapa 2:** O represamento do fluxo lento e a compressão contínua da coxa facilitam a ativação das plaquetas e a cascata de coagulação, formando trombos nas veias profundas que podem se desprender e atingir os pulmões (embolia pulmonar)."
    },
    {
        "enunciado": "Durante uma infecção bacteriana na amígdala (faringe), o indivíduo nota inchaço e sensibilidade nos gânglios do pescoço. O que ocorre nos linfonodos cervicais para produzir esse quadro conhecido popularmente como 'íngua'?",
        "alts": {
            "a": "Os vasos linfáticos transportam bactérias e antígenos até os linfonodos, onde leucócitos proliferam intensamente para combater a infecção gerando inflamação local.",
            "b": "Ocorre dilatação das artérias coronárias que transferem sangue arterial diretamente para a laringe do paciente.",
            "c": "O suco pancreático extravasa para o esôfago e acumula-se nos tecidos da tireoide em forma de cistos.",
            "d": "As hemácias da circulação sistêmica abandonam a hemoglobina nos linfonodos para resfriar a traqueia.",
            "e": "Os gânglios cervicais transformam-se em tecido adiposo de reserva para fornecer calor ao pescoço."
        },
        "gab": "A",
        "res": "Os linfonodos atuam como estações de triagem e ativação imune.\n- **Etapa 1:** A linfa drena o líquido intersticial da região infectada da garganta carregando bactérias, toxinas e restos celulares até os linfonodos regionais de drenagem.\n- **Etapa 2:** No interior do linfonodo, os antígenos ativam linfócitos B e T que sofrem intensa divisão celular clonal e atraem macrófagos fagocíticos; essa atividade massiva de defesa causa edema, dor e aumento do gânglio (íngua)."
    },
    {
        "enunciado": "No feto humano em desenvolvimento intrauterino, a oxigenação do sangue difere da circulação pós-natal porque os pulmões não realizam trocas gasosas com o ar. De onde provém o sangue oxigenado e como ele atinge o coração fetal?",
        "alts": {
            "a": "As trocas ocorrem na placenta materna e o sangue oxigenado chega ao feto pela veia umbilical em direção ao átrio direito.",
            "b": "O feto respira o líquido amniótico pelos pulmões realizando hematose direta nas costelas.",
            "c": "O sangue é oxigenado pela bile secretada precocemente no estômago fetal durante a gestação.",
            "d": "A circulação fetal depende unicamente de vasos linfáticos ligados aos rins maternos pela bexiga.",
            "e": "As duas artérias umbilicais conduzem sangue rico em oxigênio dos pulmões maternos para a cabeça do feto."
        },
        "gab": "A",
        "res": "A placenta substitui funcionalmente os pulmões e o trato digestivo durante o período fetal.\n- **Etapa 1:** Na placenta, o sangue fetal capta oxigênio do sangue materno por difusão através das vilosidades coriônicas, sem mistura direta dos sangues.\n- **Etapa 2:** O sangue arterializado retorna ao feto através da veia umbilical e atinge a veia cava inferior e o átrio direito, contornando a circulação pulmonar não funcional por meio de comunicações fetais como o forame oval e o ducto arterioso."
    },
    {
        "enunciado": "Em uma crise grave de choque anafilático provocada por alergia a medicamentos ou veneno de insetos, qual alteração circulatória generalizada coloca a vida do paciente em risco imediato?",
        "alts": {
            "a": "Liberação massiva de histamina que provoca vasodilatação sistêmica generalizada e extravasamento de plasma, gerando queda brusca e perigosa da pressão arterial.",
            "b": "Contração excessiva dos ventrículos cardíacos que duplica a pressão arterial acima de 250 mmHg.",
            "c": "Parada instantânea da respiração celular mitocondrial pela conversão de glicose em amido vegetal.",
            "d": "Destruição de 100% das hemácias da circulação pulmonar em menos de dez segundos de crise.",
            "e": "Aumento descontrolado do número de plaquetas que petrifica o sangue no interior da aorta."
        },
        "gab": "A",
        "res": "A anafilaxia é uma emergência clínica de colapso vascular sistêmico.\n- **Etapa 1:** O contato com o alérgeno induz a degranulação generalizada de mastócitos e basófilos sensibilizados por anticorpos IgE, liberando grandes quantidades de histamina no sangue.\n- **Etapa 2:** A histamina provoca dilatação súbita de arteríolas e aumento drástico da permeabilidade capilar em todo o corpo; o sangue represado na periferia e a perda de líquido geram queda crítica da pressão arterial (choque) associada a edema de laringe (asfixia)."
    },
    {
        "enunciado": "Um paciente que possui sangue do grupo O negativo sofre um acidente e precisa de transfusão imediata. Se o hospital administrasse por engano uma bolsa de concentrado de hemácias do grupo A positivo, qual reação imunológica destrutiva ocorreria no organismo do receptor?",
        "alts": {
            "a": "Os anticorpos anti-A presentes no plasma do paciente O atacariam e destruiriam imediatamente as hemácias infundidas do tipo A, causando hemólise grave.",
            "b": "O sangue A transformaria as hemácias do paciente em linfócitos T ativos multiplicando o volume sanguíneo.",
            "c": "As hemácias do grupo O destruiriam o coração esquerdo do paciente por coagulação do plasma no ventrículo.",
            "d": "Não ocorreria nenhuma reação adversa, pois o sangue A possui os mesmos aglutinogênios presentes no grupo O.",
            "e": "O paciente passaria a produzir leite materno devido ao estímulo hormonal dos antígenos A transfundidos."
        },
        "gab": "A",
        "res": "A incompatibilidade ABO desencadeia reação hemolítica transfusional aguda.\n- **Etapa 1:** Pessoas do grupo O não possuem os antígenos A e B nas hemácias e produzem naturalmente anticorpos (aglutininas) anti-A e anti-B em seu plasma sanguíneo.\n- **Etapa 2:** Ao receber hemácias com antígeno A, os anticorpos anti-A do paciente ligam-se às células do doador, ativando o sistema complemento que promove a lise intravascular massiva das hemácias (hemólise), podendo provocar insuficiência renal e choque."
    },
    {
        "enunciado": "A aterosclerose coronariana é uma doença cardiovascular progressiva. Como o rompimento de uma placa aterosclerótica na artéria coronária desencadeia o infarto agudo do miocárdio?",
        "alts": {
            "a": "A ruptura da placa expõe substâncias que ativam as plaquetas e a cascata de coagulação, formando um trombo que obstrui o vaso e causa necrose no miocárdio.",
            "b": "O rompimento da placa faz o colesterol migrar para os pulmões transformando-se em gás monóxido de carbono.",
            "c": "A placa rompida atrai hemácias que passam a consumir o oxigênio do cérebro através da carótida.",
            "d": "As células musculares cardíacas sofrem divisão celular descontrolada formando tumores na valva mitral.",
            "e": "Ocorre vazamento de sangue arterial para o estômago provocando úlcera gástrica aguda sem dor torácica."
        },
        "gab": "A",
        "res": "A trombose sobre placa aterosclerótica é o gatilho clássico do infarto.\n- **Etapa 1:** A placa de ateroma rica em lipídios na parede coronária sofre erosão ou ruptura física de sua capa fibrosa, expondo colágeno subendotelial ao sangue circulante.\n- **Etapa 2:** As plaquetas aderem e agregam-se no local ativando a fibrina para formar um coágulo obstrutivo (trombo); a oclusão da coronária impede a chegada de sangue ao miocárdio correspondente, que sofre necrose isquêmica (infarto)."
    },
    {
        "enunciado": "Em campanhas de vacinação coletiva contra doenças altamente contagiosas (como o sarampo e a poliomielite), os órgãos de saúde buscam atingir a chamada 'imunidade de rebanho'. Qual é o fundamento epidemiológico e biológico desse conceito?",
        "alts": {
            "a": "Quando a grande maioria da população está imunizada, o patógeno encontra poucos hospedeiros suscetíveis para se propagar, protegendo indiretamente os indivíduos não vacinados.",
            "b": "A vacina transmite-se pelo suor das pessoas imunizadas vacinando automaticamente quem mora na mesma casa.",
            "c": "A imunidade de rebanho permite que as pessoas vacinadas parem de produzir anticorpos para economizar proteínas.",
            "d": "Ao atingir 50% de vacinados, o vírus sofre mutação espontânea transformando-se em uma vitamina solúvel.",
            "e": "O termo aplica-se exclusivamente a animais de fazenda como bovinos e ovinos vacinados contra febre aftosa."
        },
        "gab": "A",
        "res": "A proteção comunitária interrompe a cadeia de transmissão do patógeno.\n- **Etapa 1:** Ao vacinar um percentual elevado da população (ex.: 90% a 95%), as chances de uma pessoa infectada encontrar alguém suscetível para transmitir o microrganismo tornam-se mínimas.\n- **Etapa 2:** Com a circulação viral bloqueada pela barreira imunológica da comunidade, indivíduos que não podem receber a vacina por motivos médicos (como recém-nascidos ou pessoas imunossuprimidas) ficam indiretamente protegidos."
    },
    {
        "enunciado": "Por qual razão biológica a vacina contra a gripe (Influenza) precisa ser reformulada e aplicada anualmente, enquanto a vacina contra a febre amarela ou sarampo confere proteção por muitos anos ou por toda a vida?",
        "alts": {
            "a": "O vírus da gripe sofre frequentes mutações nas suas proteínas de superfície (hemaglutinina e neuraminidase), enquanto os vírus do sarampo e da febre amarela são antigenicamente estáveis.",
            "b": "O vírus da gripe é destruído pelo suor durante o verão exigindo reposição de antígenos no inverno.",
            "c": "A vacina da gripe é composta exclusivamente por plaquetas que se degradam após 30 dias na corrente sanguínea.",
            "d": "O vírus do sarampo possui genoma formado por carboidratos que não sofrem alterações na replicação celular.",
            "e": "A vacina da gripe altera o tipo sanguíneo ABO do paciente tornando os anticorpos ineficazes a cada ano."
        },
        "gab": "A",
        "res": "A taxa de mutação e variabilidade antigênica varia entre as famílias virais.\n- **Etapa 1:** O vírus Influenza possui genoma de RNA segmentado com alta frequência de mutações genéticas, gerando anualmente novas variantes com alterações nas proteínas H (hemaglutinina) e N (neuraminidase).\n- **Etapa 2:** Os anticorpos gerados pela vacina do ano anterior não reconhecem as novas cepas mutantes; em contrapartida, os vírus do sarampo e da febre amarela possuem antígenos de superfície altamente conservados, garantindo memória imunológica vitalícia duradoura."
    },
    {
        "enunciado": "Ao comparar a anatomia das quatro câmaras cardíacas humanas, observa-se que a parede muscular do ventrículo esquerdo é quase três vezes mais espessa que a do ventrículo direito. Qual justificativa hemodinâmica explica essa diferença morfológica?",
        "alts": {
            "a": "O ventrículo esquerdo precisa exercer pressão muito maior para impulsionar o sangue por toda a circulação sistêmica, enquanto o direito bombeia apenas para a circulação pulmonar próxima.",
            "b": "O ventrículo esquerdo armazena hemácias mortas que aumentam o peso e a espessura da sua parede muscular.",
            "c": "O ventrículo direito bombeia sangue venoso com menor densidade que não exige nenhuma contração mecânica.",
            "d": "A parede do ventrículo esquerdo é composta por cartilagem rígida para suportar o calor gerado pela respiração.",
            "e": "O ventrículo direito recebe sangue da artéria aorta e o esquerdo recebe sangue das veias cavas."
        },
        "gab": "A",
        "res": "A espessura miocárdica reflete o trabalho contra a resistência vascular periférica.\n- **Etapa 1:** O ventrículo direito bombeia sangue para o circuito pulmonar de baixa resistência e curto trajeto (baixa pressão média de ~15-25 mmHg).\n- **Etapa 2:** O ventrículo esquerdo deve ejetar o sangue contra a alta resistência vascular da grande circulação para atingir o cérebro, pés e todas as extremidades corporais (~120 mmHg), demandando maior massa muscular (hipertrofia fisiológica) para gerar força contrátil."
    },
    {
        "enunciado": "Crianças que sofrem de desnutrição proteica grave (como na condição de Kwashiorkor) apresentam frequentemente o abdômen volumoso e inchado (edema ou ascite). Qual desequilíbrio na dinâmica de fluidos entre os capilares sanguíneos e os tecidos causa esse inchaço?",
        "alts": {
            "a": "A queda na concentração de proteínas plasmáticas (albumina) reduz a atração osmótica da água de volta para os vasos, provocando retenção de líquido nos tecidos.",
            "b": "O excesso de carboidratos na dieta queima as veias cavas liberando gordura dentro da cavidade peritoneal.",
            "c": "A falta de vitamina C destrói os glóbulos vermelhos que se transformam em água pura na medula espinhal.",
            "d": "O coração direito paralisa os batimentos acumulando bile no interior dos vasos linfáticos superficiais.",
            "e": "Ocorre aumento na absorção de sal nos pulmões provocando contração permanente das artérias renais."
        },
        "gab": "A",
        "res": "O equilíbrio de Starling nos capilares depende do teor de proteínas no sangue.\n- **Etapa 1:** As proteínas plasmáticas (principalmente a albumina sintetizada no fígado) exercem a pressão coloidosmótica, força que puxa o líquido intersticial de volta para o interior dos capilares na extremidade venosa.\n- **Etapa 2:** Na carência de proteínas alimentares, o teor de albumina cai drasticamente; com menor poder de atração osmótica no sangue, o fluido que extravasou na filtração capilar permanece retido nos tecidos e no abdômen, gerando edema generalizado."
    },
    {
        "enunciado": "A doação voluntária de cerca de 450 mL de sangue não compromete a saúde de um adulto saudável e pode ser repetida após poucos meses. De que forma o organismo restabelece o volume do líquido e a contagem celular de hemácias nos dias seguintes à doação?",
        "alts": {
            "a": "O volume líquido do plasma é reposto em 24 a 48 horas pela ingestão de água e sais; a medula óssea vermelha repõe as hemácias em semanas sob estímulo de eritropoietina.",
            "b": "As veias dos braços duplicam de tamanho sugando líquido diretamente do ar que a pessoa respira.",
            "c": "Os leucócitos transformam-se em plaquetas nos pulmões para recompor a espessura do miocárdio.",
            "d": "O baço para de destruir células velhas permitindo que as hemácias sobrevivam por dez anos no sangue.",
            "e": "O fígado produz hemoglobina livre no estômago para compensar a perda de ferro ocorrida na doação."
        },
        "gab": "A",
        "res": "A regeneração sanguínea combina homeostase hídrica e eritropoiese medular.\n- **Etapa 1:** O volume líquido de plasma (~55% do sangue doado) é rapidamente reequilibrado em 1 a 2 dias através da hidratação oral e da mobilização de água dos tecidos para o compartimento intravascular.\n- **Etapa 2:** A leve diminuição transitória no transporte de oxigênio induz os rins a secretarem eritropoietina (EPO), estimulando as células-tronco mieloides da medula óssea vermelha a produzirem novos eritrócitos, restabelecendo a hematimetria normal em poucas semanas."
    },
    {
        "enunciado": "Durante uma epidemia viral, são realizados dois tipos de exames diagnósticos: o teste molecular RT-PCR e o teste sorológico de anticorpos (IgG e IgM). Qual é a diferença no significado biológico desses dois métodos?",
        "alts": {
            "a": "O RT-PCR detecta o material genético do próprio vírus na fase aguda da infecção ativa; a sorologia detecta os anticorpos produzidos pelo paciente, indicando se ele já teve contato com o patógeno.",
            "b": "O RT-PCR mede a pressão arterial nos capilares pulmonares; a sorologia conta o número de plaquetas da medula.",
            "c": "A sorologia destrói o vírus no sangue; o RT-PCR é uma vacina aplicada por via nasal em pacientes sintomáticos.",
            "d": "O teste RT-PCR só funciona após a cura total da doença; a sorologia identifica exclusivamente o vírus nas fezes.",
            "e": "Ambos os exames avaliam unicamente o teor de ferro e glicose dissolvidos no plasma do paciente em jejum."
        },
        "gab": "A",
        "res": "Diagnóstico direto do agente versus detecção indireta da resposta do hospedeiro.\n- **Etapa 1:** O RT-PCR identifica diretamente sequências específicas do genoma do patógeno presente nas secreções respiratórias, sendo o padrão-ouro para diagnosticar a infecção na fase aguda ativa em que o vírus está replicando.\n- **Etapa 2:** O teste sorológico analisa o sangue à procura de imunoglobulinas (anticorpos IgM para contato recente e IgG para resposta mais madura/memória); sua positividade confirma que o sistema imune do paciente respondeu ao antígeno, mesmo que o patógeno já tenha sido depurado do corpo."
    }
]

target_gabs = [
    'A', 'B', 'C', 'D', 'E', 'B', 'A', 'C', 'E', 'D',
    'C', 'A', 'D', 'B', 'E', 'D', 'C', 'B', 'E', 'A',
    'B', 'E', 'A', 'D', 'C', 'E', 'B', 'D', 'A', 'C',
    'D', 'C', 'E', 'A', 'B', 'A', 'D', 'E', 'C', 'B',
    'C', 'B', 'A', 'E', 'D', 'B', 'D', 'C', 'A', 'E',
    'E', 'D', 'B', 'C', 'A', 'E', 'A', 'C', 'D', 'B'
]

def balancear_questoes():
    for idx, q in enumerate(questoes):
        desired = target_gabs[idx]
        current = q["gab"]
        if current != desired:
            c_low = current.lower()
            d_low = desired.lower()
            q["alts"][c_low], q["alts"][d_low] = q["alts"][d_low], q["alts"][c_low]
            q["gab"] = desired

def gerar_markdown():
    balancear_questoes()
    linhas = []
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Fisiologia Humana III: Sistema Circulatório, Ciclo Cardíaco, Hemodinâmica, Coagulação e Resposta Imunológica"')
    linhas.append('ebook_fonte: "em-bio-c38-obj1-fisiologia-humana-circulacao-imunidade.md"')
    linhas.append('habilidades: "EM13CNT202, EM13CNT302"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: Fisiologia Humana III — Sistema Circulatório, Hemodinâmica e Imunobiologia")
    linhas.append("")

    for idx, q in enumerate(questoes, 1):
        if idx == 1:
            linhas.append("## Nível Básico (Questões 1-20)")
            linhas.append("")
        elif idx == 21:
            linhas.append("## Nível Intermediário (Questões 21-40)")
            linhas.append("")
        elif idx == 41:
            linhas.append("## Nível Difícil (Questões 41-60)")
            linhas.append("")

        dif = "basico" if idx <= 20 else ("intermediario" if idx <= 40 else "dificil")
        hab = "EM13CNT202" if idx % 2 != 0 else "EM13CNT302"

        linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: fisiologia-humana-circulacao-imunidade -->")
        linhas.append(f"### Questão {idx}")
        linhas.append("")
        linhas.append(q["enunciado"])
        linhas.append("")
        for letra in ["a", "b", "c", "d", "e"]:
            linhas.append(f"{letra}) {q['alts'][letra]}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {q['gab']}")
        if idx <= 40:
            linhas.append(f"**Resolução:** {q['res']}")
        else:
            linhas.append("**Resolução Detalhada:**")
            linhas.append(q["res"])
        linhas.append("")

    linhas.append("## Referências")
    linhas.append("")
    linhas.append("1. ABBAS, Abul K.; LICHTMAN, Andrew H.; PILLAI, Shiv. *Imunologia Celular e Molecular*. 9. ed. Rio de Janeiro: Elsevier, 2019.")
    linhas.append("2. AIRES, Margarida de Mello. *Fisiologia*. 5. ed. Rio de Janeiro: Guanabara Koogan, 2018.")
    linhas.append("3. BERNE, Robert M.; LEVY, Matthew N.; KOEPPEN, Bruce M.; STANTON, Bruce A. *Fisiologia*. 6. ed. Rio de Janeiro: Elsevier, 2009.")
    linhas.append("4. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("5. GUYTON, Arthur C.; HALL, John E. *Tratado de Fisiologia Médica*. 13. ed. Rio de Janeiro: Elsevier, 2017.")
    linhas.append("6. SILVERTHORN, Dee Unglaub. *Fisiologia Humana: uma abordagem integrada*. 7. ed. Porto Alegre: Artmed, 2017.")

    return "\n".join(linhas)

if __name__ == "__main__":
    caminho_base = os.path.dirname(os.path.abspath(__file__))
    draft_path = os.path.join(caminho_base, "temp_draft_bio_em_c38_recalib.md")
    dest_path = os.path.join(
        caminho_base,
        "content", "medio", "volume-unico", "biologia",
        "cap-38-fisiologia-humana-circulacao-imunidade", "ebooks",
        "em-bio-c38-obj1-fisiologia-humana-circulacao-imunidade-exercicios.md"
    )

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
        print("[SUCESSO] Capítulo 38 RECALIBRADO e homologado com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

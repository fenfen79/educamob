# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Biologia Ensino Médio
Capítulo 38: Fisiologia Humana III: Sistema Circulatório, Ciclo Cardíaco, Hemodinâmica, Coagulação e Resposta Imunológica
"""

import os
import sys
import subprocess

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

DESTINO = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\biologia\cap-38-fisiologia-humana-circulacao-imunidade\ebooks\em-bio-c38-obj1-fisiologia-humana-circulacao-imunidade-exercicios.md"
TEMP_DRAFT = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_bio_em_c38.md"

QUESTOES = [
    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20)
    # =========================================================================
    {
        "id": "q01", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Qual é a função fisiológica primordial desempenhada pelo sistema cardiovascular humano no organismo?",
        "alts": {
            "a": "Transportar oxigênio, nutrientes, hormônios e metabólitos por fluxo em circuito fechado, garantindo a homeostase tecidual.",
            "b": "Sintetizar glicose e aminoácidos a partir da energia solar absorvida pela derme superficial.",
            "c": "Produzir impulsos nervosos voluntários responsáveis pelo comando da musculatura esquelética dos membros.",
            "d": "Filtrar o ar inalado nas vias aéreas superiores eliminando partículas de poeira e microrganismos invasores.",
            "e": "Armazenar minerais nos ossos longos para atuar como alavancas biomecânicas da locomoção corporal."
        },
        "gab": "A",
        "res": "O sistema cardiovascular funciona como uma rede de transporte hidrodinâmico em circuito fechado para gases, nutrientes, excretas e hormônios."
    },
    {
        "id": "q02", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Em qual cavidade do coração humano desembocam as veias cavas superior e inferior trazendo sangue venoso da circulação sistêmica?",
        "alts": {
            "a": "No ventrículo esquerdo.",
            "b": "No átrio direito.",
            "c": "No ventrículo direito.",
            "d": "No átrio esquerdo.",
            "e": "No seio coronário."
        },
        "gab": "B",
        "res": "O átrio direito é a câmara receptora de baixa pressão que recebe o sangue venoso desoxigenado trazido pelas veias cavas."
    },
    {
        "id": "q03", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Qual valva atrioventricular regula a passagem unidirecional do sangue do átrio direito para o ventrículo direito?",
        "alts": {
            "a": "Valva aórtica.",
            "b": "Valva mitral.",
            "c": "Valva tricúspide.",
            "d": "Valva pulmonar.",
            "e": "Valva semilunar."
        },
        "gab": "C",
        "res": "A valva atrioventricular direita é denominada tricúspide por apresentar três cúspides fibrosas ancoradas por cordas tendíneas."
    },
    {
        "id": "q04", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Por qual razão estrutural a parede muscular do ventrículo esquerdo é cerca de três vezes mais espessa que a do ventrículo direito?",
        "alts": {
            "a": "Porque recebe sangue venoso desoxigenado que exige maior esforço enzimático digestivo.",
            "b": "Porque precisa bombear sangue apenas até os alvéolos pulmonares situados a curta distância física.",
            "c": "Porque armazena glicogênio e lipídios em grande quantidade para alimentar os nós elétricos atriais.",
            "d": "Porque gera altas pressões hidrostáticas para ejetar sangue por toda a grande circulação sistêmica.",
            "e": "Porque funciona como o principal filtro mecânico de resíduos metabólicos nitrogenados do organismo."
        },
        "gab": "D",
        "res": "O ventrículo esquerdo precisa vencer a elevada resistência vascular periférica da grande circulação, gerando pressões sistólicas acima de 120 mmHg."
    },
    {
        "id": "q05", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Qual estrutura de miócitos modificados localizada na parede do átrio direito atua como o marcapasso natural do coração?",
        "alts": {
            "a": "Fibras de Purkinje.",
            "b": "Feixe de His.",
            "c": "Nó atrioventricular.",
            "d": "Septo interventricular.",
            "e": "Nó sinoatrial."
        },
        "gab": "E",
        "res": "O nó sinoatrial (SA) dispara despolarizações espontâneas rítmicas e automáticas, ditando a frequência cardíaca basal própria."
    },
    {
        "id": "q06", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "O retardo fisiológico de condução elétrica de cerca de 0,10 segundo ocorre em qual estrutura do sistema excitatório cardíaco?",
        "alts": {
            "a": "Na artéria aorta.",
            "b": "No nó atrioventricular.",
            "c": "No nó sinoatrial.",
            "d": "Nas veias pulmonares.",
            "e": "No tronco pulmonar."
        },
        "gab": "B",
        "res": "O nó atrioventricular introduz um retardo de condução de cerca de 0,1s, permitindo que os átrios se esvaziem antes da sístole ventricular."
    },
    {
        "id": "q07", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Qual é a sequência cronológica correta da condução do impulso elétrico pelo miocárdio durante um batimento cardíaco normal?",
        "alts": {
            "a": "Fibras de Purkinje -> Nó atrioventricular -> Feixe de His -> Nó sinoatrial.",
            "b": "Nó atrioventricular -> Nó sinoatrial -> Fibras de Purkinje -> Feixe de His.",
            "c": "Nó sinoatrial -> Nó atrioventricular -> Feixe de His -> Fibras de Purkinje.",
            "d": "Feixe de His -> Fibras de Purkinje -> Nó sinoatrial -> Nó atrioventricular.",
            "e": "Nó sinoatrial -> Fibras de Purkinje -> Nó atrioventricular -> Feixe de His."
        },
        "gab": "C",
        "res": "A onda de excitação nasce no nó sinoatrial, atinge o nó atrioventricular, desce pelo feixe de His e ramifica-se pelas fibras de Purkinje."
    },
    {
        "id": "q08", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "A primeira bulha cardíaca audível ao estetoscópio (B1 ou 'TUM') é gerada por qual fenômeno mecânico no coração?",
        "alts": {
            "a": "Pelo relaxamento completo das quatro cavidades cardíacas durante a fase diastólica geral.",
            "b": "Pela abertura rápida das valvas semilunares aórtica e pulmonar durante o enchimento ventricular.",
            "c": "Pelo atrito do sangue contra as paredes elásticas da veia cava inferior e do seio coronário.",
            "d": "Pelo fechamento abrupto das valvas atrioventriculares no início da sístole ventricular.",
            "e": "Pela contração vigorosa dos músculos intercostais durante os movimentos de inspiração forçada."
        },
        "gab": "D",
        "res": "A primeira bulha (B1) decorre do fechamento das valvas mitral e tricúspide quando os ventrículos iniciam sua contração sistólica."
    },
    {
        "id": "q09", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "A segunda bulha cardíaca audível (B2 ou 'TÁ') é provocada imediatamente por qual evento valvular?",
        "alts": {
            "a": "Pela abertura das valvas atrioventriculares durante a sístole dos átrios.",
            "b": "Pelo fechamento das valvas mitral e tricúspide na diástole ventricular.",
            "c": "Pela contração espasmódica dos músculos papilares do ventrículo direito.",
            "d": "Pela ruptura de cordas tendíneas nas cúspides atriais durante o exercício.",
            "e": "Pelo fechamento abrupto das valvas semilunares ao término da sístole ventricular."
        },
        "gab": "E",
        "res": "A segunda bulha (B2) ocorre pelo fechamento das valvas aórtica e pulmonar quando a pressão arterial supera a dos ventrículos em relaxamento."
    },
    {
        "id": "q010", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Qual grande vaso arterial recebe o sangue oxigenado ejetado sob alta pressão pelo ventrículo esquerdo?",
        "alts": {
            "a": "Artéria aorta.",
            "b": "Veia cava superior.",
            "c": "Artéria pulmonar.",
            "d": "Veia jugular interna.",
            "e": "Veia pulmonar esquerda."
        },
        "gab": "A",
        "res": "A artéria aorta é o tronco arterial principal que distribui o sangue oxigenado do ventrículo esquerdo para todo o organismo."
    },
    {
        "id": "q011", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Quais vasos sanguíneos possuem dobras endoteliais internas que funcionam como válvulas para impedir o refluxo retrógrado do sangue?",
        "alts": {
            "a": "Arteríolas terminais.",
            "b": "Capilares fenestrados.",
            "c": "Veias dos membros.",
            "d": "Artérias elásticas.",
            "e": "Metarteríolas."
        },
        "gab": "C",
        "res": "As veias, principalmente nos membros inferiores, contêm válvulas semilunares que garantem o fluxo unidirecional em direção ao coração."
    },
    {
        "id": "q012", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Qual propriedade das grandes artérias elásticas permite converter o fluxo pulsátil do coração em um fluxo contínuo para os tecidos?",
        "alts": {
            "a": "Presença de válvulas semilunares a cada centímetro da túnica íntima.",
            "b": "Ausência total de tecido conjuntivo e de células endoteliais de revestimento.",
            "c": "Capacidade de absorver água por osmose a partir dos alvéolos pulmonares.",
            "d": "Recolhimento elástico da parede arterial durante a diástole dos ventrículos.",
            "e": "Contração voluntária controlada por nervos motores somáticos cranianos."
        },
        "gab": "D",
        "res": "A distensão elástica na sístole e o recuo elástico na diástole (efeito Windkessel) mantêm o fluxo contínuo e a pressão diastólica em cerca de 80 mmHg."
    },
    {
        "id": "q013", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Quais vasos da malha vascular representam os principais sítios de resistência vascular periférica para o controle da pressão arterial?",
        "alts": {
            "a": "Grandes veias cavas.",
            "b": "Capilares contínuos.",
            "c": "Troncos linfáticos.",
            "d": "Vênulas pós-capilares.",
            "e": "Arteríolas."
        },
        "gab": "E",
        "res": "As arteríolas possuem músculo liso circular espesso que modula o raio vascular, determinando a resistência vascular periférica e a pressão arterial."
    },
    {
        "id": "q014", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Qual proteína plasmática sintetizada pelo fígado é a principal responsável pela pressão oncótica do plasma sanguíneo?",
        "alts": {
            "a": "Albumina.",
            "b": "Hemoglobina.",
            "c": "Miosina.",
            "d": "Queratina.",
            "e": "Colágeno."
        },
        "gab": "A",
        "res": "A albumina representa cerca de 60% das proteínas do plasma e gera a força coloidosmótica que retém água no interior dos vasos sanguíneos."
    },
    {
        "id": "q015", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "As plaquetas (trombócitos) são fragmentos celulares anucleados originados a partir de quais células gigantes da medula óssea?",
        "alts": {
            "a": "Eritroblastos.",
            "b": "Megacariócitos.",
            "c": "Plasmócitos.",
            "d": "Monócitos.",
            "e": "Linfoblastos."
        },
        "gab": "B",
        "res": "As plaquetas derivam do desprendimento de fragmentos citoplasmáticos de células gigantes da medula óssea chamadas megacariócitos."
    },
    {
        "id": "q016", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Na cascata de coagulação, qual reação enzimática terminal resulta na formação da malha insolúvel que consolida o coágulo sanguíneo?",
        "alts": {
            "a": "Conversão de glicose em ácido pirúvico por ação da hexoquinase.",
            "b": "Transformação de albumina em globulina acelerada por íons ferro.",
            "c": "Degradação de fosfolipídios em ácidos graxos livres pela lipase.",
            "d": "Conversão de fibrinogênio solúvel em fibrina insolúvel catalisada pela trombina.",
            "e": "Hidrólise de amido em maltose desencadeada pela amilase salivar."
        },
        "gab": "D",
        "res": "A trombina cliva o fibrinogênio solúvel, transformando-o em monômeros de fibrina que polimerizam e formam a malha do coágulo estável."
    },
    {
        "id": "q017", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Qual vitamina lipossolúvel e qual íon mineral desempenham papéis catalíticos obrigatórios na cascata de coagulação sanguínea?",
        "alts": {
            "a": "Vitamina C e íon sódio.",
            "b": "Vitamina D e íon potássio.",
            "c": "Vitamina B12 e íon ferro.",
            "d": "Vitamina A e íon magnésio.",
            "e": "Vitamina K e íon cálcio."
        },
        "gab": "E",
        "res": "A vitamina K é necessária para a síntese hepática de fatores de coagulação e o cálcio (Ca2+) atua como cofator iônico essencial nas reações da cascata."
    },
    {
        "id": "q018", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Quais leucócitos são os mais numerosos na circulação e os primeiros a migrarem por diapedese ao foco de uma infecção bacteriana aguda?",
        "alts": {
            "a": "Neutrófilos.",
            "b": "Basófilos.",
            "c": "Linfócitos B.",
            "d": "Eosinófilos.",
            "e": "Plasmócitos."
        },
        "gab": "A",
        "res": "Os neutrófilos constituem 60% a 70% dos leucócitos sanguíneos e chegam rapidamente aos focos de infecção bacteriana, onde realizam fagocitose intensa."
    },
    {
        "id": "q019", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Quais células da imunidade inata destroem células corporais com infecção viral ou mutação neoplásica que deixaram de expressar o MHC-I?",
        "alts": {
            "a": "Macrófagos alveolares.",
            "b": "Células Natural Killer.",
            "c": "Mastócitos perivasculares.",
            "d": "Linfócitos T CD4+.",
            "e": "Neutrófilos bastonetes."
        },
        "gab": "B",
        "res": "As células Natural Killer (NK) identificam a ausência ou redução de MHC-I em células anômalas e liberam perforinas e granzimas para induzir sua apoptose."
    },
    {
        "id": "q020", "hab": "EM13CNT202", "dif": "basico", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Qual substância vasoativa liberada por mastócitos e basófilos deflagra vasodilatação e aumento de permeabilidade capilar na inflamação?",
        "alts": {
            "a": "Insulina.",
            "b": "Hemoglobina.",
            "c": "Histamina.",
            "d": "Renina.",
            "e": "Tiroxina."
        },
        "gab": "C",
        "res": "A histamina é o mediador químico clássico liberado por mastócitos que promove vasodilatação arteriolar e aumento da permeabilidade capilar."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # =========================================================================
    {
        "id": "q021", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "No leito capilar periférico, segundo as forças de Starling, por qual razão ocorre filtração de fluido do sangue para o espaço intersticial na extremidade arteriolar?",
        "alts": {
            "a": "Porque a pressão oncótica do plasma supera amplamente a pressão osmótica tecidual local.",
            "b": "Porque as válvulas semilunares fecham-se impedindo a passagem de proteínas de grande calibre.",
            "c": "Porque o fluxo sanguíneo atinge velocidade supersônica gerando vácuo mecânico intravascular.",
            "d": "Porque os glóbulos vermelhos consomem ativamente todo o oxigênio e a glicose do interstício.",
            "e": "Porque a pressão hidrostática capilar supera a pressão oncótica exercida pelas proteínas plasmáticas."
        },
        "gab": "E",
        "res": "Na extremidade arteriolar do capilar, a pressão hidrostática (~35 mmHg) supera a pressão oncótica (~25 mmHg), impulsionando fluido para o interstício."
    },
    {
        "id": "q022", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "O que acontece com o fluido intersticial excedente (cerca de 10% a 15%) que não é reabsorvido pelos capilares venulares nos tecidos?",
        "alts": {
            "a": "É recolhido pelos capilares linfáticos e conduzido pela linfa de volta à circulação venosa.",
            "b": "Cristaliza-se no interior dos tecidos moles formando placas ósseas de reforço esquelético.",
            "c": "É eliminado diretamente através dos poros sudoríparos da epiderme por difusão facilitada.",
            "d": "Evapora instantaneamente em razão da elevada temperatura do miocárdio ventricular.",
            "e": "Converte-se em bile hepática e é transportado até o duodeno pelos nervos cranianos."
        },
        "gab": "A",
        "res": "O excesso de filtrado intersticial é drenado pelos vasos linfáticos como linfa, filtrado em linfonodos e devolvido à circulação venosa pelo ducto torácico."
    },
    {
        "id": "q023", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "De que maneira a contração rítmica dos músculos esqueléticos da panturrilha contribui decisivamente para o retorno venoso ao coração?",
        "alts": {
            "a": "Inverte o sentido de circulação do sangue arterial para evitar a sobrecarga renal.",
            "b": "Comprime as veias profundas e impulsiona o sangue para cima através das válvulas unidirecionais.",
            "c": "Aquece o plasma sanguíneo facilitando a dissolução de cálculos de colesterol nas artérias.",
            "d": "Promove a oxigenação direta do sangue através do tecido muscular estriado voluntário.",
            "e": "Bloqueia a passagem de sangue para as veias cavas durante a sístole dos ventrículos."
        },
        "gab": "B",
        "res": "A bomba muscular da panturrilha comprime as veias profundas, empurrando o sangue em direção ascendente e impedindo o refluxo pelas válvulas venosas."
    },
    {
        "id": "q024", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Qual é a função desempenhada pelo Fator Tecidual (tromboplastina tecidual) após uma ruptura traumática do endotélio vascular?",
        "alts": {
            "a": "Dissolver a rede de fibrina para acelerar a drenagem de toxinas através dos capilares linfáticos.",
            "b": "Destruir os receptores de membrana dos linfócitos para impedir respostas inflamatórias crônicas.",
            "c": "Disparar a via tecidual rápida da cascata de coagulação, acelerando a ativação do Fator X.",
            "d": "Sintetizar albumina e fibrinogênio diretamente no interior dos alvéolos pulmonares lesados.",
            "e": "Converter glóbulos brancos em hemácias para compensar a perda volêmica no foco hemorrágico."
        },
        "gab": "C",
        "res": "O Fator Tecidual exposto no endotélio lesado ativa o fator VII na via do fator tecidual, convergindo velozmente para a ativação do Fator X e geração de trombina."
    },
    {
        "id": "q025", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Como se denomina o processo imunológico no qual anticorpos ou proteínas do sistema complemento recobrem antígenos para facilitar sua fagocitose?",
        "alts": {
            "a": "Diapedese.",
            "b": "Hematose.",
            "c": "Apoptose.",
            "d": "Opsonização.",
            "e": "Hemocaterese."
        },
        "gab": "D",
        "res": "A opsonização consiste na cobertura de patógenos por opsoninas (como IgG ou frações do complemento), permitindo seu reconhecimento ávido por macrófagos."
    },
    {
        "id": "q026", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Células apresentadoras de antígenos (como macrófagos e células dendríticas) exibem peptídeos antigênicos processados para linfócitos T CD4+ por meio de:",
        "alts": {
            "a": "Moléculas de MHC de classe II presentes em sua membrana celular.",
            "b": "Receptores de histamina acoplados a canais de cálcio voltagem-dependentes.",
            "c": "Proteínas de hemoglobina livres dissociadas no citoplasma fagocítico.",
            "d": "Moléculas de albumina conjugadas a cadeias leves de fibrinogênio insolúvel.",
            "e": "Vesículas de fosfocreatina liberadas na fenda sináptica neuromuscular."
        },
        "gab": "A",
        "res": "As APCs profissionais expressam moléculas de MHC classe II para apresentar peptídeos exógenos processados aos linfócitos T auxiliares (CD4+)."
    },
    {
        "id": "q027", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Por qual motivo fisiológico o linfócito T CD4+ (T-auxiliar ou T-helper) é considerado o maestro coordenador da imunidade adaptativa?",
        "alts": {
            "a": "Porque fagocita diretamente bactérias inteiras em velocidade três vezes superior à dos neutrófilos.",
            "b": "Porque secreta citocinas que ativam linfócitos B, linfócitos T CD8+ e potencializam macrófagos.",
            "c": "Porque se transforma em hemácia anucleada madura quando o nível de oxigênio sanguíneo diminui.",
            "d": "Porque secreta anticorpos IgG e IgM diretamente no lúmen do estômago para combater patógenos.",
            "e": "Porque produz trombina e fibrina solúvel no interior dos capilares para estancar hemorragias."
        },
        "gab": "B",
        "res": "O linfócito T CD4+ ativado libera interleucinas e citocinas fundamentais para a diferenciação dos linfócitos B e ativação dos linfócitos T citotóxicos e macrófagos."
    },
    {
        "id": "q028", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Qual mecanismo de destruição celular é empregado pelos linfócitos T citotóxicos (CD8+) ao reconhecerem células alteradas com MHC-I anômalo?",
        "alts": {
            "a": "Englobamento por fagocitose maciça seguido de digestão em vacúolos autofágicos.",
            "b": "Secreção de histamina e heparina para provocar necrose tecidual isquêmica no órgão.",
            "c": "Liberação de perforinas que abrem poros na membrana e granzimas que disparam a apoptose.",
            "d": "Bloqueio mecânico das artérias coronárias com filamentos de actina e miosina.",
            "e": "Síntese de cápsula de colágeno fibrilar isolando a célula do contato com o sangue."
        },
        "gab": "C",
        "res": "Os linfócitos T CD8+ secretam perforinas (que perfuram a membrana celular) e granzimas (proteases que deflagram a cascata de apoptose na célula-alvo)."
    },
    {
        "id": "q029", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Após a ativação antigênica e expansão clonal dos linfócitos B, a maior parte das células-filhas diferencia-se em quais células efetoras?",
        "alts": {
            "a": "Megacariócitos produtores de plaquetas.",
            "b": "Mastócitos secretores de histamina.",
            "c": "Macrófagos alveolares de vida longa.",
            "d": "Plasmócitos que sintetizam e secretam milhares de anticorpos por segundo.",
            "e": "Células endoteliais especializadas na contração vascular."
        },
        "gab": "D",
        "res": "A diferenciação clonal dos linfócitos B gera plasmócitos com retículo rugoso desenvolvido, capazes de secretar milhares de anticorpos específicos por segundo."
    },
    {
        "id": "q030", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Na estrutura molecular em formato de 'Y' dos anticorpos, qual região é responsável pelo reconhecimento específico do antígeno?",
        "alts": {
            "a": "A região constante da cadeia pesada na base do 'Y'.",
            "b": "A ponte dissulfeto central que ancora o anticorpo à albumina.",
            "c": "O segmento intramembranar que ancora a proteína ao retículo liso.",
            "d": "O grupo heme que contém o átomo de ferro bivalente transportador.",
            "e": "A região variável (Fab) situada nas extremidades superiores das hastes."
        },
        "gab": "E",
        "res": "A porção Fab (fragment antigen-binding) é hipermutável e conforma o parátopo tridimensional complementar ao epítopo do antígeno."
    },
    {
        "id": "q031", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Qual classe de imunoglobulina é predominante no plasma sanguíneo e representa o único anticorpo capaz de atravessar a barreira placentária?",
        "alts": {
            "a": "Imunoglobulina E (IgE).",
            "b": "Imunoglobulina G (IgG).",
            "c": "Imunoglobulina M (IgM).",
            "d": "Imunoglobulina A (IgA).",
            "e": "Imunoglobulina D (IgD)."
        },
        "gab": "B",
        "res": "A IgG corresponde a cerca de 80% dos anticorpos circulantes, medeia a resposta secundária e atravessa ativamente a placenta conferindo imunidade passiva ao feto."
    },
    {
        "id": "q032", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Em uma infecção aguda primária decorrente do primeiro contato com um patógeno, qual classe de anticorpo pentamérico surge inicialmente no sangue?",
        "alts": {
            "a": "IgA.",
            "b": "IgE.",
            "c": "IgM.",
            "d": "IgG.",
            "e": "IgD."
        },
        "gab": "C",
        "res": "A IgM é um pentâmero macromolecular com 10 sítios de ligação, sendo a primeira classe de imunoglobulina secretada durante a resposta primária aguda."
    },
    {
        "id": "q033", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Qual classe de imunoglobulina fixa-se a receptores de mastócitos e basófilos, mediando reações alérgicas agudas e defesa contra helmintos?",
        "alts": {
            "a": "IgG.",
            "b": "IgM.",
            "c": "IgA.",
            "d": "IgE.",
            "e": "IgD."
        },
        "gab": "D",
        "res": "A IgE liga-se com alta afinidade à membrana de mastócitos e basófilos. Quando antígenos a cruzam, ocorre desgranulação explosiva de histamina."
    },
    {
        "id": "q034", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Por qual razão fisiológica as vacinas conferem imunidade duradoura contra doenças bacterianas e virais?",
        "alts": {
            "a": "Porque injetam anticorpos prontos de alta duração que permanecem circulando no plasma por décadas.",
            "b": "Porque destroem permanentemente os receptores celulares utilizados pelos vírus para entrar no corpo.",
            "c": "Porque transformam o sangue venoso em arterial sem passar pela respiração pulmonar.",
            "d": "Porque paralisam as mitocôndrias celulares impedindo a síntese de proteínas bacterianas.",
            "e": "Porque introduzem antígenos inócuos que estimulam a geração de linfócitos de memória específicos."
        },
        "gab": "E",
        "res": "As vacinas estimulam uma resposta primária artificial segura que culmina na seleção e estocagem de células B e T de memória duradouras."
    },
    {
        "id": "q035", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Em qual situação médica clínica o uso de soro terapêutico heterólogo é obrigatoriamente indicado com prioridade máxima?",
        "alts": {
            "a": "Acidente ofídico por picada de jararaca com risco iminente de morte por envenenamento agudo.",
            "b": "Prevenção anual coletiva contra novas cepas do vírus influenza antes do inverno.",
            "c": "Campanha comunitária de erradicação da poliomielite em crianças menores de cinco anos.",
            "d": "Profilaxia de rotina contra sarampo e rubéola no calendário básico de vacinação infantil.",
            "e": "Controle assintomático de colesterol e triglicerídeos em pacientes sedentários."
        },
        "gab": "A",
        "res": "O soro heterólogo fornece anticorpos prontos específicos de ação imediata para neutralizar toxinas letais em emergências como acidentes ofídicos."
    },
    {
        "id": "q036", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Por que a administração de um soro antiofídico não confere proteção imunológica permanente caso o indivíduo seja picado novamente meses depois?",
        "alts": {
            "a": "Porque os anticorpos do soro transformam-se em antígenos tóxicos após duas semanas.",
            "b": "Porque os linfócitos B do paciente são inativados permanentemente pela presença do soro.",
            "c": "Porque o organismo recebe anticorpos prontos e não produz suas próprias células de memória.",
            "d": "Porque o soro impede a síntese de fibrinogênio e albumina pelos hepatócitos do fígado.",
            "e": "Porque os anticorpos heterólogos alteram o DNA dos macrófagos impedindo a fagocitose."
        },
        "gab": "C",
        "res": "A imunização passiva introduz anticorpos prontos que são gradativamente depurados em semanas, sem que haja ativação clonal de células de memória."
    },
    {
        "id": "q037", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Na pequena circulação (pulmonar), qual vaso sai do coração e qual tipo de sangue ele transporta em direção aos pulmões?",
        "alts": {
            "a": "Veia cava superior transportando sangue arterial hiperoxigenado.",
            "b": "Artéria aorta conduzindo sangue venoso rico em gás carbônico.",
            "c": "Veias pulmonares transportando sangue desoxigenado de alta pressão.",
            "d": "Artéria pulmonar transportando sangue venoso desoxigenado.",
            "e": "Seio coronário conduzindo linfa filtrada pelos linfonodos hilares."
        },
        "gab": "D",
        "res": "A artéria pulmonar sai do ventrículo direito levando sangue desoxigenado (venoso) para sofrer hematose nos alvéolos pulmonares."
    },
    {
        "id": "q038", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "O surgimento de varizes nas veias dos membros inferiores em indivíduos sedentários decorre fundamentalmente de qual alteração vascular?",
        "alts": {
            "a": "Proliferação anômala de células ciliadas no endotélio das arteríolas musculares.",
            "b": "Espasmo arterial contínuo com calcificação da camada elástica da artéria aorta.",
            "c": "Acúmulo maciço de ar atmosférico no interior das vênulas pós-capilares profundas.",
            "d": "Aumento descontrolado da produção de hemoglobina pelos eritrócitos do baço.",
            "e": "Incompetência das válvulas venosas associada ao refluxo e estagnação crônica do sangue."
        },
        "gab": "E",
        "res": "Quando as válvulas venosas perdem a continência, o sangue reflui e acumula-se pela gravidade, aumentando a pressão local e dilatando tortuosamente as veias."
    },
    {
        "id": "q039", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Segundo a Lei de Poiseuille, o que acontece com a resistência vascular ao fluxo sanguíneo em uma arteríola quando seu raio interno é reduzido à metade?",
        "alts": {
            "a": "A resistência vascular periférica aumenta em 16 vezes.",
            "b": "A resistência cai pela metade permitindo maior fluxo tecidual.",
            "c": "A resistência vascular permanece rigorosamente inalterada.",
            "d": "A resistência dobra de valor de maneira linear e direta.",
            "e": "A resistência zera instantaneamente cessando o atrito do fluido."
        },
        "gab": "A",
        "res": "Pela Lei de Poiseuille, a resistência vascular é inversamente proporcional à quarta potência do raio (R proporcional a 1/r^4). Reduzir o raio à metade multiplica a resistência por 2^4 = 16 vezes."
    },
    {
        "id": "q040", "hab": "EM13CNT202", "dif": "intermediario", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Na resposta inflamatória aguda, qual alteração microvascular é diretamente responsável pelo surgimento do edema (inchaço) tecidual local?",
        "alts": {
            "a": "Constrição das artérias coronárias reduzindo a oferta de oxigênio ao cérebro.",
            "b": "Aumento da permeabilidade dos capilares permitindo o extravasamento de plasma e proteínas.",
            "c": "Destruição completa das válvulas venosas pelo complexo de ataque à membrana.",
            "d": "Coagulação disseminada de todo o sangue circulante no interior dos grandes vasos.",
            "e": "Proliferação de pneumócitos tipo I fora dos pulmões no tecido conjuntivo cutâneo."
        },
        "gab": "B",
        "res": "A abertura de fendas interendoteliais mediada por histamina permite a saída de fluido plasmático e proteínas para o interstício, gerando edema inflamatório."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Resoluções com Etapa 1 e Etapa 2
    # =========================================================================
    {
        "id": "q041", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Um paciente dá entrada na emergência com dor precordial irradiada para o braço esquerdo. O diagnóstico confirma infarto agudo do miocárdio por oclusão de coronária. Qual é a sequência fisiopatológica que culmina na necrose isquêmica miocárdica?",
        "alts": {
            "a": "Aumento do refluxo na valva mitral -> colapso dos pulmões -> entrada de ar nas artérias -> parada respiratória.",
            "b": "Dilatação venosa crônica -> falência das válvulas semilunares -> retenção de linfa -> calcificação da aorta.",
            "c": "Fagocitose das hemácias pelo baço -> redução de leucócitos -> alergia endotelial -> hemorragia atrial.",
            "d": "Ruptura de placa aterosclerótica -> agregação plaquetária com fibrina -> oclusão do fluxo coronariano -> falência energética e necrose celular.",
            "e": "Infecção por bactérias anaeróbias -> destruição do nó sinoatrial -> ausência de cálcio -> relaxamento ventricular permanente."
        },
        "gab": "D",
        "res": "A oclusão coronariana aguda desencadeia necrose celular por hipóxia tecidual.\n- **Etapa 1:** A ruptura da capa fibrosa de uma placa aterosclerótica expõe colágeno e fator tecidual, disparando agregação de plaquetas e coagulação com formação de trombo de fibrina que bloqueia o lúmen coronariano.\n- **Etapa 2:** Sem oxigênio, as células miocárdicas esgotam seus estoques de ATP, acumulam ácido lático por glicólise anaeróbia e sofrem necrose isquêmica irreversível."
    },
    {
        "id": "q042", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Uma mulher Rh- dá à luz seu primeiro filho Rh+ sem complicações. Para prevenir a eritroblastose fetal em uma gestação futura, qual conduta médica profilática deve ser adotada nas primeiras 72 horas pós-parto e por qual mecanismo fisiológico?",
        "alts": {
            "a": "Administrar vacina com antígenos Rh atenuados para estimular a produção de anticorpos maternos protetores.",
            "b": "Realizar transfusão total de sangue na mãe substituindo suas hemácias por sangue tipo O positivo.",
            "c": "Injetar fatores de coagulação recombinantes para impedir a passagem de hemácias pelos capilares renais.",
            "d": "Prescrever antibióticos bactericidas de amplo espectro para eliminar patógenos da placenta materna.",
            "e": "Administrar soro com imunoglobulina anti-Rh para destruir hemácias fetais residuais antes da sensibilização materna."
        },
        "gab": "E",
        "res": "A profilaxia com imunoglobulina anti-D neutraliza as hemácias fetais antes da resposta adaptativa materna.\n- **Etapa 1:** No parto, o contato com o sangue fetal Rh+ expõe a mãe Rh- ao antígeno D, o que deflagraria uma resposta imune primária com formação de linfócitos de memória produtores de IgG anti-Rh.\n- **Etapa 2:** A aplicação precoce de anticorpos prontos anti-Rh (imunização passiva) liga-se e elimina as hemácias fetais da circulação materna antes que o sistema imune da mãe as reconheça, prevenindo a sensibilização."
    },
    {
        "id": "q043", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Um trabalhador vacinado há 8 anos com o esquema completo da vacina antitetânica fere o pé em metal enferrujado. No posto de saúde, recebe uma dose de reforço da vacina (toxoide). Qual resposta imunológica ocorre e por que o soro antitetânico não foi necessário?",
        "alts": {
            "a": "A dose de reforço aciona células de memória gerando rápida elevação de anticorpos IgG protetores, dispensando o soro.",
            "b": "O reforço vacinal destrói as bactérias anaerobicamente por ação de enzimas digestivas presentes no toxoide.",
            "c": "O paciente não precisaria de nenhum cuidado, pois a vacina aplicada há 8 anos mantém os mesmos anticorpos ativos no sangue.",
            "d": "A vacina estimula os mastócitos a liberarem perforinas nos pulmões, neutralizando a toxina antes de sua absorção.",
            "e": "O organismo utiliza os antígenos da vacina como nutrientes proteicos para reparar o tecido conjuntivo lesado."
        },
        "gab": "A",
        "res": "A resposta secundária anamnéstica produz anticorpos protetores com extrema rapidez.\n- **Etapa 1:** Como o indivíduo já possuía linfócitos B e T de memória originados da vacinação básica anterior, a reintrodução do antígeno estimula uma resposta imune secundária rápida.\n- **Etapa 2:** Em apenas 24 a 48 horas, a concentração de anticorpos neutralizantes IgG eleva-se exponencialmente a níveis protetores, neutralizando a tetanospasmina sem necessidade de soro heterólogo."
    },
    {
        "id": "q044", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "No traçado do eletrocardiograma (ECG), um paciente com isquemia transmural aguda apresenta supradesnivelamento do segmento ST. Qual é a causa biofísica e celular dessa anomalia no registro elétrico corporal?",
        "alts": {
            "a": "Aumento do fluxo de oxigênio pelo nó atrioventricular que antecipa a repolarização dos átrios.",
            "b": "Falência energética celular que despolariza o tecido isquêmico, gerando uma corrente de lesão vetorial contínua.",
            "c": "Bloqueio completo dos canais de sódio nas hemácias circulantes que reduz a viscosidade sanguínea.",
            "d": "Fechamento retardado da valva mitral que gera refluxo de íons potássio para a veia cava superior.",
            "e": "Contração excessiva dos músculos intercostais que altera a condutividade elétrica das costelas torácicas."
        },
        "gab": "B",
        "res": "A isquemia gera correntes elétricas de lesão detectáveis nos eletrodos de superfície.\n- **Etapa 1:** A falta de oxigênio inibe a fosforilação oxidativa e compromete a bomba de Na+/K+-ATPase no miocárdio isquêmico, deixando as células parcialmente despolarizadas mesmo durante a fase de repouso elétrico.\n- **Etapa 2:** O gradiente de voltagem entre a área lesada e o miocárdio sadio cria um dipolo elétrico contínuo (corrente de lesão) que desvia a linha de base elétrica, manifestando-se no traçado como supradesnivelamento do segmento ST."
    },
    {
        "id": "q045", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "A hemofilia A é um distúrbio genético hemorrágico recessivo ligado ao cromossomo X causado por mutação no gene do Fator VIII da coagulação. Qual etapa da hemostasia é prejudicada e qual é a repercussão clínica nos pacientes?",
        "alts": {
            "a": "Incapacidade de vasoconstrição arteriolar inicial, provocando perda imediata de pressão arterial sistêmica.",
            "b": "Destruição prematura de todas as plaquetas nos capilares hepáticos por falta de vitamina K solúvel.",
            "c": "Comprometimento da via por contato com colágeno da cascata de coagulação, impedindo a consolidação estável da rede de fibrina.",
            "d": "Ausência de síntese de albumina pelo fígado, gerando extravasamento generalizado de plasma nos pulmões.",
            "e": "Inibição irreversível do nó sinoatrial, desacelerando os batimentos cardíacos para menos de 20 por minuto."
        },
        "gab": "C",
        "res": "O Fator VIII atua na amplificação da cascata de coagulação para a geração de trombina.\n- **Etapa 1:** O Fator VIII ativado integra o complexo ativador do Fator X na via plasmática de contato com colágeno; sua ausência funcional retarda drasticamente a conversão de protrombina em trombina.\n- **Etapa 2:** Sem trombina suficiente, o fibrinogênio não é convertido eficientemente em malha de fibrina, inviabilizando a consolidação do coágulo secundário e predispondo a hemorragias articulares graves (hemartroses)."
    },
    {
        "id": "q046", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Em pacientes com cirrose hepática descompensada, a capacidade de síntese proteica do fígado diminui acentuadamente. De que maneira a hipoalbuminemia decorrente altera o equilíbrio das forças de Starling nos capilares, gerando edemas e ascite?",
        "alts": {
            "a": "Eleva a pressão hidrostática capilar em três vezes impedindo a filtração de linfa para os rins.",
            "b": "Aumenta a viscosidade sanguínea acelerando o fluxo pelos capilares glomerulares e atriais.",
            "c": "Bloqueia a ação dos linfócitos T citotóxicos contra os vasos linfáticos do mediastino torácico.",
            "d": "Provoca o fechamento das arteríolas periféricas retendo todo o sangue no ventrículo esquerdo.",
            "e": "Reduz a pressão oncótica do plasma, diminuindo a reabsorção de água e retendo líquido no interstício."
        },
        "gab": "E",
        "res": "A albumina é o principal determinante da pressão oncótica intravascular.\n- **Etapa 1:** A diminuição crônica da albumina sérica reduz a pressão coloidosmótica do plasma, que é a força de atração responsável por puxar a água do interstício de volta para o interior do capilar.\n- **Etapa 2:** Com a pressão oncótica capilar reduzida em relação à pressão hidrostática, o volume de fluido filtrado supera largamente a capacidade de reabsorção e drenagem linfática, acumulando líquido nos tecidos (edema e ascite)."
    },
    {
        "id": "q047", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "A técnica de produção de anticorpos monoclonais desenvolvida por Köhler e Milstein fundamenta-se na criação de hibridomas. Quais tipos celulares são fundidos para formar essa linhagem híbrida e quais atributos complementares cada um fornece?",
        "alts": {
            "a": "Linfócito B produtor de anticorpo específico (especificidade) fundido a célula tumoral de mieloma (imortalidade).",
            "b": "Macrófago ativado de mamífero fundido a hemácia anucleada madura para acelerar o transporte de oxigênio.",
            "c": "Célula Natural Killer humana fundida a fibroblasto cutâneo para produzir colágeno resistente a vírus.",
            "d": "Neutrófilo fagocitário fundido a mastócito perivascular para aumentar a secreção de histamina no plasma.",
            "e": "Linfócito T citotóxico CD8+ fundido a hepatócito para metabolizar toxinas bacterianas no duodeno."
        },
        "gab": "A",
        "res": "Os hibridomas combinam a clonalidade do linfócito B com a divisão perpétua do mieloma.\n- **Etapa 1:** Os linfócitos B isolados de um animal imunizado fornecem a informação genética para produzir anticorpos homogêneos contra um único epítopo antigênico específico.\n- **Etapa 2:** As células de mieloma (câncer de plasmócitos) conferem a capacidade de divisão celular ilimitada in vitro, permitindo a propagação contínua da linhagem híbrida (hibridoma) em biorreatores industriais."
    },
    {
        "id": "q048", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "No choque anafilático decorrente de picada de vespa em indivíduo sensibilizado, ocorre desgranulação sistêmica maciça de mastócitos e basófilos. Qual é o mecanismo de ativação dessas células e por que ocorre queda drástica da pressão arterial sistêmica?",
        "alts": {
            "a": "A ativação direta de receptores de albumina nos capilares pulmonares que destrói a parede alveolar.",
            "b": "A ligação do alérgeno a moléculas de IgE ancoradas em mastócitos, liberando histamina que causa vasodilatação severa.",
            "c": "A inibição da secreção de adrenalina pelas adrenais que bloqueia o transporte de oxigênio pela hemoglobina.",
            "d": "A perda aguda de cálcio plasmático por filtração glomerular que paralisa o músculo liso gastrointestinal.",
            "e": "O aumento repentino da pressão oncótica do plasma que suga toda a linfa para o interior das grandes artérias."
        },
        "gab": "B",
        "res": "A anafilaxia é uma reação de hipersensibilidade mediada por IgE com vasodilatação sistêmica.\n- **Etapa 1:** Moléculas do veneno ligam-se e cruzam anticorpos IgE previamente fixados aos receptores Fc de mastócitos e basófilos sensibilizados, deflagrando exocitose imediata de seus grânulos.\n- **Etapa 2:** A liberação maciça de histamina e mediadores na circulação promove vasodilatação arteriolar sistêmica generalizada e extravasamento plasmático, reduzindo drasticamente a resistência periférica e gerando choque hipotensivo."
    },
    {
        "id": "q049", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "O vírus da imunodeficiência humana (HIV) infecta e destrói progressivamente os linfócitos T CD4+. Por qual razão a depleção crônica dessas células desmantela concomitantemente a imunidade humoral e a imunidade celular do hospedeiro?",
        "alts": {
            "a": "Porque os linfócitos T CD4+ produzem todas as hemácias e plaquetas circulantes na medula óssea.",
            "b": "Porque sem linfócitos T CD4+ os mastócitos não conseguem secretar heparina para evitar a coagulação do sangue.",
            "c": "Porque os linfócitos T CD4+ fornecem os sinais de citocinas vitais para ativar linfócitos B e linfócitos T CD8+.",
            "d": "Porque os linfócitos T CD4+ formam a barreira mecânica que reveste o endotélio de todos os vasos cerebrais.",
            "e": "Porque a falta dessas células impede os macrófagos de digerirem glicose por meio da respiração aeróbica."
        },
        "gab": "C",
        "res": "O linfócito T CD4+ é o elo coordenador central de ativação para ambas as vias adaptativas.\n- **Etapa 1:** Os linfócitos B requerem auxílio de citocinas (como IL-4 e IL-21) secretadas pelos linfócitos T CD4+ para realizarem troca de classe de imunoglobulinas e gerarem plasmócitos de alta afinidade.\n- **Etapa 2:** Os linfócitos T citotóxicos (CD8+) e os macrófagos também dependem de citocinas (como IL-2 e interferon-gama) dos T CD4+ para expansão clonal e eficácia microbicida, colapsando a resposta imune global na AIDS."
    },
    {
        "id": "q050", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "O sistema complemento plasmático culmina na formação do Complexo de Ataque à Membrana (MAC). De que maneira essa estrutura multiproteica tubular atua biofisicamente para provocar a lise de bactérias invasoras?",
        "alts": {
            "a": "Desidrata o citoplasma bacteriano por absorção ativa de glicose através de canais iônicos.",
            "b": "Bloqueia a síntese de proteínas ribossômicas ligando-se irreversivelmente ao RNA transportador bacteriano.",
            "c": "Gera pulsos de radiação ultravioleta que quebram as pontes de hidrogênio da parede de peptideoglicano.",
            "d": "Insere-se na membrana lipídica abrindo um poro que promove influxo maciço de água e íons por lise osmótica.",
            "e": "Converte os lipídios da membrana bacteriana em colesterol sólido que impede a reprodução celular."
        },
        "gab": "D",
        "res": "O complexo MAC perfura a membrana externa dos patógenos gerando desequilíbrio osmótico.\n- **Etapa 1:** As proteínas C5b, C6, C7, C8 e múltiplos monômeros de C9 polimerizam-se espontaneamente na bicamada fosfolipídica do microrganismo, montando um anel tubular transmembranar estanque.\n- **Etapa 2:** Esse poro aquoso de grande calibre anula a barreira seletiva de permeabilidade, provocando influxo osmótico maciço de água e íons sódio que culmina na lise hidrópica e morte celular da bactéria."
    },
    {
        "id": "q051", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Durante uma corrida intensa, o débito cardíaco de um atleta quadruplica e o fluxo sanguíneo é redistribuído aos músculos em atividade. Quais mecanismos autonômicos e locais integrados viabilizam esse ajuste fisiológico?",
        "alts": {
            "a": "Estímulo simpático elevando a frequência cardíaca associado à vasodilatação local mediada por metabólitos musculares.",
            "b": "Ativação do nervo vago desacelerando o miocárdio associada à vasoconstrição total de todos os leitos vasculares.",
            "c": "Abertura permanente das valvas atrioventriculares associada à diminuição da taxa de filtração renal.",
            "d": "Secreção gástrica aumentada de ácido clorídrico associada à dilatação seletiva das artérias mesentéricas.",
            "e": "Paralisação das contrações do diafragma para economizar energia metabólica e aumentar a pressão venosa."
        },
        "gab": "A",
        "res": "A regulação hemodinâmica no esforço combina controle neural central e autorregulação metabólica tecidual.\n- **Etapa 1:** A estimulação simpática cardíaca aumenta a frequência (cronotropismo) e a força contrátil (inotropismo), quadruplicando o débito cardíaco, enquanto promove vasoconstrição simpática nas vísceras abdominais e rins.\n- **Etapa 2:** Nos músculos esqueléticos ativos, o acúmulo local de metabólitos vasodilatadores (adenosina, íons H+, potássio, lactato e CO2) supera a vasoconstrição simpática (hiperemia ativa), dilatando as arteríolas musculares e direcionando até 85% do débito para a musculatura."
    },
    {
        "id": "q052", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "O colostro e o leite materno transferem imunidade passiva natural para proteger o trato gastrointestinal do recém-nascido. Qual anticorpo medeia essa defesa e por qual razão ele resiste à degradação pelas proteases digestivas neonatais?",
        "alts": {
            "a": "A IgM pentamérica, por apresentar dez sítios de ligação que desativam quimicamente todas as enzimas proteolíticas.",
            "b": "A IgA secretora dimérica, cuja peça secretora protege a molécula contra a proteólise enzimática no lúmen intestinal.",
            "c": "A IgE ancorada a mastócitos do leite que induz reações inflamatórias de defesa na mucosa gástrica do bebê.",
            "d": "A IgG monomérica que se funde aos enterócitos intestinais transformando-os em células produtoras de mielina.",
            "e": "A albumina modificada que atua como barreira física rígida na luz do estômago impedindo a passagem de vírus."
        },
        "gab": "B",
        "res": "A IgA secretora é adaptada biofisicamente para atuar em secreções exócrinas mucosas hostis.\n- **Etapa 1:** A IgA é produzida por plasmócitos nas glândulas mamárias como um dímero unido por uma cadeia J peptídica.\n- **Etapa 2:** Ao ser transportada pelo epitélio glandular, a molécula incorpora o componente secretor glicoproteico, que confere estabilidade estrutural e proteção contra a degradação proteolítica pelo suco gástrico e enzimas intestinais do lactente."
    },
    {
        "id": "q053", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Um paciente desenvolve estenose grave (estreitamento patológico) da valva atrioventricular mitral. Quais alterações hemodinâmicas de pressão retrógradas e anterógradas ocorrem no coração e na circulação pulmonar?",
        "alts": {
            "a": "Hipotensão no átrio esquerdo associada a dilatação imediata do ventrículo esquerdo e da artéria aorta.",
            "b": "Fechamento precoce da valva tricúspide com elevação seletiva da pressão arterial sistêmica para 200 mmHg.",
            "c": "Aumento de pressão no átrio esquerdo transmitida às veias e capilares pulmonares, gerando risco de congestão pulmonar.",
            "d": "Refluxo de sangue arterial para as veias cavas superior e inferior com destruição do pericárdio fibroso.",
            "e": "Diminuição da resistência vascular periférica provocando colapso das artérias coronárias e isquemia gástrica."
        },
        "gab": "C",
        "res": "A estenose mitral dificulta a ejeção atrial e transmite pressão hidrostática retrógrada aos pulmões.\n- **Etapa 1:** A resistência ao fluxo transmitida pelo orifício estenosado da valva mitral impede o esvaziamento normal do átrio esquerdo durante a diástole ventricular, elevando a pressão e provocando dilatação dessa câmara.\n- **Etapa 2:** Esse aumento tensional transmite-se retrogradamente para as veias e capilares pulmonares; quando a pressão capilar pulmonar supera a pressão oncótica plasmática, ocorre extravasamento de fluido para o interstício e alvéolos (congestão e edema pulmonar)."
    },
    {
        "id": "q054", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "O ativador de plasminogênio tecidual recombinante (tPA) é administrado no tratamento trombolítico de emergência do acidente vascular cerebral isquêmico agudo. Qual é a reação bioquímica catalisada pelo tPA e como ela desobstrui o vaso sanguíneo?",
        "alts": {
            "a": "Cliva o fibrinogênio plasmático em monômeros de albumina solúvel reduzindo a osmolaridade do trombo.",
            "b": "Neutraliza as plaquetas circulantes por inibição direta da síntese de colágeno pelo endotélio lesado.",
            "c": "Bloqueia a liberação de cálcio e vitamina K pelos hepatócitos impedindo a contração do miocárdio.",
            "d": "Converte plasminogênio inativo em plasmina ativa, enzima proteolítica que digere a malha de fibrina do trombo.",
            "e": "Promove vasoconstrição das artérias carótidas para reduzir a pressão arterial no interior do crânio."
        },
        "gab": "D",
        "res": "O tPA atua como um potente fibrinolítico enzimático na lise de coágulos intravasculares.\n- **Etapa 1:** O tPA liga-se seletivamente ao plasminogênio retido no trombo e catalisa sua clivagem proteolítica, convertendo-o na serina-protease ativa denominada plasmina.\n- **Etapa 2:** A plasmina hidrolisa as ligações peptídicas da rede de fibrina insolúvel que sustenta o coágulo, fragmentando-o em produtos solúveis de degradação da fibrina e restaurando a perfusão arterial tecidual."
    },
    {
        "id": "q055", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "A Revolta da Vacina (Rio de Janeiro, 1904) expressou tensões sociopolíticas diante da imposição da vacinação contra a varíola liderada por Oswaldo Cruz. Sob a ótica da imunologia contemporânea, qual é o princípio que justifica a vacinação coletiva em massa?",
        "alts": {
            "a": "A esterilização de patógenos por anticorpos monoclonais distribuídos na rede pública de água encanada.",
            "b": "O fortalecimento mecânico da derme humana para impedir a penetração de toxinas ambientais transportadas pelo vento.",
            "c": "A substituição completa da medula óssea dos indivíduos infectados por tecidos purificados de animais heterólogos.",
            "d": "A redução do número de hemácias circulantes para evitar a inflamação dos alvéolos pulmonares durante epidemias.",
            "e": "A geração de imunidade coletiva (de rebanho), que interrompe a cadeia de transmissão do patógeno e protege indivíduos vulneráveis."
        },
        "gab": "E",
        "res": "A vacinação ampla reduz o contingente de hospedeiros suscetíveis na comunidade.\n- **Etapa 1:** A imunização individual gera memória imunológica ativa duradoura, reduzindo drasticamente a carga viral e a replicação do patógeno em pessoas infectadas.\n- **Etapa 2:** Ao atingir uma cobertura vacinal elevada na população, a probabilidade de um indivíduo doente encontrar outro suscetível diminui exponencialmente, interrompendo a circulação comunitária e conferindo proteção indireta a indivíduos que não podem ser vacinados (imunidade de rebanho)."
    },
    {
        "id": "q056", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Durante a fase de contração isovolumétrica da sístole ventricular no ciclo cardíaco, qual é a configuração mecânica das quatro valvas do coração e o que ocorre com a pressão intraventricular?",
        "alts": {
            "a": "As valvas semilunares abrem-se enquanto as atrioventriculares permanecem abertas sob pressão constante.",
            "b": "As quatro valvas cardíacas encontram-se fechadas e a pressão intraventricular eleva-se abruptamente.",
            "c": "As valvas mitral e tricúspide abrem-se para receber sangue enquanto as semilunares se fecham sob baixa pressão.",
            "d": "Todas as valvas cardíacas encontram-se abertas permitindo a mistura de sangue venoso e arterial no miocárdio.",
            "e": "As valvas semilunares fecham-se provocando queda rápida da pressão ventricular até zero milímetros de mercúrio."
        },
        "gab": "B",
        "res": "Na contração isovolumétrica, todas as valvas estão fechadas e a pressão sobe vertiginosamente.\n- **Etapa 1:** No início da sístole, a pressão nos ventrículos supera a dos átrios, fechando imediatamente as valvas atrioventriculares (mitral e tricúspide); como a pressão ainda não superou a diastólica da aorta e artéria pulmonar, as semilunares continuam fechadas.\n- **Etapa 2:** O miocárdio ventricular contrai-se contra uma cavidade fechada com volume de sangue constante, elevando exponencialmente a pressão interna até que ela supere a pressão das artérias e force a abertura das semilunares."
    },
    {
        "id": "q057", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Em um paciente com choque hipovolêmico agudo por perda de 1,5 litro de sangue em politraumatismo, quais respostas reflexas compensatórias integradas imediatas são disparadas para manter a perfusão de coração e cérebro?",
        "alts": {
            "a": "Estimulação do nervo vago para induzir bradicardia profunda e vasodilatação da rede capilar cutânea.",
            "b": "Relaxamento dos esfíncteres pré-capilares mesentéricos para estocar nutrientes energéticos nas vísceras.",
            "c": "Descarga simpática disparada por barorreceptores, induzindo taquicardia e vasoconstrição periférica seletiva.",
            "d": "Aumento imediato da excreção de sódio e água pelos rins para reduzir a viscosidade do plasma restante.",
            "e": "Paralisação das contrações do músculo diafragma para diminuir a pressão dentro da caixa torácica."
        },
        "gab": "C",
        "res": "O reflexo barorreceptor responde à hipotensão disparando o sistema simpático e preservando órgãos nobres.\n- **Etapa 1:** A queda súbita da pressão arterial arterial desativa os barorreceptores carotídeos e aórticos, desencadeando no bulbo uma resposta simpática maciça com liberação de noradrenalina e adrenalina.\n- **Etapa 2:** O estímulo adrenérgico promove taquicardia, aumento da contratilidade cardíaca e intensa vasoconstrição arteriolar periférica nos leitos cutâneo, renal e esplâncnico, desviando o fluxo sanguíneo prioritário para a circulação cerebral e coronariana."
    },
    {
        "id": "q058", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Células tumorais e células com infecção viral crônica frequentemente silenciam a expressão de moléculas de MHC de classe I para escapar dos linfócitos T CD8+. De que modo as células Natural Killer (NK) contornam essa estratégia de camuflagem?",
        "alts": {
            "a": "Injetam anticorpos IgM sintetizados previamente por neutrófilos no interior do citoplasma celular invasor.",
            "b": "Fagocitam a célula neoplásica e a degradam por ação de enzimas digestivas em vacúolos de colágeno.",
            "c": "Estimulam os plasmócitos a sintetizarem histamina e heparina para liquefazer a membrana da célula-alvo.",
            "d": "Detectam a perda de sinais inibitórios gerados pelo MHC-I sadio e liberam perforinas e granzimas indutoras de apoptose.",
            "e": "Sintetizam moléculas de MHC-II na parede da célula tumoral para atrair eosinófilos e basófilos circulantes."
        },
        "gab": "D",
        "res": "A teoria da perda do próprio (missing-self) explica o reconhecimento antitumoral pelas células NK.\n- **Etapa 1:** As células NK possuem receptores inibitórios de superfície que reconhecem as moléculas normais de MHC-I presentes em células sadias próprias, impedindo o ataque citotóxico.\n- **Etapa 2:** Quando a célula anômala suprime a expressão de MHC-I para escapar dos linfócitos T CD8+, o sinal inibitório é perdido; os receptores ativadores da célula NK prevalecem, deflagrando exocitose de grânulos com perforinas e granzimas que disparam a morte por apoptose."
    },
    {
        "id": "q059", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Na hemostasia primária, a adesão inicial das plaquetas ao colágeno subendotelial exposto desencadeia sua ativação morfológica e secreção granular. Qual é o papel biológico desempenhado pelo Tromboxano A2 (TXA2) e pelo ADP nesse estágio?",
        "alts": {
            "a": "Inibir a cascata de coagulação para evitar a formação indesejada de coágulos na circulação cerebral.",
            "b": "Fagocitar glóbulos vermelhos danificados no foco da lesão para liberar ferro e transferrina no tecido.",
            "c": "Sintetizar fibrinogênio solúvel diretamente a partir de lipídios de membrana dos capilares rompidos.",
            "d": "Destruir a membrana basal das células endoteliais vizinhas para alargar o vaso lesado.",
            "e": "Promover vasoconstrição local e recrutar ativamente novas plaquetas circulantes para formar o tampão hemostático."
        },
        "gab": "E",
        "res": "O ADP e o tromboxano A2 amplificam cooperativamente o recrutamento e agregação plaquetária.\n- **Etapa 1:** As plaquetas ativadas aderidas ao colágeno vascular sintetizam e secretam tromboxano A2 (via ciclooxigenase) e desgranulam ADP de seus grânulos densos.\n- **Etapa 2:** O TXA2 induz vasoconstrição arteriolar local reflexa diminuindo a perda hemorrágica, enquanto o ADP e o TXA2 ligam-se a receptores purinérgicos de plaquetas livres adjacentes, alterando sua conformação e ativando integrinas que agregam massivamente milhares de plaquetas no tampão primário."
    },
    {
        "id": "q060", "hab": "EM13CNT202", "dif": "dificil", "obj": "fisiologia-humana-circulacao-imunidade",
        "enunciado": "Em exames laboratoriais sorológicos de triagem diagnóstica para doenças infecciosas (como toxoplasmose ou rubéola), por que a presença isolada de títulos elevados de IgM aponta infecção aguda recente, enquanto a presença isolada de IgG indica imunidade pregressa?",
        "alts": {
            "a": "Porque a IgM é produzida precocemente na resposta primária e decai em semanas, enquanto a IgG consolida a memória duradoura.",
            "b": "Porque a IgG é sintetizada exclusivamente por macrófagos inatos, enquanto a IgM é secretada por células tumorais.",
            "c": "Porque a IgM é um anticorpo de transporte que nunca se liga a antígenos virais ou bacterianos específicos.",
            "d": "Porque a IgG é degradada pelo suco gástrico nos rins, enquanto a IgM se acumula permanentemente no baço.",
            "e": "Porque a IgM só aparece no sangue de indivíduos que receberam soro terapêutico heterólogo produzido em equinos."
        },
        "gab": "A",
        "res": "A cinética diferencial das classes de imunoglobulinas diferencia infecção aguda de imunidade consolidada.\n- **Etapa 1:** No contato inicial com o antígeno, os plasmócitos imaturos secretam primariamente a imunoglobulina IgM; seus níveis séricos atingem o pico em cerca de 1 a 2 semanas e decaem rapidamente conforme o patógeno é depurado.\n- **Etapa 2:** A estimulação contínua por linfócitos T CD4+ induz a recombinação somática de troca de classe para IgG; a produção de IgG é sustentada por plasmócitos longevos e células de memória, permanecendo detectável por anos ou décadas como marcador sorológico de imunidade adquirida."
    }
]

def gerar_markdown():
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
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Fisiologia Humana III — Sistema Circulatório, Hemodinâmica e Imunobiologia\n")

    linhas.append("## Nível Básico (Questões 1-20)\n")
    for idx, q in enumerate(QUESTOES[:20], 1):
        tag_id = f"q{idx:02d}"
        linhas.append(f"<!-- id: {tag_id} | tipo: multipla-escolha | habilidade: {q['hab']} | dificuldade: {q['dif']} | objeto: {q['obj']} -->")
        linhas.append(f"### Questão {idx}\n")
        linhas.append(f"{q['enunciado']}\n")
        for let in ['a', 'b', 'c', 'd', 'e']:
            linhas.append(f"{let}) {q['alts'][let]}")
        linhas.append(f"\n**Gabarito:** {q['gab']}")
        linhas.append(f"**Resolução:** {q['res']}\n")

    linhas.append("## Nível Intermediário (Questões 21-40)\n")
    for idx, q in enumerate(QUESTOES[20:40], 21):
        tag_id = f"q{idx:02d}"
        linhas.append(f"<!-- id: {tag_id} | tipo: multipla-escolha | habilidade: {q['hab']} | dificuldade: {q['dif']} | objeto: {q['obj']} -->")
        linhas.append(f"### Questão {idx}\n")
        linhas.append(f"{q['enunciado']}\n")
        for let in ['a', 'b', 'c', 'd', 'e']:
            linhas.append(f"{let}) {q['alts'][let]}")
        linhas.append(f"\n**Gabarito:** {q['gab']}")
        linhas.append(f"**Resolução:** {q['res']}\n")

    linhas.append("## Nível Difícil (Questões 41-60)\n")
    for idx, q in enumerate(QUESTOES[40:60], 41):
        tag_id = f"q{idx:02d}"
        linhas.append(f"<!-- id: {tag_id} | tipo: multipla-escolha | habilidade: {q['hab']} | dificuldade: {q['dif']} | objeto: {q['obj']} -->")
        linhas.append(f"### Questão {idx}\n")
        linhas.append(f"{q['enunciado']}\n")
        for let in ['a', 'b', 'c', 'd', 'e']:
            linhas.append(f"{let}) {q['alts'][let]}")
        linhas.append(f"\n**Gabarito:** {q['gab']}")
        linhas.append(f"**Resolução Detalhada:**\n{q['res']}\n")

    linhas.append("## Referências\n")
    linhas.append("1. ABBAS, Abul K.; LICHTMAN, Andrew H.; PILLAI, Shiv. *Imunologia Celular e Molecular*. 9. ed. Rio de Janeiro: Elsevier, 2019.")
    linhas.append("2. AIRES, Margarida de Mello. *Fisiologia*. 5. ed. Rio de Janeiro: Guanabara Koogan, 2018.")
    linhas.append("3. BERNE, Robert M.; LEVY, Matthew N.; KOEPPEN, Bruce M.; STANTON, Bruce A. *Fisiologia*. 6. ed. Rio de Janeiro: Elsevier, 2009.")
    linhas.append("4. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("5. GUYTON, Arthur C.; HALL, John E. *Tratado de Fisiologia Médica*. 13. ed. Rio de Janeiro: Elsevier, 2017.")
    linhas.append("6. SILVERTHORN, Dee Unglaub. *Fisiologia Humana: uma abordagem integrada*. 7. ed. Porto Alegre: Artmed, 2017.")

    conteudo = "\n".join(linhas)

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"[OK] Rascunho temporário gerado em: {TEMP_DRAFT}")

def validar():
    print(f"[INFO] Executando validador_educamob.py...")
    validador = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\validador_educamob.py"
    cmd = [sys.executable, validador, TEMP_DRAFT, DESTINO]
    resultado = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(resultado.stdout)
    if resultado.stderr:
        print("[STDERR]", resultado.stderr)
    if resultado.returncode == 0:
        print("[SUCESSO] Capítulo 38 homologado com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {resultado.returncode}")
        sys.exit(resultado.returncode)

if __name__ == "__main__":
    gerar_markdown()
    validar()

# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Biologia Ensino Médio
Capítulo 39: Fisiologia Humana IV: Sistema Excretor, Arquitetura do Néfron, Fisiologia da Formação da Urina e Regulação Neuroendócrina da Osmorregulação
"""

import os
import sys
import subprocess

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

DESTINO = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\biologia\cap-39-fisiologia-humana-excrecao-osmorregulacao\ebooks\em-bio-c39-obj1-fisiologia-humana-excrecao-osmorregulacao-exercicios.md"
TEMP_DRAFT = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_bio_em_c39.md"

QUESTOES = [
    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20)
    # =========================================================================
    {
        "enunciado": "Qual é a principal excreta nitrogenada solúvel eliminada pelos rins humanos, resultante da desaminação hepática de aminoácidos?",
        "alts": {
            "a": "Ureia.",
            "b": "Ácido clorídrico.",
            "c": "Bicarbonato de sódio.",
            "d": "Amônia anidra pura.",
            "e": "Glicose anidra."
        },
        "gab": "A",
        "res": "A principal excreta nitrogenada humana é a ureia, sintetizada no fígado a partir de amônia e gás carbônico no ciclo da ureia."
    },
    {
        "enunciado": "Em qual região anatômica do rim localizam-se os corpúsculos renais e a maior parte dos túbulos contorcidos dos néfrons?",
        "alts": {
            "a": "Na pelve renal.",
            "b": "No córtex renal.",
            "c": "Na medula renal interna.",
            "d": "Nos cálices menores.",
            "e": "No ureter distal."
        },
        "gab": "B",
        "res": "O córtex renal é a camada externa que abriga a imensa maioria dos corpúsculos renais (glomérulos) e túbulos contorcidos proximais e distais."
    },
    {
        "enunciado": "Como se denomina a unidade morfofuncional microscópica dos rins responsável pelo processamento do plasma e formação da urina?",
        "alts": {
            "a": "Neurônio motor.",
            "b": "Enterócito absortivo.",
            "c": "Néfron.",
            "d": "Hepatócito glandular.",
            "e": "Alvéolo pulmonar."
        },
        "gab": "C",
        "res": "Cada rim humano possui cerca de 1 milhão de néfrons, estruturas tubulares microscópicas responsáveis pela formação da urina."
    },
    {
        "enunciado": "O novelo microscópico de capilares sanguíneos situado no interior da cápsula de Bowman onde ocorre a filtração inicial é denominado:",
        "alts": {
            "a": "Vasa recta.",
            "b": "Alça néfrica.",
            "c": "Ducto de Bellini.",
            "d": "Glomérulo renal.",
            "e": "Mácula densa."
        },
        "gab": "D",
        "res": "O glomérulo de Malpighi é a rede anastomosada de capilares fenestrados de alta pressão onde ocorre a ultrafiltração do plasma."
    },
    {
        "enunciado": "Quais células epiteliais especializadas envolvem os capilares glomerulares com seus prolongamentos em forma de pés (pedicelos)?",
        "alts": {
            "a": "Condrócitos maduros.",
            "b": "Pneumócitos tipo I.",
            "c": "Osteoclastos móveis.",
            "d": "Enterócitos ciliados.",
            "e": "Podócitos."
        },
        "gab": "E",
        "res": "Os podócitos formam o folheto visceral da cápsula de Bowman e criam fendas de filtração nanométricas com cargas elétricas negativas."
    },
    {
        "enunciado": "Em qual segmento do néfron ocorre a reabsorção obrigatória de 100% da glicose e dos aminoácidos filtrados em indivíduos sadios?",
        "alts": {
            "a": "No ducto coletor.",
            "b": "No túbulo contorcido proximal.",
            "c": "No ramo ascendente da alça.",
            "d": "Na papila renal medular.",
            "e": "No cálice menor proximal."
        },
        "gab": "B",
        "res": "O túbulo contorcido proximal (TCP) possui borda em escova e transportadores SGLT-2 que resgatam 100% da glicose e dos aminoácidos."
    },
    {
        "enunciado": "Qual ramo da Alça de Henle é altamente permeável à água por osmose, mas praticamente impermeável à passagem de cloreto de sódio?",
        "alts": {
            "a": "Ramo ascendente espesso.",
            "b": "Túbulo contorcido distal.",
            "c": "Ramo descendente delgado.",
            "d": "Ducto papilar medular.",
            "e": "Ramo ascendente delgado."
        },
        "gab": "C",
        "res": "O ramo descendente delgado da alça de Henle é altamente permeável à água (rica em aquaporinas), mas impermeável a solutos (NaCl)."
    },
    {
        "enunciado": "Qual ramo da Alça de Henle é completamente impermeável à água e transporta ativamente íons sódio e cloreto para o interstício medular?",
        "alts": {
            "a": "Cápsula de Bowman.",
            "b": "Ramo descendente delgado.",
            "c": "Túbulo contorcido proximal.",
            "d": "Ramo ascendente espesso.",
            "e": "Gânglio renal hilar."
        },
        "gab": "D",
        "res": "O ramo ascendente espesso é impermeável à água e possui o cotransportador NKCC2 que bombeia NaCl para a medula renal."
    },
    {
        "enunciado": "Qual hormônio sintetizado no hipotálamo e armazenado na neuro-hipófise aumenta a permeabilidade à água nos ductos coletores renais?",
        "alts": {
            "a": "Glucagon.",
            "b": "Tiroxina.",
            "c": "Insulina.",
            "d": "Calcitonina.",
            "e": "Hormônio antidiurético (ADH)."
        },
        "gab": "E",
        "res": "O ADH (vasopressina) promove a inserção de canais de aquaporina-2 nos ductos coletores, retendo água no organismo e concentrando a urina."
    },
    {
        "enunciado": "Qual hormônio mineralocorticoide produzido pelo córtex da glândula adrenal estimula a reabsorção ativa de sódio e a excreção de potássio?",
        "alts": {
            "a": "Aldosterona.",
            "b": "Adrenalina.",
            "c": "Oxitocina.",
            "d": "Prolactina.",
            "e": "Melatonina."
        },
        "gab": "A",
        "res": "A aldosterona atua nos túbulos distais e ductos coletores aumentando a reabsorção ativa de sódio e a secreção tubular de potássio."
    },
    {
        "enunciado": "O ducto muscular que conduz a urina por meio de contrações peristálticas rítmicas da pelve renal até a bexiga urinária é o:",
        "alts": {
            "a": "Ducto ejaculatório.",
            "b": "Túbulo seminífero.",
            "c": "Ureter.",
            "d": "Canal colédoco.",
            "e": "Ducto torácico."
        },
        "gab": "C",
        "res": "Os ureteres são canais musculares retroperitoneais que transportam a urina dos rins até a bexiga através de peristaltismo ativo."
    },
    {
        "enunciado": "Qual componente normal do sangue NÃO é filtrado no glomérulo renal em condições de higidez da barreira de filtração?",
        "alts": {
            "a": "Glicose livre.",
            "b": "Íons cloreto.",
            "c": "Água plasmática.",
            "d": "Proteínas plasmáticas de alto peso molecular.",
            "e": "Moléculas de ureia."
        },
        "gab": "D",
        "res": "Grandes proteínas plasmáticas (como a albumina) e células do sangue não atravessam a lâmina basal e as fendas dos podócitos."
    },
    {
        "enunciado": "Qual hormônio peptídico é secretado pelos rins para estimular a diferenciação de hemácias na medula óssea diante de hipóxia?",
        "alts": {
            "a": "Insulina.",
            "b": "Somatotropina.",
            "c": "Cortisol.",
            "d": "Calcitonina.",
            "e": "Eritropoietina."
        },
        "gab": "E",
        "res": "Os fibroblastos peritubulares renais secretam eritropoietina quando detectam queda na oferta de oxigênio tecidual, estimulando a eritropoiese."
    },
    {
        "enunciado": "Como se denomina a estrutura sensorial formada pelo contato entre o túbulo contorcido distal e as arteríolas aferente e eferente?",
        "alts": {
            "a": "Aparelho justaglomerular.",
            "b": "Plexo mientérico de Auerbach.",
            "c": "Nó atrioventricular.",
            "d": "Corpo carotídeo central.",
            "e": "Corpúsculo de Pacini."
        },
        "gab": "A",
        "res": "O aparelho justaglomerular (composto pela mácula densa e células justaglomerulares) monitora a pressão e a carga de sódio no fluido tubular."
    },
    {
        "enunciado": "Qual enzima proteolítica é liberada pelas células justaglomerulares renais na corrente sanguínea em resposta à hipotensão arterial?",
        "alts": {
            "a": "Pepsina gástrica.",
            "b": "Renina.",
            "c": "Tripsina pancreática.",
            "d": "Amilase salivar.",
            "e": "Enteroquinase duodenal."
        },
        "gab": "B",
        "res": "A renina é secretada pelas células justaglomerulares renais e inicia a cascata que gera a angiotensina II no plasma."
    },
    {
        "enunciado": "Qual processo de transferência tubular transporta ativamente íons hidrogênio (H+) e fármacos do sangue capilar para a urina?",
        "alts": {
            "a": "Ultrafiltração mecânica.",
            "b": "Osmose retrógrada.",
            "c": "Diapedese leucocitária.",
            "d": "Secreção tubular.",
            "e": "Reabsorção facilitada."
        },
        "gab": "D",
        "res": "A secreção tubular ativa bombeia substâncias em excesso ou indesejadas dos capilares peritubulares diretamente para o lúmen do néfron."
    },
    {
        "enunciado": "Qual é a via correta percorrida pela urina recém-formada desde os ductos coletores até o meio externo?",
        "alts": {
            "a": "Papila renal -> Cálices -> Uretra -> Bexiga -> Ureter.",
            "b": "Cálices -> Uretra -> Pelve renal -> Ureter -> Bexiga.",
            "c": "Ureter -> Pelve renal -> Cálices -> Bexiga -> Uretra.",
            "d": "Bexiga -> Ureter -> Cálices -> Pelve renal -> Uretra.",
            "e": "Papila renal -> Cálices -> Pelve renal -> Ureter -> Bexiga -> Uretra."
        },
        "gab": "E",
        "res": "A urina goteja da papila renal para os cálices menores e maiores, reúne-se na pelve renal, desce pelos ureteres até a bexiga e sai pela uretra."
    },
    {
        "enunciado": "Qual é o volume diário aproximado de filtrado glomerular gerado nos rins de um adulto jovem saudável sob condições fisiológicas basais?",
        "alts": {
            "a": "Cerca de 180 litros por dia.",
            "b": "Aproximadamente 1,5 litro por dia.",
            "c": "Cerca de 500 mililitros por dia.",
            "d": "Mais de 1.000 litros por dia.",
            "e": "Apenas 10 litros por dia."
        },
        "gab": "A",
        "res": "Com uma taxa de filtração glomerular de 125 mL/min, os rins filtram cerca de 180 litros de plasma por dia, dos quais mais de 99% são reabsorvidos."
    },
    {
        "enunciado": "Qual é o volume médio usual de urina final excretado por um ser humano adulto saudável ao longo de 24 horas?",
        "alts": {
            "a": "50 litros.",
            "b": "Cerca de 1,0 a 1,5 litro.",
            "c": "25 litros.",
            "d": "100 mililitros.",
            "e": "180 litros."
        },
        "gab": "B",
        "res": "Graças à reabsorção tubular de 99% da água filtrada, a excreção diária de urina situa-se habitualmente entre 1,0 e 1,5 litro."
    },
    {
        "enunciado": "Em qual órgão ocorre a síntese da enzima conversora de angiotensina (ECA), responsável por transformar angiotensina I em angiotensina II?",
        "alts": {
            "a": "Na medula óssea vermelha.",
            "b": "Na vesícula biliar.",
            "c": "No endotélio dos capilares pulmonares.",
            "d": "Nos folículos da tireoide.",
            "e": "Na mucosa do estômago."
        },
        "gab": "C",
        "res": "A enzima conversora de angiotensina (ECA) é expressa ricamente no endotélio vascular pulmonar, convertendo angiotensina I em angiotensina II ativa."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # =========================================================================
    {
        "enunciado": "A pressão hidrostática no interior dos capilares glomerulares (~55 mmHg) é cerca do dobro dos outros capilares do corpo. Qual adaptação anatômica explica esse fato?",
        "alts": {
            "a": "A ausência de endotélio de revestimento na parede dos capilares glomerulares.",
            "b": "A abertura contínua da valva mitral durante toda a fase de relaxamento diastólico.",
            "c": "O fluxo retrógrado de linfa que penetra diretamente na cápsula de Bowman.",
            "d": "A presença de bombas de sódio na túnica externa das veias renais principais.",
            "e": "O calibre mais estreito da arteríola eferente de saída em relação à arteríola aferente de entrada."
        },
        "gab": "E",
        "res": "O diâmetro menor da arteríola eferente gera forte resistência ao escoamento, elevando a pressão hidrostática glomerular a cerca de 55-60 mmHg."
    },
    {
        "enunciado": "No cálculo da Pressão Efetiva de Filtração (PEF) no glomérulo, quais forças físicas atuam em oposição à pressão hidrostática dos capilares glomerulares?",
        "alts": {
            "a": "A pressão hidrostática da cápsula de Bowman e a pressão oncótica do plasma glomerular.",
            "b": "A gravidade terrestre e a pressão atmosférica registrada no interior da pelve renal.",
            "c": "A pressão oncótica do filtrado capsular e a força de contração do músculo detrusor.",
            "d": "A tensão superficial dos alvéolos pulmonares e a pressão osmótica da linfa torácica.",
            "e": "O peristaltismo dos ureteres e a resistência vascular periférica dos membros inferiores."
        },
        "gab": "A",
        "res": "A PEF resulta da pressão hidrostática glomerular (~55 mmHg) subtraída da pressão na cápsula (~15 mmHg) e da pressão oncótica plasmática (~30 mmHg): PEF = +10 mmHg."
    },
    {
        "enunciado": "Por qual motivo o filtrado glomerular que sai do túbulo contorcido proximal (TCP) possui a mesma osmolaridade (isotônico ~300 mOsm/kg) que o plasma sanguíneo?",
        "alts": {
            "a": "Porque o TCP é completamente impermeável a qualquer molécula de água por falta de aquaporinas.",
            "b": "Porque a reabsorção de água por osmose acompanha proporcionalmente o transporte ativo de sódio e sais.",
            "c": "Porque a glicose filtrada atrai íons potássio impedindo variações no gradiente iônico tubular.",
            "d": "Porque os podócitos bombeiam cloreto de cálcio na mesma velocidade da filtração glomerular.",
            "e": "Porque a ureia luminal sofre digestão bacteriana gerando equilíbrio eletroquímico constante."
        },
        "gab": "B",
        "res": "No TCP, a água segue passivamente o transporte ativo de solutos através de canais constitutivos de aquaporina-1, mantendo o filtrado isotônico."
    },
    {
        "enunciado": "No diabetes mellitus descompensado, por que o paciente apresenta poliúria (excreção de grande volume de urina) e polidipsia (sede intensa)?",
        "alts": {
            "a": "Porque a falta de insulina paralisa o funcionamento das bombas de sódio da medula renal.",
            "b": "Porque a glicose destrói os podócitos permitindo a perda maciça de hemácias na urina.",
            "c": "Porque a glicose excedente na urina atua osmoticamente, retendo água no lúmen tubular por diurese osmótica.",
            "d": "Porque o hormônio glucagon estimula a secreção de renina pelas células endoteliais da bexiga.",
            "e": "Porque o excesso de glicose no sangue inibe os barorreceptores das artérias carótidas."
        },
        "gab": "C",
        "res": "Quando a glicemia ultrapassa o limiar renal (~180 mg/dL), a glicose não reabsorvida exerce força osmótica no lúmen tubular, gerando perda hídrica (diurese osmótica)."
    },
    {
        "enunciado": "Como atua o sistema de multiplicação por contracorrente na alça de Henle para possibilitar a produção de urina hiperconcentrada?",
        "alts": {
            "a": "Diluindo o interstício medular até atingir zero milimoles de soluto por quilograma.",
            "b": "Permitindo a entrada de sangue venoso não filtrado diretamente no ducto coletor.",
            "c": "Sintetizando ureia nos capilares peritubulares para resfriar as pirâmides renais.",
            "d": "Criando um gradiente de hiperosmolaridade crescente no interstício medular de até 1.200 mOsm/kg.",
            "e": "Bloqueando a filtração nos corpúsculos de néfrons justamedulares durante a noite."
        },
        "gab": "D",
        "res": "A ejeção ativa de NaCl no ramo ascendente e a perda osmótica de água no ramo descendente criam um gradiente medular hipertônico de até 1.200 mOsm/kg."
    },
    {
        "enunciado": "De que maneira a rede capilar reta (vasa recta) preserva o gradiente osmótico medular sem remover os sais do interstício?",
        "alts": {
            "a": "Operando por troca por contracorrente em formato de 'U', onde os solutos que entram na descida saem na subida.",
            "b": "Transportando sangue sem hemácias e sem proteínas a velocidades dez vezes superiores à da aorta.",
            "c": "Secretando adrenalina diretamente na papila renal para provocar vasoconstrição contínua.",
            "d": "Transformando o cloreto de sódio medular em íons bicarbonato por ação da anidrase carbônica.",
            "e": "Impedindo categoricamente qualquer troca de gases respiratórios com os tecidos da medula."
        },
        "gab": "A",
        "res": "A disposição em alça dos capilares da vasa recta permite que o sal absorvido no ramo descendente seja devolvido ao interstício no ramo ascendente."
    },
    {
        "enunciado": "Quando a ingestão de água é reduzida e a osmolaridade plasmática se eleva, qual sequência de respostas neuroendócrinas é deflagrada?",
        "alts": {
            "a": "Inibição do hipotálamo -> queda de aldosterona -> aumento da diurese aquosa com urina clara.",
            "b": "Osmorreceptores hipotalâmicos estimulam a secreção de ADH -> inserção de aquaporinas-2 -> retenção hídrica.",
            "c": "Ativação do peptídeo natriurético atrial -> dilatação das arteríolas -> excreção massiva de sódio.",
            "d": "Degradação imediata da angiotensina II -> abertura dos esfíncteres vesicais -> micção involuntária.",
            "e": "Paralisação das células da mácula densa -> bloqueio das bombas de potássio -> alcalose metabólica."
        },
        "gab": "B",
        "res": "A hiperosmolaridade ativa os osmorreceptores do hipotálamo, disparando a liberação de ADH na neuro-hipófise e inserindo aquaporinas nos ductos coletores."
    },
    {
        "enunciado": "O consumo de bebidas alcoólicas (etanol) inibe temporariamente a secreção de ADH pela neuro-hipófise. Qual é a consequência fisiológica direta desse efeito?",
        "alts": {
            "a": "Aumento da retenção hídrica com surgimento de edemas periféricos generalizados.",
            "b": "Elevação imediata da pressão arterial sistólica para valores superiores a 180 mmHg.",
            "c": "Aumento acentuado do volume urinário com urina diluída e risco de desidratação sistêmica.",
            "d": "Bloqueio completo da filtração glomerular acompanhado de uremia fulminante.",
            "e": "Excreção forçada de grandes quantidades de glicose e proteínas plasmáticas."
        },
        "gab": "C",
        "res": "A supressão do ADH pelo álcool impede a reabsorção de água nos ductos coletores, resultando em micções frequentes de urina diluída e desidratação (ressaca)."
    },
    {
        "enunciado": "No diabetes insipidus central, uma lesão no eixo hipotálamo-neuro-hipófise anula a produção de ADH. Qual sinal clínico diferencia essa condição do diabetes mellitus?",
        "alts": {
            "a": "Excreção de urina concentrada com odor cetônico e presença maciça de albumina.",
            "b": "Poliúria extrema com urina clara e diluída, porém com ausência absoluta de glicosúria.",
            "c": "Presença de hiperglicemia persistente superior a 300 mg/dL no exame de sangue em jejum.",
            "d": "Elevação contínua da pressão arterial com retenção de sódio e ganho rápido de peso.",
            "e": "Aumento no número de hemácias circulantes causado por excesso de eritropoietina."
        },
        "gab": "B",
        "res": "O diabetes insipidus gera poliúria maciça de urina diluída sem que haja perda de glicose na urina (glicosúria ausente), diferenciando-se do diabetes mellitus."
    },
    {
        "enunciado": "Qual é a resposta fisiológica deflagrada pelo Peptídeo Natriurético Atrial (ANP) quando o volume de sangue no átrio direito aumenta excessivamente?",
        "alts": {
            "a": "Estimular a secreção de renina e aldosterona para reter mais sódio nos túbulos renais.",
            "b": "Promover constrição vigorosa da arteríola aferente reduzindo a filtração glomerular.",
            "c": "Bloquear a abertura das aquaporinas no ramo descendente da alça de Henle.",
            "d": "Estimular a síntese hepática de fibrinogênio para acelerar a coagulação intravascular.",
            "e": "Inibir o sistema renina-aldosterona e estimular a excreção renal de sódio e água (natriurese)."
        },
        "gab": "E",
        "res": "O ANP é liberado pelos miócitos atriais sob sobrecarga de volume e atua promovendo natriurese e diurese, reduzindo a volemia e a pressão arterial."
    },
    {
        "enunciado": "Em pacientes hipertensos, qual é o mecanismo de ação dos fármacos inibidores da Enzima Conversora de Angiotensina (medicamentos anti-hipertensivos IECA)?",
        "alts": {
            "a": "Destruir os podócitos glomerulares para permitir a saída de água por filtração livre.",
            "b": "Bloquear a síntese de angiotensina II, reduzindo a vasoconstrição e a secreção de aldosterona.",
            "c": "Paralisar a contração do músculo liso dos ureteres para reter a urina nos cálices.",
            "d": "Impedir a síntese de eritropoietina diminuindo o hematócrito do sangue periférico.",
            "e": "Inibir a bomba de sódio-potássio presente nas fibras musculares cardíacas."
        },
        "gab": "B",
        "res": "Os IECAs inibem a formação de angiotensina II, diminuindo a resistência vascular periférica e a retenção de sódio mediada por aldosterona."
    },
    {
        "enunciado": "Qual papel os rins desempenham na manutenção do equilíbrio ácido-básico do organismo diante de um quadro de acidose metabólica sistêmica?",
        "alts": {
            "a": "Excretam todo o oxigênio dissolvido no sangue através da cápsula de Bowman.",
            "b": "Sintetizam ácido clorídrico no túbulo distal para aumentar a acidez urinária a pH 1,0.",
            "c": "Secretam ativamente íons hidrogênio (H+) na urina e reabsorvem novos íons bicarbonato.",
            "d": "Fagocitam hemácias no córtex renal para reduzir a concentração de gás carbônico.",
            "e": "Inibem a filtração de amônia permitindo que ela se acumule no plasma venoso."
        },
        "gab": "C",
        "res": "Os rins compensam a acidose secretando ativamente prótons H+ na urina e resgatando ou gerando novos íons bicarbonato (HCO3-) para o sangue."
    },
    {
        "enunciado": "Em termos de osmorregulação comparada, como os peixes ósseos dulcícolas (que vivem em rios e lagos de água doce) lidam com o excesso de água?",
        "alts": {
            "a": "Bebem água salgada continuamente e produzem urina escassa e hiperosmótica.",
            "b": "Não produzem urina e eliminam todo o nitrogênio na forma de ácido úrico sólido.",
            "c": "Absorvem sais passivamente pela pele e excretam amônia por difusão cutânea anidra.",
            "d": "Excretam grandes volumes de urina muito diluída e absorvem sais ativamente pelas brânquias.",
            "e": "Armazenam ureia no sangue até atingir a mesma concentração do meio aquático externo."
        },
        "gab": "D",
        "res": "Sendo hiperosmóticos em relação à água doce, os teleósteos dulcícolas sofrem influxo contínuo de água; eliminam urina abundante e diluída e captam sais ativamente pelas brânquias."
    },
    {
        "enunciado": "Como os peixes ósseos marinhos (teleósteos marinhos) evitam a desidratação em um meio ambiente hiperosmótico com alta salinidade?",
        "alts": {
            "a": "Bebem água salgada do mar, excretam o excesso de íons ativamente pelas brânquias e produzem pouca urina.",
            "b": "Produzem mais de 100 litros de urina diluída por dia para lavar o excesso de sal corporal.",
            "c": "Absorvem água doce por osmose através das escamas calcificadas da epiderme dorsal.",
            "d": "Armazenam amônia pura na bexiga natatória para flutuar nas camadas superficiais oceânicas.",
            "e": "Deixam de filtrar o sangue nos rins durante toda a sua vida adulta no oceano."
        },
        "gab": "A",
        "res": "Hipoosmóticos em relação à água do mar, os peixes marinhos perdem água por osmose; bebem água salgada, eliminam o excesso de sais por transporte ativo branquial e excretam urina escassa."
    },
    {
        "enunciado": "Qual adaptação anatômica renal permite a mamíferos de deserto (como o rato-canguru) sobreviverem com mínima ingestão de água líquida?",
        "alts": {
            "a": "Néfrons com Alças de Henle extremamente longas que mergulham profundamente na medula renal.",
            "b": "Ausência total de glomérulos e de cápsulas de Bowman em ambos os rins.",
            "c": "Eliminação de amônia pura gasosa diretamente através dos alvéolos pulmonares.",
            "d": "Bexiga urinária com paredes permeáveis que devolvem toda a urina para o estômago.",
            "e": "Artérias renais que se conectam diretamente aos canais linfáticos da derme."
        },
        "gab": "A",
        "res": "Alças de Henle muito longas geram um gradiente osmótico medular colossal, permitindo reabsorver quase toda a água e produzir urina altamente concentrada."
    },
    {
        "enunciado": "Na fisiologia renal, qual é a consequência do aumento seletivo da resistência na arteríola aferente por vasoconstrição simpática intensa?",
        "alts": {
            "a": "Aumento vertiginoso da taxa de filtração glomerular para mais de 300 mL/min.",
            "b": "Ruptura imediata dos podócitos por excesso de pressão hidrostática intracapsular.",
            "c": "Queda da pressão hidrostática glomerular e redução da taxa de filtração glomerular.",
            "d": "Dilatação das veias pulmonares com aumento da secreção do peptídeo natriurético.",
            "e": "Paralisação completa da reabsorção de glicose no túbulo contorcido proximal."
        },
        "gab": "C",
        "res": "A constrição da arteríola aferente diminui o fluxo de sangue que entra no glomérulo, reduzindo a pressão hidrostática capilar e a taxa de filtração glomerular."
    },
    {
        "enunciado": "Por qual razão os pacientes portadores de insuficiência renal crônica avançada desenvolvem frequentemente anemia normocítica e hipocrômica?",
        "alts": {
            "a": "Porque os rins lesados passam a destruir ativamente todas as hemácias do sangue.",
            "b": "Porque ocorre carência de síntese de hemoglobina por excesso de ferro filtrado na urina.",
            "c": "Porque o tecido renal funcional perde a capacidade de produzir o hormônio eritropoietina.",
            "d": "Porque a bexiga urinária passa a absorver todo o oxigênio do sistema circulatório.",
            "e": "Porque as células endoteliais do glomérulo transformam-se em plasmócitos neoplásicos."
        },
        "gab": "C",
        "res": "A perda de parênquima renal diminui a produção de eritropoietina, privando a medula óssea do estímulo humoral para gerar novos eritrócitos."
    },
    {
        "enunciado": "No transporte tubular proximal, como a glicose entra na célula epitelial a partir do lúmen contra seu gradiente de concentração?",
        "alts": {
            "a": "Por difusão simples facilitada pela elevada solubilidade lipídica do monossacarídeo.",
            "b": "Por pinocitose em vesículas revestidas por clatrina acopladas ao retículo liso.",
            "c": "Por transporte ativo primário com gasto direto de ATP na membrana apical da célula.",
            "d": "Por fagocitose maciça realizada pelos podócitos da cápsula de Bowman.",
            "e": "Por transporte ativo secundário acoplado ao gradiente eletroquímico favorável de sódio (SGLT-2)."
        },
        "gab": "E",
        "res": "O cotransportador SGLT-2 aproveita o influxo a favor do gradiente de Na+ mantido pela bomba Na+/K+ basolateral para puxar a glicose contra seu gradiente."
    },
    {
        "enunciado": "Qual exame laboratorial de urina de rotina serve como indicador precoce e sensível de lesão na barreira de filtração glomerular?",
        "alts": {
            "a": "Detecção de microalbuminúria (presença anormal de albumina na urina).",
            "b": "Medição da concentração de gás oxigênio dissolvido no sedimento urinário.",
            "c": "Pesquisa de células ciliadas provenientes da traqueia na urina coletada.",
            "d": "Contagem de plaquetas maduras no interior dos cálices renais menores.",
            "e": "Verificação do índice de refração dos cristais de amilase salivar na urina."
        },
        "gab": "A",
        "res": "A passagem de albumina para a urina (microalbuminúria/proteinúria) denuncia falhas nas cargas negativas ou na integridade física dos podócitos e membrana basal."
    },
    {
        "enunciado": "Qual é a via primária de eliminação da maior parte dos fármacos e medicamentos (como antibióticos beta-lactâmicos) pelo organismo?",
        "alts": {
            "a": "Armazenamento permanente nos dentes de leite da infância.",
            "b": "Filtração glomerular associada à secreção tubular ativa pelos rins.",
            "c": "Degradação por raios infravermelhos na superfície da córnea ocular.",
            "d": "Exalação forçada na forma de vapor d'água pelos brônquios terminais.",
            "e": "Eliminação na secreção sebácea dos folículos pilosos do couro cabeludo."
        },
        "gab": "B",
        "res": "Fármacos hidrossolúveis são filtrados no glomérulo e ativamente secretados por transportadores de ânions e cátions no túbulo proximal para rápida depuração renal."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Resoluções com Etapa 1 e Etapa 2
    # =========================================================================
    {
        "enunciado": "Um paciente em sepse grave apresenta choque circulatório com pressão arterial de 70/40 mmHg. Como essa hipotensão severa afeta a taxa de filtração glomerular (TFG) e qual é o mecanismo patológico da oligúria aguda observada?",
        "alts": {
            "a": "Aumenta a filtração glomerular porque a pressão hidrostática capsular cai para valores negativos.",
            "b": "Estimula a divisão celular dos podócitos que passam a absorver toda a urina de volta para a linfa.",
            "c": "Inibe a secreção de renina pelas células renais provocando relaxamento das arteríolas eferentes.",
            "d": "Reduz a pressão hidrostática glomerular abaixo da oposição oncótica e capsular, anulando a pressão efetiva de filtração.",
            "e": "Provoca dilatação maciça dos cálices renais que retêm a urina por falta de contração diafragmática."
        },
        "gab": "D",
        "res": "A falência hemodinâmica colapsa a pressão efetiva de filtração nos capilares glomerulares.\n- **Etapa 1:** A filtração requer que a pressão hidrostática capilar glomerular supere a soma da pressão oncótica plasmática (~30 mmHg) e da pressão hidrostática capsular (~15 mmHg).\n- **Etapa 2:** Quando a pressão arterial sistêmica desaba no choque séptico, a pressão hidrostática glomerular cai abaixo de 45 mmHg, zerando a pressão líquida de filtração (PEF = 0) e culminando em anúria ou oligúria com retenção de escórias nitrogenadas (insuficiência renal aguda pré-renal)."
    },
    {
        "enunciado": "Em uma situação de desidratação extrema em um náufrago no mar sem água potável, quais respostas hormonais integradas ocorrem e por que ingerir água do mar acelera a morte por desidratação celular?",
        "alts": {
            "a": "Ocorre aumento de ANP e queda de ADH; a água do mar é absorvida e reduz a osmolaridade plasmática.",
            "b": "Ocorre secreção de eritropoietina; os rins convertem o sal marinho em glicose e lipídios energéticos.",
            "c": "Ocorre inibição de todo o sistema renina-aldosterona; a água do mar acidifica o sangue até pH zero.",
            "d": "Ocorre bloqueio das aquaporinas; as células corporais perdem todo o cálcio por transporte passivo.",
            "e": "Ocorre elevação de ADH e aldosterona; a água do mar é mais hipertônica que a urina máxima humana, exigindo mais água para eliminar o sal."
        },
        "gab": "E",
        "res": "Os rins humanos possuem limite máximo de concentração que impede a depuração da água do mar.\n- **Etapa 1:** Na desidratação, o organismo secreta níveis máximos de ADH e aldosterona para concentrar a urina até o limite fisiológico humano de cerca de 1.200 mOsm/kg.\n- **Etapa 2:** Como a água do mar possui osmolaridade de cerca de 2.000 a 2.400 mOsm/kg de sais, os rins precisam excretar um volume de água corporal superior ao volume de água do mar ingerido para eliminar a sobrecarga salina, agravando rapidamente o choque hipovolêmico e a desidratação intracelular."
    },
    {
        "enunciado": "Um paciente hipertenso faz uso de diurético de alça (furosemida), fármaco que inibe o cotransportador Na+/K+/2Cl- no ramo ascendente espesso da alça de Henle. Qual é o mecanismo biofísico que explica o potente efeito diurético desse medicamento?",
        "alts": {
            "a": "O bloqueio do cotransportador impede a formação do gradiente medular hipertônico, reduzindo a reabsorção de água nos ductos coletores.",
            "b": "A furosemida estimula a secreção gástrica de histamina que destrói as células musculares lisas da bexiga.",
            "c": "O fármaco converte a albumina em glicose solúvel aumentando a pressão osmótica na cápsula de Bowman.",
            "d": "A inibição da alça estimula a síntese hipotalâmica de ADH em três vezes acima dos valores basais.",
            "e": "O medicamento provoca vasoconstrição das artérias renais gerando perda passiva de plasma pelos néfrons."
        },
        "gab": "A",
        "res": "A inibição do cotransportador NKCC2 desmantela o motor da multiplicação por contracorrente.\n- **Etapa 1:** Ao bloquear o carreador apical Na+/K+/2Cl- no ramo ascendente, a furosemida impede o bombeamento ativo de sais para o interstício medular, anulando a hiperosmolaridade da medula profunda.\n- **Etapa 2:** Sem o gradiente hipertônico externo, a força osmótica motriz para a saída de água através das aquaporinas nos ramos descendentes e ductos coletores desaparece, forçando a eliminação de grandes volumes de água e eletrólitos na urina."
    },
    {
        "enunciado": "A glomerulonefrite pós-estreptocócica decorre da deposição de imunocomplexos antígeno-anticorpo nos capilares glomerulares. Por que essa inflamação resulta em hematúria (sangue na urina) e proteinúria com redução da taxa de filtração glomerular?",
        "alts": {
            "a": "Porque os anticorpos convertem as hemácias em leucócitos que realizam diapedese para o ureter.",
            "b": "Porque a reação inflamatória lesa os podócitos e fendas de filtração, permitindo a passagem de proteínas e hemácias.",
            "c": "Porque os imunocomplexos bloqueiam a síntese de aldosterona no córtex da adrenal.",
            "d": "Porque as bactérias fagocitam a cápsula de Bowman e liberam ureia no espaço retroperitoneal.",
            "e": "Porque a inflamação estimula a secreção excessiva de eritropoietina nos túbulos contorcidos distais."
        },
        "gab": "B",
        "res": "A agressão imunológica rompe a barreira de seletividade mecânica e elétrica do glomérulo.\n- **Etapa 1:** A ativação do sistema complemento e o recrutamento de neutrófilos nos capilares glomerulares degradam a lâmina basal e os pedicelos dos podócitos, anulando o filtro seletivo de tamanho e carga negativa.\n- **Etapa 2:** Hemácias e proteínas plasmáticas (albumina) extravasam livremente para o espaço capsular (hematúria e proteinúria), enquanto a oclusão parcial dos capilares edemaciados reduz a área útil de filtração, diminuindo a TFG."
    },
    {
        "enunciado": "A hemodiálise substitui artificialmente a função dos rins em pacientes com falência renal crônica terminal. Qual é o princípio biofísico da troca de substâncias entre o sangue do paciente e a solução de diálise através do filtro dialisador?",
        "alts": {
            "a": "Fagocitose ativa de macromoléculas de ureia realizada por células sintéticas fixadas no dialisador.",
            "b": "Evaporação térmica dos resíduos nitrogenados sob temperaturas acima de sessenta graus Celsius.",
            "c": "Difusão passiva de ureia e escórias a favor do gradiente de concentração através de membrana semipermeável.",
            "d": "Transporte ativo primário com quebra de ATP sintetizado pelo banho de diálise alcalino.",
            "e": "Centrifugação mecânica das hemácias que separa os eletrólitos por densidade molecular."
        },
        "gab": "C",
        "res": "A hemodiálise opera por difusão passiva e ultrafiltração através de membrana semipermeável.\n- **Etapa 1:** O sangue do paciente corre em contracorrente ao líquido de diálise através de capilares de membrana semipermeável com poros de tamanho calibrado.\n- **Etapa 2:** Como o banho de diálise é desprovido de ureia, creatinina e fósforo e possui concentrações fisiológicas de bicarbonato, as toxinas difundem-se passivamente do sangue para o dialisato a favor de seus gradientes químicos, normalizando o meio interno."
    },
    {
        "enunciado": "Em uma estenose unilateral da artéria renal (estreitamento da luz arterial por placa de ateroma), o rim afetado sofre hipoperfusão crônica. Qual é a cascata neuroendócrina ativada e por que o paciente desenvolve hipertensão arterial renovascular grave?",
        "alts": {
            "a": "Queda de renina -> aumento de ANP -> excreção excessiva de sódio e choque hipovolêmico.",
            "b": "Destruição do endotélio pulmonar -> acúmulo de angiotensina I -> vasodilatação reflexa generalizada.",
            "c": "Inibição de aldosterona -> retenção de potássio no coração -> parada cardíaca em sístole.",
            "d": "Aumento de eritropoietina -> oxigenação excessiva do cérebro -> bloqueio do centro respiratório.",
            "e": "Detecção de baixa pressão pelo aparelho justaglomerular -> liberação de renina -> síntese de angiotensina II e aldosterona."
        },
        "gab": "E",
        "res": "A isquemia renal unilateral ativa de forma espúria e crônica o eixo renina-angiotensina-aldosterona.\n- **Etapa 1:** A mácula densa e as células justaglomerulares do rim estenosado interpretam a baixa pressão arterial pós-estenose como hipotensão sistêmica grave, secretando renina maciçamente no sangue.\n- **Etapa 2:** A renina gera angiotensina II (potente vasoconstritor arteriolar sistêmico) e estimula a aldosterona (retenção renal de sódio e água pelo rim contralateral sadio), elevando patologicamente a pressão arterial sistêmica a patamares refratários."
    },
    {
        "enunciado": "A ativação da vitamina D em sua forma hormonal ativa (calcitriol / 1,25-di-hidroxivitamina D3) requer uma etapa enzimática final realizada exclusivamente nos rins. Qual é a consequência do comprometimento dessa função na insuficiência renal crônica?",
        "alts": {
            "a": "Deficiência de calcitriol levando a hipocalcemia, aumento do paratormônio (PTH) e desmineralização óssea.",
            "b": "Acúmulo de cálcio no sangue que calcifica irreversivelmente todas as hemácias circulantes.",
            "c": "Incapacidade de absorver ferro no estômago gerando perda maciça de mioglobina na urina.",
            "d": "Aumento descontrolado do crescimento longitudinal dos ossos por excesso de somatotropina.",
            "e": "Paralisação da síntese de colágeno na derme com surgimento de escorbuto hemorrágico."
        },
        "gab": "A",
        "res": "A hidroxilação renal é essencial para a homeostase mineral óssea.\n- **Etapa 1:** A enzima 1-alfa-hidroxilase no túbulo proximal renal hidroxila a 25-hidroxivitamina D em 1,25-di-hidroxivitamina D3 (calcitriol ativo), que é o estímulo obrigatório para a absorção intestinal de cálcio.\n- **Etapa 2:** Sem calcitriol na insuficiência renal, ocorre hipocalcemia; em resposta compensatória, as paratireoides hipertrofiam e liberam excesso de paratormônio (hiperparatireoidismo secundário), reabsorvendo osso e gerando osteodistrofia renal."
    },
    {
        "enunciado": "Um alpinista atinge altitude de 4.500 metros e, em razão da hipóxia hipobárica, passa a hiperventilar intensamente, eliminando excesso de gás carbônico (CO2) e entrando em alcalose respiratória aguda. De que maneira os rins compensam essa alteração?",
        "alts": {
            "a": "Acelerando a filtração de glicose para acidificar os alvéolos pulmonares.",
            "b": "Diminuindo a reabsorção de bicarbonato e reduzindo a secreção de íons H+, eliminando bicarbonato na urina.",
            "c": "Secretando renina e angiotensina II para induzir vasoconstrição nas vias aéreas superiores.",
            "d": "Paralisando a circulação venosa medular para impedir a hematose nos tecidos periféricos.",
            "e": "Sintetizando amônia ácida a partir de lipídios de membrana dos podócitos da cápsula de Bowman."
        },
        "gab": "B",
        "res": "A compensação renal na alcalose respiratória baseia-se na eliminação de bases pelo néfron.\n- **Etapa 1:** A hipocapnia por hiperventilação eleva o pH sanguíneo (alcalose); as células dos túbulos renais detectam a alcalose e diminuem a atividade dos trocadores Na+/H+ e bombas de prótons luminais.\n- **Etapa 2:** Sem secreção suficiente de H+, os rins deixam de reabsorver a carga de bicarbonato filtrada e passam a excretá-lo na urina (urina alcalina), reduzindo a reserva alcalina plasmática e normalizando o pH sanguíneo."
    },
    {
        "enunciado": "Qual é o mecanismo pelo qual a aldosterona estimula o transporte de íons nas células principais do túbulo contorcido distal e ducto coletor?",
        "alts": {
            "a": "Liga-se a receptores de membrana acoplados a canais de cloreto disparando apoptose das células vizinhas.",
            "b": "Inibe a atividade das bombas de sódio e potássio basolaterais reduzindo o consumo de glicose.",
            "c": "Ativa receptores nucleares intracelulares que aumentam a expressão de canais de sódio apicais e bombas basolaterais.",
            "d": "Estimula a síntese de queratina insolúvel que bloqueia a passagem de água através dos poros tubulares.",
            "e": "Converte íons potássio em cálcio iônico no interior dos lisossomos do retículo rugoso."
        },
        "gab": "C",
        "res": "A aldosterona é um esteroide que induz expressão gênica de transportadores iônicos.\n- **Etapa 1:** A aldosterona lipossolúvel difunde-se pela membrana plasmática e liga-se a receptores mineralocorticoides citoplasmáticos, translocando-se para o núcleo celular.\n- **Etapa 2:** No núcleo, estimula a transcrição gênica de canais epiteliais de sódio (ENaC) na membrana apical e da bomba Na+/K+-ATPase na membrana basolateral, acelerando a reabsorção de sódio e a excreção de potássio na urina."
    },
    {
        "enunciado": "Em pacientes com síndrome nefrótica grave por lesão de podócitos, ocorre perda urinária maciça de proteínas (> 3,5 g/dia). Qual é a sequência fisiopatológica que culmina em edema anasarca generalizado?",
        "alts": {
            "a": "Destruição das válvulas venosas -> acúmulo de ar no interstício -> necrose do fígado e ascite.",
            "b": "Queda da filtração renal -> retenção de amônia gasosa -> queima química dos vasos linfáticos.",
            "c": "Proliferação de mastócitos renais -> secreção contínua de histamina na aorta -> hipotensão fatal.",
            "d": "Hipoalbuminemia severa -> queda da pressão oncótica plasmática -> extravasamento de líquido para o interstício e retenção de sódio.",
            "e": "Aumento da pressão coloidosmótica do sangue -> sucção de água dos ossos -> osteoporose aguda."
        },
        "gab": "D",
        "res": "A perda proteica quebra as forças de Starling em todo o leito vascular periférico.\n- **Etapa 1:** A proteinúria maciça esgota os níveis séricos de albumina, reduzindo drasticamente a pressão coloidosmótica do plasma em todo o leito microvascular corporal.\n- **Etapa 2:** O fluido intravascular extravasa em massa para os tecidos (edema); a hipovolemia resultante ativa intensamente o eixo renina-aldosterona e o ADH, retendo sal e água que continuam vazando para o interstício (anasarca)."
    },
    {
        "enunciado": "Durante uma hemorragia digestiva alta aguda, o sangue acumulado no trato gastrointestinal é digerido e absorvido pelas bactérias e enterócitos. Por que o exame de sangue desse paciente revela elevação desproporcional da ureia com creatinina plasmática normal?",
        "alts": {
            "a": "Porque a digestão massiva de proteínas sanguíneas gera amônia absorvida pela veia porta e convertida em ureia no fígado.",
            "b": "Porque os rins passam a sintetizar creatinina a partir do oxigênio alveolar para compensar a perda hemática.",
            "c": "Porque o estômago absorve ureia diretamente das artérias coronárias através de canais de cloreto.",
            "d": "Porque a medula óssea suspende a produção de glóbulos brancos e libera ureia cristalina no plasma.",
            "e": "Porque a hemoglobina ferve no intestino delgado devido à temperatura elevada dos ácidos biliares."
        },
        "gab": "A",
        "res": "A sobrecarga de substrato proteico entérico amplia a síntese hepática de ureia sem falência renal primária.\n- **Etapa 1:** A digestão enzimática da grande massa de proteínas da hemoglobina e plasma retidos no intestino libera concentrações colossais de aminoácidos e amônia na circulação porta-hepática.\n- **Etapa 2:** O fígado metaboliza essa sobrecarga no ciclo da ureia, elevando expressivamente a concentração plasmática de ureia no sangue, enquanto a creatinina (derivada da massa muscular esquelética) permanece inalterada se a filtração estiver mantida."
    },
    {
        "enunciado": "A cetoacidose diabética é uma complicação grave do diabetes tipo 1 caracterizada por produção descontrolada de corpos cetônicos ácidos. De que maneira a diurese osmótica por glicosúria agrava o desequilíbrio hidroeletrolítico desse paciente?",
        "alts": {
            "a": "Promovendo a absorção passiva de cálcio nos alvéolos pulmonares e paralisando a respiração brônquica.",
            "b": "Arrastando água, sódio e potássio na urina, gerando desidratação hipovolêmica severa e distúrbios de potássio.",
            "c": "Bloqueando a secreção de ácido clorídrico gástrico e paralisando a circulação arterial do baço.",
            "d": "Convertendo a glicose em fibrina insolúvel que oclui mecanicamente a luz de ambos os ureteres.",
            "e": "Estimulando a proliferação de pneumócitos tipo II na bexiga urinária que alcalinizam a urina."
        },
        "gab": "B",
        "res": "A glicosúria maciça compromete a conservação hidroeletrolítica nos túbulos coletores.\n- **Etapa 1:** A carga filtrada de glicose que satura o transporte máximo impede a reabsorção osmótica de água, arrastando também íons sódio e potássio para a urina primária.\n- **Etapa 2:** A perda renal contínua de água e eletrólitos induz choque hipovolêmico grave, enquanto a espoliação de potássio combinada à acidose metabólica predispõe a arritmias cardíacas ventriculares potencialmente fatais."
    },
    {
        "enunciado": "O reflexo miccional é controlado de forma coordenada pelo sistema nervoso autônomo e somático. Como operam o músculo detrusor da bexiga e os esfíncteres uretrais interno e externo durante o ato voluntário da micção?",
        "alts": {
            "a": "O detrusor relaxa por estímulo simpático enquanto ambos os esfíncteres se contraem voluntariamente.",
            "b": "O músculo detrusor contrai por estímulo simpático e os esfíncteres fecham por ação parassimpática.",
            "c": "O estímulo parassimpático contrai o detrusor e relaxa o esfíncter interno, enquanto o esfíncter externo relaxa voluntariamente.",
            "d": "Ambos os esfíncteres e o músculo detrusor contraem simultaneamente para expulsar a urina por alta pressão.",
            "e": "O músculo detrusor paralisa-se e a urina sai exclusivamente por atração gravitacional passiva."
        },
        "gab": "C",
        "res": "A micção integra relaxamento esfincteriano voluntário e contração vesical autonômica.\n- **Etapa 1:** O enchimento vesical ativa mecanorreceptores da parede que disparam o reflexo parassimpático sacral, promovendo a contração coordenada do músculo liso detrusor e o relaxamento do esfíncter uretral interno (involuntário).\n- **Etapa 2:** Se o momento for socialmente apropriado, o córtex cerebral suspende a inibição motora sobre o nervo pudendo, relaxando o esfíncter uretral externo de musculatura estriada (voluntário) e permitindo o fluxo da urina."
    },
    {
        "enunciado": "Qual alteração no transporte de íons ocorre no túbulo contorcido distal sob ação do paratormônio (PTH) liberado pelas glândulas paratireoides em resposta à hipocalcemia?",
        "alts": {
            "a": "Aumento da excreção de cálcio na urina associado à retenção maciça de fosfato no plasma.",
            "b": "Inibição de todos os canais de sódio com paralisia da filtração glomerular.",
            "c": "Destruição dos receptores de aldosterona para impedir a retenção de líquidos na medula.",
            "d": "Aumento da reabsorção ativa de cálcio no túbulo distal e inibição da reabsorção de fosfato no túbulo proximal.",
            "e": "Conversão de fosfato em glicose por enzimas mitocondriais dos podócitos."
        },
        "gab": "D",
        "res": "O PTH eleva a calcemia estimulando a reabsorção renal de cálcio e promovendo fosfatúria.\n- **Etapa 1:** O PTH atua nas células do túbulo contorcido distal aumentando a expressão e abertura de canais apicais de cálcio e trocadores basolaterais, resgatando cálcio para o sangue.\n- **Etapa 2:** Simultaneamente, o PTH inibe os cotransportadores de sódio-fosfato no túbulo proximal, aumentando a excreção de fosfato na urina para evitar que o fosfato se ligue ao cálcio e precipite nos tecidos moles."
    },
    {
        "enunciado": "Em pacientes com cálculo renal (litíase urinária) ocluindo agudamente a junção ureteropélvica de um dos rins, por qual razão a dor em cólica nefrética é tão excruciante e o que ocorre com a filtração glomerular desse rim?",
        "alts": {
            "a": "O cálculo destrói os nervos somáticos cranianos paralisando os movimentos dos músculos oculares.",
            "b": "A oclusão causa espasmo da musculatura lisa e dilatação retrógrada da pelve; a alta contrapressão capsular anula a filtração.",
            "c": "O cálculo converte a urina em ácido sulfúrico concentrado que dissolve os ossos da bacia pélvica.",
            "d": "A urina retida entra em ebulição devido ao atrito com as paredes da artéria renal principal.",
            "e": "O rim contralateral para de funcionar por reflexo simpático gerando uremia fulminante imediata."
        },
        "gab": "B",
        "res": "A obstrução mecânica gera hiperdistensão das vias excretoras e eleva a contrapressão hidrostática tubular.\n- **Etapa 1:** A impactação do cálculo desencadeia ondas espasmódicas de contração na musculatura lisa ureteral e distensão retrógrada aguda da cápsula renal ricamente inervada por fibras nociceptivas, originando a cólica intensa.\n- **Etapa 2:** A estagnação eleva a pressão hidrostática na pelve e nos túbulos até atingir a cápsula de Bowman; quando a contrapressão capsular (PHC) supera a pressão capilar útil, a pressão efetiva de filtração colapsa, paralisando a TFG do rim afetado."
    },
    {
        "enunciado": "A insuficiência renal aguda por rabdomiólise ocorre após lesões musculares por esmagamento ou esforço físico extenuante. Qual proteína muscular liberada no plasma causa a toxicidade tubular e a obstrução do néfron?",
        "alts": {
            "a": "Miosina de cadeia leve solúvel em lipídios.",
            "b": "Mioglobina liberada das fibras musculares necróticas.",
            "c": "Queratina dura dos folículos capilares cutâneos.",
            "d": "Colágeno fibrilar tipo II das cartilagens elásticas.",
            "e": "Albumina sintetizada pelo retículo rugoso esplênico."
        },
        "gab": "B",
        "res": "A mioglobina livre filtra-se no glomérulo e precipita sob a acidez tubular.\n- **Etapa 1:** A destruição das fibras musculares esqueléticas extravasa grandes quantidades de mioglobina monomérica na circulação, superando a capacidade carreadora plasmática.\n- **Etapa 2:** Ao ser ultrafiltrada no glomérulo e concentrada no lúmen tubular ácido, a mioglobina precipita formando cilindros pigmentados obstrutivos e gerando estresse oxidativo direto nas células epiteliais tubulares, provocando necrose tubular aguda."
    },
    {
        "enunciado": "No tratamento da hipertensão arterial, os antagonistas dos receptores da aldosterona (como a espironolactona) são classificados como diuréticos poupadores de potássio. Por qual razão esse fármaco não causa hipocalemia como a furosemida?",
        "alts": {
            "a": "Porque bloqueia a reabsorção de sódio sem estimular a secreção de potássio nos ductos coletores.",
            "b": "Porque estimula a absorção intestinal de potássio através da mucosa do duodeno.",
            "c": "Porque destrói os canais de sódio nos neurônios motores somáticos da medula espinhal.",
            "d": "Porque converte os íons sódio da urina em íons cálcio por fusão nuclear biológica.",
            "e": "Porque impede a filtração glomerular de qualquer cátion monovalente no corpúsculo renal."
        },
        "gab": "A",
        "res": "A espironolactona inibe a ação da aldosterona sobre os trocadores iônicos distais.\n- **Etapa 1:** Ao competir com a aldosterona por seus receptores citoplasmáticos nas células principais, o fármaco reduz a síntese e abertura de canais apicais de sódio (ENaC).\n- **Etapa 2:** Sem a reabsorção eletrogênica de sódio que cria uma luz tubular eletronegativa, a força motriz para a secreção de íons potássio e prótons é anulada, promovendo natriurese suave sem espoliação de potássio (poupador de potássio)."
    },
    {
        "enunciado": "Qual é a base fisiológica da síndrome de secreção inapropriada de hormônio antidiurético (SIADH), frequentemente associada a tumores pulmonares secretores ectópicos?",
        "alts": {
            "a": "Ausência completa de aquaporinas gerando urina copiosa e hiperosmolaridade no sangue.",
            "b": "Destruição do endotélio renal por anticorpos monoclonais gerando perda de albumina.",
            "c": "Secreção autônoma contínua de ADH que causa retenção excessiva de água livre e hiponatremia hipotônica.",
            "d": "Inibição de renina com calcificação progressiva dos túbulos contorcidos proximais.",
            "e": "Aumento do débito cardíaco com elevação contínua da pressão arterial acima de 250 mmHg."
        },
        "gab": "C",
        "res": "A produção desregulada de ADH induz sobrecarga hídrica livre desproporcional.\n- **Etapa 1:** A secreção autônoma contínua de ADH (pelo tumor ou SNC) independe da osmolaridade plasmática, mantendo os ductos coletores renais permanentemente permeáveis à água.\n- **Etapa 2:** A reabsorção contínua de água livre expande o volume extracelular e dilui os solutos plasmáticos, culminando em hiponatremia dilucional severa com edema cerebral, sonolência e convulsões."
    },
    {
        "enunciado": "Por qual razão biológica a excreção de ácido úrico como principal resíduo nitrogenado em répteis e aves (organismos uricotélicos) representou uma adaptação evolutiva crítica à vida terrestre e à reprodução com ovos com casca?",
        "alts": {
            "a": "Porque o ácido úrico é gasoso e evapora através dos poros da casca do ovo sem deixar resíduos.",
            "b": "Porque o ácido úrico é altamente solúvel e exige dez litros de água por grama de nitrogênio eliminado.",
            "c": "Porque o ácido úrico transforma-se em alimento proteico consumido pelo embrião em desenvolvimento.",
            "d": "Porque o ácido úrico é pouco tóxico e insolúvel em água, precipitando como pasta sólida com mínima perda hídrica.",
            "e": "Porque o ácido úrico impede a formação de ossos no embrião permitindo que as aves tenham asas leves."
        },
        "gab": "D",
        "res": "A insolubilidade do ácido úrico permite sua estocagem segura no ovo e economia monumental de água.\n- **Etapa 1:** Em ovos amnióticos com casca calcária fechada, um resíduo solúvel e tóxico como a amônia ou a ureia acumular-se-ia no fluido embrionário até concentrações letais por intoxicação osmótica.\n- **Etapa 2:** O ácido úrico, sendo insolúvel e de baixíssima toxicidade, precipita como cristais sólidos no alantoide sem afetar a osmolaridade do embrião e permitindo que o animal economize quase 100% da água metabólica corporal."
    },
    {
        "enunciado": "Um paciente submetido a cirurgia abdominal prolongada recebe hidratação venosa excessiva com solução isotônica livre de potássio. Em resposta à expansão de volume extracelular, qual reflexo endócrino e renal atua para restabelecer a volemia normal?",
        "alts": {
            "a": "Aumento da distensão atrial -> liberação de ANP -> supressão de renina e aldosterona e aumento da natriurese e diurese.",
            "b": "Estimulação simpática -> aumento de renina e aldosterona -> retenção total de sódio nos rins.",
            "c": "Ativação de osmorreceptores hipotalâmicos -> secreção máxima de ADH -> fechamento das vias urinárias.",
            "d": "Proliferação de podócitos na pelve renal -> absorção de plasma pelos músculos intercostais.",
            "e": "Conversão de glicose em ureia no córtex renal -> cristalização da urina na bexiga."
        },
        "gab": "A",
        "res": "A hipervolemia aguda deflagra a via contrarreguladora atrial dos hormônios natriuréticos.\n- **Etapa 1:** O estiramento mecânico dos miócitos atriais decorrente do aumento do retorno venoso estimula a secreção imediata do Peptídeo Natriurético Atrial (ANP) na corrente sanguínea.\n- **Etapa 2:** O ANP inibe diretamente a secreção de renina no rim e de aldosterona na adrenal, enquanto dilata a arteríola aferente glomerular, aumentando a taxa de filtração e promovendo excreção torrencial de sódio e água na urina (natriurese de alívio)."
    }
]

def gerar_markdown():
    linhas = []
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Fisiologia Humana IV: Sistema Excretor, Arquitetura do Néfron, Fisiologia da Formação da Urina e Regulação Neuroendócrina da Osmorregulação"')
    linhas.append('ebook_fonte: "em-bio-c39-obj1-fisiologia-humana-excrecao-osmorregulacao.md"')
    linhas.append('habilidades: "EM13CNT101, EM13CNT202"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Fisiologia Humana IV — Sistema Excretor, Fisiologia Renal e Osmorregulação\n")

    linhas.append("## Nível Básico (Questões 1-20)\n")
    for idx, q in enumerate(QUESTOES[:20], 1):
        tag_id = f"q{idx:02d}"
        linhas.append(f"<!-- id: {tag_id} | tipo: multipla-escolha | habilidade: EM13CNT202 | dificuldade: basico | objeto: fisiologia-humana-excrecao-osmorregulacao -->")
        linhas.append(f"### Questão {idx}\n")
        linhas.append(f"{q['enunciado']}\n")
        for let in ['a', 'b', 'c', 'd', 'e']:
            linhas.append(f"{let}) {q['alts'][let]}")
        linhas.append(f"\n**Gabarito:** {q['gab']}")
        linhas.append(f"**Resolução:** {q['res']}\n")

    linhas.append("## Nível Intermediário (Questões 21-40)\n")
    for idx, q in enumerate(QUESTOES[20:40], 21):
        tag_id = f"q{idx:02d}"
        linhas.append(f"<!-- id: {tag_id} | tipo: multipla-escolha | habilidade: EM13CNT202 | dificuldade: intermediario | objeto: fisiologia-humana-excrecao-osmorregulacao -->")
        linhas.append(f"### Questão {idx}\n")
        linhas.append(f"{q['enunciado']}\n")
        for let in ['a', 'b', 'c', 'd', 'e']:
            linhas.append(f"{let}) {q['alts'][let]}")
        linhas.append(f"\n**Gabarito:** {q['gab']}")
        linhas.append(f"**Resolução:** {q['res']}\n")

    linhas.append("## Nível Difícil (Questões 41-60)\n")
    for idx, q in enumerate(QUESTOES[40:60], 41):
        tag_id = f"q{idx:02d}"
        linhas.append(f"<!-- id: {tag_id} | tipo: multipla-escolha | habilidade: EM13CNT202 | dificuldade: dificil | objeto: fisiologia-humana-excrecao-osmorregulacao -->")
        linhas.append(f"### Questão {idx}\n")
        linhas.append(f"{q['enunciado']}\n")
        for let in ['a', 'b', 'c', 'd', 'e']:
            linhas.append(f"{let}) {q['alts'][let]}")
        linhas.append(f"\n**Gabarito:** {q['gab']}")
        linhas.append(f"**Resolução Detalhada:**\n{q['res']}\n")

    linhas.append("## Referências\n")
    linhas.append("1. AIRES, Margarida de Mello. *Fisiologia*. 5. ed. Rio de Janeiro: Guanabara Koogan, 2018.")
    linhas.append("2. BERNE, Robert M.; LEVY, Matthew N.; KOEPPEN, Bruce M.; STANTON, Bruce A. *Fisiologia*. 6. ed. Rio de Janeiro: Elsevier, 2009.")
    linhas.append("3. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("4. GUYTON, Arthur C.; HALL, John E. *Tratado de Fisiologia Médica*. 13. ed. Rio de Janeiro: Elsevier, 2017.")
    linhas.append("5. SILVERTHORN, Dee Unglaub. *Fisiologia Humana: uma abordagem integrada*. 7. ed. Porto Alegre: Artmed, 2017.")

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
        print("[SUCESSO] Capítulo 39 homologado com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {resultado.returncode}")
        sys.exit(resultado.returncode)

if __name__ == "__main__":
    gerar_markdown()
    validar()

# -*- coding: utf-8 -*-
"""
Script de Recalibração Pedagógica - Biologia Ensino Médio
Capítulo 40: Fisiologia Humana V - Sistemas Nervoso e Endócrino
Adequação rigorosa à faixa etária de 15 a 17 anos (Padrão ENEM / Vestibulares).
Balanceamento perfeito: 12 A, 12 B, 12 C, 12 D, 12 E (ciclo A-B-C-D-E).
"""

import sys
import os
import subprocess

raw_questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20) — TEM QUE SER FÁCIL (1 passo cognitivo)
    # =========================================================================
    {
        "enunciado": "Qual é a principal diferença de velocidade e via de transmissão entre o sistema nervoso e o sistema endócrino no corpo humano?",
        "correta": "O sistema nervoso atua com impulsos eletroquímicos rápidos por neurônios, enquanto o endócrino lança hormônios no sangue.",
        "distratores": [
            "O sistema nervoso atua exclusivamente por hormônios proteicos transportados pelos vasos linfáticos torácicos.",
            "O sistema endócrino utiliza potenciais elétricos que saltam diretamente através das cartilagens articulares.",
            "O sistema nervoso regula apenas a digestão de lipídios e o endócrino comanda exclusivamente as contrações cardíacas.",
            "Ambos atuam na mesma velocidade através de sinapses elétricas espalhadas pelo plasma sanguíneo periférico."
        ],
        "res": "O sistema nervoso atua com respostas rápidas e pontuais por sinais eletroquímicos em neurônios, enquanto o sistema endócrino produz respostas mais lentas e duradouras via hormônios na circulação sanguínea."
    },
    {
        "enunciado": "Em um neurônio típico, qual região celular é especializada em captar estímulos vindos de outros neurônios ou receptores sensoriais?",
        "correta": "Os dendritos, prolongamentos curtos e ramificados do corpo celular.",
        "distratores": [
            "O axônio terminal recoberto por bainha de mielina espessa.",
            "O nódulo de Ranvier desprovido de membrana plasmática.",
            "A vesícula sináptica localizada no interior do núcleo celular.",
            "A cápsula conjuntiva que envolve as articulações sinoviais."
        ],
        "res": "Os dendritos são prolongamentos celulares curtos e ramificados especializados em captar sinais nervosos e conduzi-los em direção ao corpo celular."
    },
    {
        "enunciado": "A condução saltatória do impulso nervoso ocorre ao longo dos axônios graças à presença de qual estrutura lipídica?",
        "correta": "Bainha de mielina, com intervalos desprovidos de isolamento denominados nódulos de Ranvier.",
        "distratores": [
            "Cápsula de Bowman fibrosa rica em queratina insolúvel.",
            "Membrana basal colágena presente apenas nas células musculares.",
            "Ponte de hidrogênio fosfatada que conduz elétrons metálicos livres.",
            "Matriz óssea calcificada produzida por osteoblastos vizinhos."
        ],
        "res": "A bainha de mielina atua como isolante elétrico nos internódulos, forçando a corrente a saltar de nódulo em nódulo de Ranvier, aumentando muito a velocidade de condução."
    },
    {
        "enunciado": "O Sistema Nervoso Central (SNC) dos vertebrados é anatomicamente constituído por quais órgãos protegidos por ossos?",
        "correta": "Encéfalo (dentro do crânio) e medula espinhal (dentro da coluna vertebral).",
        "distratores": [
            "Nervos cranianos e medula óssea vermelha dos ossos longos.",
            "Gânglios periféricos e nervos motores dos membros inferiores.",
            "Tronco encefálico e plexo braquial sensitivo exclusivamente.",
            "Cerebelo e receptores táteis cutâneos da derme papilar."
        ],
        "res": "O encéfalo (protegido pela caixa craniana) e a medula espinhal (protegida pela coluna vertebral) formam o Sistema Nervoso Central."
    },
    {
        "enunciado": "O encéfalo e a medula espinhal são envolvidos e protegidos contra impactos e atritos por três membranas denominadas:",
        "correta": "Meninges: dura-máter, aracnoide e pia-máter.",
        "distratores": [
            "Miofibrilas: actina, miosina e troponina contráteis.",
            "Pleuras: parietal, visceral e diafragmática pulmonares.",
            "Mucosas: esofágica, estomacal e duodenal absortivas.",
            "Túnicas: íntima, média e adventícia vasculares."
        ],
        "res": "As meninges (dura-máter, aracnoide e pia-máter) revestem o SNC, e entre elas circula o líquido cefalorraquidiano (líquor), amortecendo impactos."
    },
    {
        "enunciado": "Qual divisão do sistema nervoso periférico prepara o corpo para situações de alerta, perigo ou estresse (reação de luta ou fuga)?",
        "correta": "Divisão simpática do sistema nervoso autônomo.",
        "distratores": [
            "Divisão parassimpática de repouso e digestão.",
            "Sistema nervoso somático voluntário motor.",
            "Córtex cerebral motor do lobo frontal.",
            "Vias piramidais da medula óssea vermelha."
        ],
        "res": "O sistema simpático estimula reações de alerta diante de perigo ou estresse, provocando taquicardia, dilatação pupilar (midríase) e broncodilatação."
    },
    {
        "enunciado": "A desaceleração dos batimentos cardíacos, a constrição das pupilas e o estímulo à motilidade gastrointestinal são coordenados pelo:",
        "correta": "Sistema nervoso autônomo parassimpático.",
        "distratores": [
            "Sistema nervoso simpático adrenérgico.",
            "Feixe corticoespinhal voluntário esquelético.",
            "Sistema neuroendócrino de alerta agudo.",
            "Centro motor voluntário dos músculos estriados."
        ],
        "res": "O sistema parassimpático atua em momentos de repouso e digestão, promovendo a conservação de energia, bradicardia e ativação gastrointestinal."
    },
    {
        "enunciado": "Em uma sinapse química comum, a informação é transmitida de um neurônio para o outro por meio de:",
        "correta": "Substâncias químicas mediadoras denominadas neurotransmissores.",
        "distratores": [
            "Hormônios esteroides de liberação lenta no plasma.",
            "Glóbulos brancos que englobam a fenda sináptica.",
            "Cristais de cálcio que formam pontes ósseas microscópicas.",
            "Fluxo contínuo de hemoglobina rica em oxigênio."
        ],
        "res": "Nas sinapses químicas, a chegada do impulso provoca a liberação de neurotransmissores (como acetilcolina) na fenda, sensibilizando a célula seguinte."
    },
    {
        "enunciado": "O reflexo patelar (reação de extensão da perna após batida leve no joelho) é classificado como reflexo medular porque:",
        "correta": "Ocorre de forma rápida e involuntária na medula, sem depender do córtex cerebral.",
        "distratores": [
            "Exige avaliação racional e decisão voluntária no cérebro.",
            "Depende da secreção de insulina pelas células pancreáticas.",
            "É executado unicamente por células ósseas sem ação nervosa.",
            "Necessita de aquecimento muscular prévio de trinta minutos."
        ],
        "res": "O arco reflexo medular gera respostas motoras rápidas e automáticas integradas na própria medula espinhal, sem esperar a interpretação consciente do cérebro."
    },
    {
        "enunciado": "Qual hormônio produzido pelas células beta do pâncreas reduz a taxa de glicose no sangue ao estimular sua entrada nas células?",
        "correta": "Insulina.",
        "distratores": [
            "Glucagon.",
            "Tiroxina (T4).",
            "Paratormônio (PTH).",
            "Adrenalina."
        ],
        "res": "A insulina é o hormônio hipoglicemiante que permite o transporte de glicose do sangue para as células e estimula o armazenamento de glicogênio no fígado e músculos."
    },
    {
        "enunciado": "Em períodos de jejum entre as refeições, qual hormônio pancreático atua estimulando o fígado a liberar glicose no sangue?",
        "correta": "Glucagon.",
        "distratores": [
            "Insulina.",
            "Calcitonina.",
            "Prolactina.",
            "Ocitocina."
        ],
        "res": "O glucagon é secretado pelas células alfa do pâncreas durante o jejum para quebrar o glicogênio hepático (glicogenólise), restabelecendo a glicemia basal."
    },
    {
        "enunciado": "A glândula tireoide, situada na base do pescoço, produz os hormônios T3 e T4, cuja principal função biológica é:",
        "correta": "Regular o ritmo do metabolismo basal e o consumo celular de oxigênio.",
        "distratores": [
            "Acelerar a formação de urina primária nos néfrons.",
            "Inibir o desenvolvimento dos caracteres sexuais secundários.",
            "Produzir ácido clorídrico durante as refeições no estômago.",
            "Bloquear a propagação de impulsos nos nervos sensitivos."
        ],
        "res": "T3 (tri-iodotironina) e T4 (tiroxina) aumentam a taxa de respiração celular e o metabolismo basal em praticamente todas as células corporais."
    },
    {
        "enunciado": "Qual elemento químico mineral da alimentação humana é indispensável para a síntese dos hormônios da tireoide (T3 e T4)?",
        "correta": "Iodo.",
        "distratores": [
            "Ferro.",
            "Cálcio.",
            "Magnésio.",
            "Zinco."
        ],
        "res": "O iodo é constituinte estrutural essencial de T3 e T4. Sua deficiência alimentar acarreta hipertrofia da tireoide (bócio endêmico)."
    },
    {
        "enunciado": "A hipófise é historicamente chamada de glândula mestra do organismo humano principalmente porque:",
        "correta": "Secreta hormônios tróficos que comandam o funcionamento de outras glândulas endócrinas.",
        "distratores": [
            "É o único órgão do corpo capaz de digerir açúcares e lipídios.",
            "Substitui o coração no bombeamento de hormônios pelo sangue.",
            "Produz todo o cálcio necessário para a sustentação do esqueleto.",
            "É formada exclusivamente por fibras musculares estriadas cardíacas."
        ],
        "res": "A hipófise secreta hormônios como TSH, ACTH, FSH e LH que coordenam a tireoide, as suprarrenais e as gônadas, além de secretar o hormônio do crescimento (GH)."
    },
    {
        "enunciado": "Qual hormônio produzido no hipotálamo e liberado pela neuroipófise estimula as contrações uterinas no parto e a ejeção de leite?",
        "correta": "Ocitocina.",
        "distratores": [
            "Melatonina.",
            "Aldosterona.",
            "Cortisol.",
            "Somatotropina (GH)."
        ],
        "res": "A ocitocina promove a contração do miométrio durante o parto e a ejeção de leite materno pela contração das células mioepiteliais mamárias."
    },
    {
        "enunciado": "O equilíbrio dos níveis de cálcio no sangue é controlado de maneira antagônica por quais dois hormônios?",
        "correta": "Calcitonina (que reduz o cálcio no sangue) e paratormônio (que eleva o cálcio no sangue).",
        "distratores": [
            "Insulina e glucagon.",
            "Adrenalina e acetilcolina.",
            "Tiroxina e melatonina.",
            "Prolactina e ocitocina."
        ],
        "res": "A calcitonina (tireoide) atua diminuindo o cálcio plasmático e depositando-o nos ossos; o paratormônio (paratireoides) atua retirando cálcio dos ossos e elevando a calcemia."
    },
    {
        "enunciado": "Diante de um susto ou perigo repentino, a medula das glândulas suprarrenais (adrenais) libera imediatamente no sangue:",
        "correta": "Adrenalina (epinefrina).",
        "distratores": [
            "Insulina de depósito.",
            "Ácido úrico em cristais.",
            "Hormônio luteinizante (LH).",
            "Pepsina gástrica inativa."
        ],
        "res": "A medula adrenal descarrega adrenalina e noradrenalina em situações de emergência, provocando taquicardia, elevação da pressão arterial e aumento da ventilação pulmonar."
    },
    {
        "enunciado": "Qual hormônio sexual produzido pelos testículos comanda o surgimento das características sexuais secundárias masculinas?",
        "correta": "Testosterona.",
        "distratores": [
            "Progesterona.",
            "Hormônio do crescimento.",
            "Calcitonina.",
            "Melatonina."
        ],
        "res": "A testosterona é o hormônio androgênico responsável pela maturação dos órgãos genitais, produção de espermatozoides, voz mais grave e aumento de pelos e massa muscular."
    },
    {
        "enunciado": "A baixa produção do hormônio do crescimento (somatotropina ou GH) pela adenoipófise na infância resulta no quadro de:",
        "correta": "Nanismo hipofisário com proporções corporais normais.",
        "distratores": [
            "Diabetes insípido com excesso de sede.",
            "Bócio com dilatação acentuada no pescoço.",
            "Gigantismo com crescimento descontrolado.",
            "Osteoporose por perda acelerada de ferro."
        ],
        "res": "A deficiência de GH antes do fechamento das epífises ósseas leva a baixa estatura proporcional (nanismo hipofisário)."
    },
    {
        "enunciado": "Qual hormônio produzido pela glândula pineal em ambientes escuros atua como regulador do ciclo de sono e vigília?",
        "correta": "Melatonina.",
        "distratores": [
            "Glucagon.",
            "Cortisol.",
            "Calcitonina.",
            "Tiroxina."
        ],
        "res": "A melatonina é produzida pela pineal na ausência de luz captada pela retina, promovendo a sonolência e o ajuste dos ritmos circadianos do corpo."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — DIFICULDADE MÉDIA (2 passos)
    # =========================================================================
    {
        "enunciado": "No neurônio em potencial de repouso (-70 mV), a diferença de cargas através da membrana plasmática é mantida por:",
        "correta": "Ação contínua da bomba de sódio-potássio ($Na^+/K^+$ ATPase) e saída passiva de potássio por canais de vazamento.",
        "distratores": [
            "Saída descontrolada de moléculas de DNA através da bicamada fosfolipídica.",
            "Difusão simples e rápida de íons de cálcio para o interior do núcleo axonal.",
            "Destruição de proteínas pelos lisossomos presentes na fenda sináptica.",
            "Entrada livre de íons sódio sem qualquer mecanismo de transporte ativo celular."
        ],
        "res": "A bomba de sódio-potássio expulsa 3 $Na^+$ e bombeia 2 $K^+$ para dentro com gasto de ATP; a saída de $K^+$ por canais de vazamento consolida a negatividade interna de repouso."
    },
    {
        "enunciado": "Quando o axônio recebe um estímulo que atinge o limiar de excitação, ocorre a fase de despolarização decorrente de:",
        "correta": "Abertura rápida de canais de sódio dependentes de voltagem com entrada maciça de íons $Na^+$.",
        "distratores": [
            "Fechamento completo de todos os canais iônicos e parada da bomba de sódio.",
            "Saída repentina de ânions orgânicos e fosfatos para o fluido extracelular.",
            "Destruição imediata da mielina pelas mitocôndrias presentes no corpo celular.",
            "Fusão espontânea das vesículas de neurotransmissores com o núcleo neuronal."
        ],
        "res": "Ao atingir o limiar (~ -55 mV), os canais de $Na^+$ voltagem-dependentes se abrem, permitindo entrada rápida de sódio a favor do gradiente eletroquímico, invertendo o potencial para cerca de +30 mV."
    },
    {
        "enunciado": "A fase de repolarização da membrana neuronal, que restaura a negatividade no interior do axônio, ocorre por causa da:",
        "correta": "Abertura de canais de potássio voltagem-dependentes, permitindo a saída de íons $K^+$ da célula.",
        "distratores": [
            "Entrada maciça de ânions cloreto impulsionada por quebra direta de lipídios.",
            "Neutralização de todas as cargas elétricas intracelulares pelo oxigênio venoso.",
            "Absorção instantânea de moléculas de glicose pelos nódulos de Ranvier.",
            "Inversão espontânea das propriedades químicas das cabeças de fosfato da membrana."
        ],
        "res": "Após a despolarização, canais de $Na^+$ se inativam e canais de $K^+$ se abrem; a saída rápida de íons $K^+$ faz o potencial intracelular retornar aos valores negativos de repouso."
    },
    {
        "enunciado": "Por que a condução do impulso nervoso em fibras mielinizadas consome menos energia metabólica (ATP) do que em fibras desmielinizadas?",
        "correta": "Porque o bombeamento iônico restaurador pela bomba $Na^+/K^+$ restringe-se apenas às regiões dos nódulos de Ranvier.",
        "distratores": [
            "Porque as fibras mielinizadas produzem seu próprio oxigênio por quimiossíntese celular.",
            "Porque os axônios sem mielina destroem seus próprios estoques de carboidratos basais.",
            "Porque a mielina elimina completamente a necessidade de qualquer canal de sódio ou potássio.",
            "Porque os nódulos de Ranvier contêm clorofila capaz de sintetizar trifosfato de adenosina."
        ],
        "res": "Como o potencial de ação salta de um nódulo de Ranvier para outro, apenas pequenas frações da membrana sofrem fluxo iônico; assim, menos íons precisam ser bombeados de volta com gasto de ATP."
    },
    {
        "enunciado": "Anestésicos locais comuns (como a lidocaína usada em procedimentos odontológicos) bloqueiam a sensação de dor porque:",
        "correta": "Bloqueiam os canais de sódio voltagem-dependentes, impedindo a geração do potencial de ação nas fibras da dor.",
        "distratores": [
            "Degradam fisicamente os nervos cranianos de forma irreversível e permanente.",
            "Aumentam a velocidade de condução da dor para cansar os receptores sensitivos.",
            "Destroem a circulação arterial gengival impedindo a passagem de glóbulos vermelhos.",
            "Neutralizam todas as moléculas de glicose do sangue que banha a cavidade oral."
        ],
        "res": "A lidocaína oclui os canais de $Na^+$ voltagem-dependentes nos axônios sensitivos; sem influxo de sódio, não há despolarização e a mensagem de dor não trafega até o cérebro."
    },
    {
        "enunciado": "Na fenda neuromuscular, a enzima acetilcolinesterase cumpre um papel fisiológico essencial porque:",
        "correta": "Degrada a acetilcolina na fenda sináptica, interrompendo o estímulo e permitindo o relaxamento muscular.",
        "distratores": [
            "Sintetiza novas moléculas de glicogênio diretamente no interior das miofibrilas.",
            "Transforma a acetilcolina em adrenalina para manter o coração sob batimentos acelerados.",
            "Bloqueia a entrada de oxigênio nas mitocôndrias da placa motora esquelética.",
            "Estimula a divisão mitótica das células musculares maduras após o término da corrida."
        ],
        "res": "Ao hidrolisar a acetilcolina em acetato e colina, a acetilcolinesterase encerra a ativação dos receptores da placa motora, possibilitando que o músculo relaxe."
    },
    {
        "enunciado": "Determinados defensivos agrícolas organofosforados inibem a enzima acetilcolinesterase. A intoxicação grave por esses compostos causa:",
        "correta": "Contração muscular contínua e espasmos involuntários (tetania), podendo levar à asfixia por paralisia respiratória espástica.",
        "distratores": [
            "Flacidez muscular completa e imediata pela ausência total de qualquer neurotransmissor.",
            "Destruição imediata dos ossos longos do corpo com perda de massa calcificada.",
            "Queda da temperatura corporal a níveis próximos de zero absoluto por falta de atrito.",
            "Dilatação permanente dos brônquios impedindo o ar atmosférico de sair dos pulmões."
        ],
        "res": "Sem a acetilcolinesterase ativa, a acetilcolina permanece acumulada na fenda sináptica, estimulando ininterruptamente os receptores musculares e gerando contrações tetânicas asfixiantes."
    },
    {
        "enunciado": "Uma hora após uma refeição balanceada contendo pães e frutas, o perfil hormonal e metabólico esperado no sangue é:",
        "correta": "Elevação da glicemia e da secreção de insulina, acompanhada de inibição da secreção de glucagon.",
        "distratores": [
            "Queda da glicemia abaixo do normal e elevação imediata dos níveis basais de glucagon.",
            "Aumento exclusivo de glucagon com bloqueio completo de todos os receptores insulínicos.",
            "Diminuição paralela de insulina e glucagon até níveis indetectáveis no plasma corporal.",
            "Elevação maciça de calcitonina provocando o fechamento das artérias coronárias no peito."
        ],
        "res": "A absorção intestinal de glicose eleva a glicemia; o pâncreas responde liberando insulina (para captação e reserva tecidual) e reduzindo o glucagon."
    },
    {
        "enunciado": "O Diabetes Mellitus Tipo 1 se distingue fisiologicamente do Diabetes Mellitus Tipo 2 pelo fato de que o Tipo 1 decorre de:",
        "correta": "Destruição autoimune das células beta pancreáticas, provocando deficiência absoluta na produção de insulina.",
        "distratores": [
            "Resistência progressiva dos tecidos à insulina relacionada principalmente à obesidade e sedentarismo.",
            "Consumo excessivo de sal de cozinha que sobrecarrega os ductos excretores dos néfrons.",
            "Falta congênita de receptores de glucagon nos hepatócitos e adipócitos viscerais.",
            "Destruição dos neurônios sensitivos motores da medula espinhal lombar e sacral."
        ],
        "res": "O Tipo 1 é uma doença autoimune onde o sistema imunológico destrói as células beta do pâncreas, tornando o organismo dependente de insulina exógena."
    },
    {
        "enunciado": "A glicosúria (presença de glicose na urina) observada em pacientes com diabetes descompensado acontece porque:",
        "correta": "A concentração de glicose no sangue supera a capacidade máxima de reabsorção dos transportadores renais no túbulo proximal.",
        "distratores": [
            "Os rins passam a sintetizar glicose de forma autônoma para equilibrar a ureia do sangue.",
            "A bexiga urinária absorve proteínas plasmáticas e as converte quimicamente em sacarose.",
            "O glomérulo renal impede a passagem de água, filtrando unicamente cristais de açúcar puro.",
            "A insulina passa a ser excretada na urina juntamente com o glucagon hepático inativo."
        ],
        "res": "Quando a glicemia ultrapassa o limiar renal (~180 mg/dL), a carga filtrada satura os transportadores cotransportadores de sódio-glicose (SGLT2), e o excedente é excretado na urina."
    },
    {
        "enunciado": "O bócio endêmico caracterizado pelo aumento de volume da glândula tireoide em regiões com carência alimentar de iodo é provocado por:",
        "correta": "Hipersecreção de TSH pela hipófise decorrente da falta de feedback negativo de T3 e T4, estimulando a tireoide a crescer.",
        "distratores": [
            "Excesso de ferro que substitui as proteínas do colo tireoidiano por depósitos metálicos.",
            "Infiltração de bile hepática no pescoço devido ao fechamento do ducto colédoco biliar.",
            "Destruição completa das paratireoides por falta de exposição solar nos membros superiores.",
            "Aumento da síntese de adrenalina que se deposita fisicamente na parte anterior do pescoço."
        ],
        "res": "Sem iodo, a síntese de T3 e T4 fica comprometida. A ausência desses hormônios retira o freio inibitório sobre a adenoipófise, que libera altos níveis de TSH, estimulando a proliferação do tecido tireoidiano."
    },
    {
        "enunciado": "Um paciente que relata cansaço crônico, ganho de peso inexplicado, lentidão de raciocínio, sensação de frio constante e pele ressecada provavelmente sofre de:",
        "correta": "Hipotireoidismo, que reduz a atividade metabólica global e o gasto energético basal das células.",
        "distratores": [
            "Hipertireoidismo primário associado à superprodução acelerada de calor corporal e suor.",
            "Diabetes insípido com excessiva perda de sais de cálcio através da bexiga urinária.",
            "Superprodução de adrenalina com taquicardia constante e emagrecimento rápido sem dieta.",
            "Excesso crônico de ocitocina com retenção generalizada de água e sódio nas pernas."
        ],
        "res": "A baixa produção de T3 e T4 reduz a taxa respiratória celular e o consumo calórico basal, provocando letargia, ganho de peso, intolerância ao frio e edema."
    },
    {
        "enunciado": "Quando os níveis de cálcio no sangue caem abaixo da faixa saudável (hipocalcemia), o organismo responde imediatamente por meio de:",
        "correta": "Liberação de paratormônio (PTH) pelas paratireoides, estimulando a retirada de cálcio dos ossos e a reabsorção renal.",
        "distratores": [
            "Secreção intensa de calcitonina pela tireoide para prender o cálcio restante nos dentes.",
            "Transformação hepática de glicose em fosfato de cálcio insolúvel na veia porta hepática.",
            "Eliminação urinária acelerada de cálcio e magnésio para limpar o sangue descalcificado.",
            "Produção de glóbulos brancos na medula óssea para substituir os íons minerais faltantes."
        ],
        "res": "O PTH eleva a calcemia estimulando osteoclastos a reabsorver osso, aumentando a retenção tubular renal de cálcio e estimulando a síntese de vitamina D ativa nos rins."
    },
    {
        "enunciado": "Qual é a principal distinção operacional entre os mecanismos de retroalimentação (feedback) negativo e positivo no corpo humano?",
        "correta": "O feedback negativo restabelece o equilíbrio opondo-se ao desvio inicial, enquanto o positivo amplifica e intensifica a resposta.",
        "distratores": [
            "O feedback negativo paralisa de imediato o coração, enquanto o positivo acelera os rins.",
            "O feedback positivo sempre causa lesões permanentes aos tecidos, sendo uma condição doentia.",
            "O feedback negativo ocorre apenas nos ossos e o positivo ocorre exclusivamente no encéfalo.",
            "Ambos mantêm a concentração das substâncias corporais perfeitamente imutáveis no tempo."
        ],
        "res": "O feedback negativo reverte alterações e restaura a homeostase (como no controle glicêmico); o feedback positivo intensifica a alteração até atingir um desfecho (como nas contrações do parto)."
    },
    {
        "enunciado": "Ao espetar acidentalmente o dedo em uma roseira, a mão é recolhida antes de sentirmos dor consciente. Isso ocorre porque o arco reflexo medular:",
        "correta": "Integra a via sensitiva e motora diretamente na substância cinzenta da medula, agilizando a resposta de fuga.",
        "distratores": [
            "Utiliza ondas de pensamento telepático do cérebro para mover os dedos a distância.",
            "Opera exclusivamente pelos ossos da mão sem qualquer participação de neurônios motores.",
            "Destrói o espinho quimicamente pela emissão de enzimas pelas glândulas sudoríparas.",
            "Ocorre após a dor chegar ao cérebro e este enviar comandos voluntários conscientes."
        ],
        "res": "O estímulo nociceptivo faz sinapse com interneurônios e neurônios motores na medula espinhal, deflagrando o reflexo de flexão frações de segundo antes de o impulso atingir o córtex sensitivo."
    },
    {
        "enunciado": "Assinale a alternativa que associa de maneira CORRETA a glândula, o hormônio produzido e seu principal efeito fisiológico:",
        "correta": "Medula adrenal — Adrenalina — Taquicardia, broncodilatação e mobilização de glicose para emergências.",
        "distratores": [
            "Córtex adrenal — Insulina — Redução dos níveis de glicose no sangue venoso após as refeições.",
            "Paratireoides — Calcitonina — Redução acelerada da taxa de cálcio plasmático nos jovens.",
            "Tireoide — Glucagon — Quebra do glicogênio estocado nos hepatócitos durante o sono.",
            "Neuroipófise — Hormônio do crescimento (GH) — Alongamento longitudinal dos ossos longos."
        ],
        "res": "A medula das suprarrenais secreta adrenalina, que atua no sistema cardiovascular e respiratório preparando o organismo para o estresse físico e fuga."
    },
    {
        "enunciado": "A ingestão de café reduz a sonolência e eleva o estado de alerta. No cérebro, a cafeína atua principalmente:",
        "correta": "Bloqueando competitivamente os receptores de adenosina, substância neuromoduladora promotora do sono.",
        "distratores": [
            "Destruindo de maneira definitiva os dendritos dos neurônios do córtex motor voluntário.",
            "Neutralizando todas as reservas de glicogênio armazenadas no interior das meninges.",
            "Substituindo a água do líquido cefalorraquidiano por óleos lipídicos energéticos puros.",
            "Inibindo a síntese de hemoglobina no interior das hemácias do sangue cerebral periférico."
        ],
        "res": "A adenosina acumula-se ao longo da vigília, ativando receptores que promovem sonolência; a cafeína compete por esses mesmos receptores sem ativá-los, mantendo a vigília."
    },
    {
        "enunciado": "Indivíduos sob efeito de intoxicação alcoólica aguda apresentam perda de equilíbrio, andar trôpego e imprecisão motora. A estrutura cerebral afetada é:",
        "correta": "O cerebelo, encarregado da coordenação motora fina, tônus muscular e manutenção do equilíbrio postural.",
        "distratores": [
            "O bulbo raquidiano, responsável unicamente pelo armazenamento da memória de curto prazo.",
            "A adenoipófise, que coordena diretamente as contrações voluntárias das pernas e braços.",
            "O corpo caloso, encarregado da digestão mecânica de proteínas durante a caminhada ereta.",
            "A medula óssea vermelha, que controla o ritmo de reflexos involuntários do calcanhar."
        ],
        "res": "O cerebelo integra informações proprioceptivas e vestibulares para harmonizar movimentos e sustentar o equilíbrio corporal; sua depressão pelo álcool prejudica a coordenação motora."
    },
    {
        "enunciado": "Durante períodos de estresse emocional prolongado por semanas consecutivas, o hormônio glicocorticoide predominante no sangue é:",
        "correta": "Cortisol, secretado pelo córtex das suprarrenais sob estímulo crônico do hormônio hipofisário ACTH.",
        "distratores": [
            "Insulina, secretada pelas células delta das ilhotas pancreáticas para elevar a glicemia.",
            "Calcitonina, secretada pela pineal em resposta a choques térmicos corporais externos.",
            "Ocitocina, secretada pelos testículos para reduzir a pressão arterial e induzir o repouso.",
            "Tiroxina T3, secretada exclusivamente pelos vasos sanguíneos da parede estomacal."
        ],
        "res": "O cortisol é o principal glicocorticoide secretado pelo córtex adrenal sob controle do ACTH; atua na mobilização de reservas energéticas e tem efeito imunossupressor no estresse crônico."
    },
    {
        "enunciado": "O hábito de utilizar celulares e telas digitais brilhantes na cama antes de dormir atrasa o início do sono porque a luz azul:",
        "correta": "Estimula a retina e sinaliza ao hipotálamo para suprimir a produção de melatonina pela glândula pineal.",
        "distratores": [
            "Queima as células receptoras da retina provocando perda permanente da audição noturna.",
            "Força a tireoide a produzir glucagon que transforma o suor em cristais secos de açúcar.",
            "Interrompe a circulação sanguínea no encéfalo paralisando os batimentos cardíacos normais.",
            "Converte toda a água do humor vítreo dos olhos em ácido clorídrico irritante para as vias."
        ],
        "res": "Células ganglionares da retina sensíveis à luz azul informam o núcleo supraquiasmático do hipotálamo, que inibe a síntese de melatonina pela glândula pineal, adiando a sonolência."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — SCAFFOLDING ETAPA 1 E ETAPA 2
    # =========================================================================
    {
        "enunciado": "A toxina botulínica produzida pela bactéria Clostridium botulinum causa paralisia flácida e risco de morte. Como ela impede a contração muscular?",
        "correta": "Cliva proteínas de fusão vesicular, impedindo a exocitose de acetilcolina na fenda da placa motora.",
        "distratores": [
            "Destrói os canais de potássio na membrana muscular, causando hiperpolarização letal permanente.",
            "Acelera a recaptação de cálcio nos dendritos motores impedindo a propagação de potenciais.",
            "Provoca a contração contínua e espástica das fibras ao quebrar a enzima acetilcolinesterase.",
            "Oxida as moléculas de mioglobina das hemácias impedindo o suprimento de oxigênio pulmonar."
        ],
        "res": "A toxina botulínica atua no terminal pré-sináptico da junção neuromuscular.\n- **Etapa 1:** A toxina cliva enzimaticamente o complexo proteico SNARE responsável pela ancoragem das vesículas de neurotransmissores à membrana pré-sináptica.\n- **Etapa 2:** Sem ancoragem e fusão vesicular, a acetilcolina não é liberada na fenda sináptica; assim, a fibra muscular não é despolarizada e permanece relaxada em paralisia flácida."
    },
    {
        "enunciado": "Em um experimento de eletrofisiologia, aplicou-se tetrodotoxina (TTX do peixe-baiacu) sobre um axônio de vertebrado. Qual alteração é observada no potencial de ação?",
        "correta": "Bloqueio total do potencial de ação por impedimento do influxo de íons $Na^+$ através de canais voltagem-dependentes.",
        "distratores": [
            "Aceleração extrema da velocidade de propagação do impulso pela abertura permanente de canais de sódio.",
            "Despolarização contínua com inversão do potencial de membrana para valores superiores a cem milivolts.",
            "Ruptura física da bicamada fosfolipídica do axônio com liberação de enzimas lisossômicas no banho.",
            "Aumento exclusivo na taxa de filtração de potássio sem qualquer impacto sobre a voltagem celular."
        ],
        "res": "A tetrodotoxina (TTX) atua com alta especificidade sobre os canais iônicos de membrana.\n- **Etapa 1:** A deflagração do potencial de ação depende da abertura rápida de canais de $Na^+$ voltagem-dependentes em resposta ao estímulo limiar.\n- **Etapa 2:** A TTX liga-se ao poro externo desses canais bloqueando fisicamente o influxo de $Na^+$; assim, a despolarização é abolida e o impulso não é disparado."
    },
    {
        "enunciado": "Em uma curva glicêmica de duas horas após sobrecarga oral de glicose, um indivíduo manteve taxa glicêmica de 230 mg/dL. Qual defeito fisiológico explica esse resultado?",
        "correta": "Incapacidade de captar glicose circulante para o meio intracelular por falta ou resistência tecidual à ação da insulina.",
        "distratores": [
            "Destruição autoimune de todas as células do fígado com perda total da capacidade de formar bile.",
            "Excesso de quebra intestinal de amido gerado por superprodução crônica de saliva e suco gástrico.",
            "Parada da absorção de aminoácidos musculares mediada por níveis excessivos de hormônio GH.",
            "Infiltração de glicose pura no interior do líquido cefalorraquidiano com sobrecarga nas meninges."
        ],
        "res": "Em condições fisiológicas normais, a glicemia retorna para menos de 140 mg/dL após duas horas.\n- **Etapa 1:** A insulina promove o recrutamento de vesículas contendo transportadores GLUT-4 para a superfície de miócitos e adipócitos, recolhendo a glicose do sangue.\n- **Etapa 2:** A permanência de níveis superiores a 200 mg/dL evidencia deficiência na síntese de insulina (Diabetes Tipo 1) ou falha na via de sinalização do receptor (Diabetes Tipo 2)."
    },
    {
        "enunciado": "A injeção intravenosa de hormônio tireoestimulante (TSH) exógeno eleva as taxas de T3 e T4, mas suprime a secreção hipofisária de TSH. Por que isso acontece?",
        "correta": "Porque os níveis elevados de T3 e T4 exercem retroalimentação negativa sobre as células tireotróficas da adenoipófise.",
        "distratores": [
            "Porque o TSH exógeno queima fisicamente as células secretoras da hipófise anterior em minutos.",
            "Porque os hormônios tireoidianos convertem o TSH circulante em glicose para suprir as hemácias.",
            "Porque a carência de iodo induzida pelos hormônios bloqueia o fluxo de sangue para a cabeça.",
            "Porque o hipotálamo identifica o TSH exógeno como um vírus patogênico e o digere por fagocitose."
        ],
        "res": "O funcionamento do eixo hipotálamo-hipófise-tireoide é controlado por feedback negativo.\n- **Etapa 1:** O TSH estimula os folículos da tireoide a captar iodo e secretar os hormônios metabólicos T3 e T4 na corrente sanguínea.\n- **Etapa 2:** O aumento de T3 e T4 atinge o hipotálamo e a hipófise, ligando-se a receptores nucleares que diminuem a expressão e a liberação de TRH e de TSH endógeno."
    },
    {
        "enunciado": "Durante um teste de corrida intensa em esteira, como o sistema nervoso autônomo regula a irrigação dos músculos esqueléticos e das vísceras abdominais?",
        "correta": "O simpático provoca vasodilatação nos vasos dos músculos ativos e vasoconstrição nos vasos esplâncnicos e viscerais.",
        "distratores": [
            "O parassimpático dilata as artérias gástricas e fecha os capilares sanguíneos dos membros inferiores.",
            "Ambos os leitos vasculares sofrem contração estrita para manter todo o volume de sangue no cérebro.",
            "A adrenalina bloqueia os batimentos cardíacos para evitar elevação perigosa da pressão muscular.",
            "O fluxo de sangue para os músculos em exercício é reduzido a zero para prevenir a fermentação lática."
        ],
        "res": "O sistema cardiovascular ajusta o fluxo sanguíneo em resposta à demanda do exercício.\n- **Etapa 1:** A estimulação simpática adrenérgica via receptores beta-2 promove vasodilatação no leito arterial da musculatura esquelética em atividade física intensa.\n- **Etapa 2:** Concomitantemente, a ativação de receptores alfa-1 promove vasoconstrição nas artérias do trato digestório, redistribuindo o débito cardíaco aos tecidos demandantes de oxigênio."
    },
    {
        "enunciado": "Se um procedimento cirúrgico remover inadvertidamente as quatro glândulas paratireoides de um indivíduo, qual complicação aguda ele enfrentará?",
        "correta": "Hipocalcemia aguda e espasmos musculares dolorosos (tetania) devido à hiperexcitabilidade de membranas neuronais e musculares.",
        "distratores": [
            "Hipercalcemia maciça com mineralização e endurecimento prematuro de todas as artérias do corpo.",
            "Elevação extrema da taxa de glicose com eliminação de urina espessa carregada de amido puro.",
            "Queda imediata da temperatura corporal interna decorrente da paralisação dos vasos capilares.",
            "Dilatação desmedida das caixas ósseas com gigantismo progressivo nos membros superiores e inferiores."
        ],
        "res": "O paratormônio (PTH) é estritamente indispensável para a manutenção dos níveis plasmáticos de cálcio.\n- **Etapa 1:** A retirada das paratireoides cessa a produção de PTH, levando a uma queda brusca do cálcio sérico por falta de mobilização óssea e perda urinária continuada.\n- **Etapa 2:** A hipocalcemia despolariza parcialmente o potencial de repouso das membranas excitáveis, tornando os nervos e músculos instáveis e disparando espasmos musculares (tetania)."
    },
    {
        "enunciado": "Por que o impulso nervoso caminha ao longo de um axônio em sentido exclusivamente unidirecional, do corpo celular para as ramificações terminais?",
        "correta": "Devido ao período refratário absoluto dos canais de sódio voltagem-dependentes na porção que acabou de despolarizar.",
        "distratores": [
            "Porque os dendritos produzem enzimas de repulsão eletrostática que expulsam qualquer corrente elétrica.",
            "Porque a bainha de mielina possui poros químicos que só permitem a passagem de elétrons em direção ao sul.",
            "Porque o núcleo celular consome todas as cargas positivas do citoplasma impedindo seu retorno físico.",
            "Porque a bomba de sódio-potássio trabalha unicamente no interior das mitocôndrias terminais do axônio."
        ],
        "res": "A condução do potencial de ação segue uma direção anatômica irreversível no organismo vivo.\n- **Etapa 1:** Imediatamente após a despolarização, os canais de $Na^+$ voltagem-dependentes entram em conformação inativada e temporariamente inexcitável (período refratário).\n- **Etapa 2:** Como a membrana retrograda não pode reabrir seus canais de sódio, as correntes locais só conseguem atingir o limiar no segmento adiante, forçando a propagação anterógrada."
    },
    {
        "enunciado": "Durante uma trilha longa em um dia muito quente sem água disponível, como o organismo atua por vias endócrinas para evitar a queda da pressão arterial?",
        "correta": "Libera mais ADH (para reabsorver água no ducto coletor) e aldosterona (para reabsorver sódio e água no néfron distal).",
        "distratores": [
            "Secreta glucagon e insulina em grandes quantidades para diluir as excretas nitrogenadas nos túbulos.",
            "Aumenta a secreção de calcitonina para forçar a bexiga a transformar urina em água potável pura.",
            "Estimula a medula adrenal a secretar ocitocina e prolactina para reter sais de ferro nas artérias.",
            "Bloqueia a síntese de hormônios pela adenoipófise para interromper completamente a respiração celular."
        ],
        "res": "A privação hídrica severa ativa os dois grandes eixos hormonais de osmorregulação.\n- **Etapa 1:** A desidratação eleva a osmolaridade plasmática, estimulando os osmorreceptores a secretar ADH pela neuroipófise, promovendo a retenção renal de água livre.\n- **Etapa 2:** A redução da volemia estimula a liberação de renina e aldosterona pelo córtex adrenal, retendo íons sódio e sustentando o volume circulante e a pressão arterial."
    },
    {
        "enunciado": "Antidepressivos inibidores seletivos da recaptação de serotonina (ISRS) melhoram sintomas depressivos ao interferir na transmissão sináptica porque:",
        "correta": "Bloqueiam os transportadores pré-sinápticos de recaptação, prolongando o tempo de ação da serotonina na fenda sináptica.",
        "distratores": [
            "Destroem de forma definitiva as membranas das células vizinhas para isolar os circuitos neurais da tristeza.",
            "Aceleram a síntese de mielina nas áreas periféricas do encéfalo impedindo o consumo de neurotransmissores.",
            "Injetam serotonina vegetal diretamente no interior do núcleo de todos os neurônios corticais do cérebro.",
            "Neutralizam a ação da enzima acetilcolinesterase na musculatura esquelética dos membros superiores."
        ],
        "res": "Os medicamentos ISRS atuam modulando a neurotransmissão química nas vias serotoninérgicas centrais.\n- **Etapa 1:** Após a liberação na fenda sináptica, a serotonina normalmente é retirada da fenda por proteínas transportadoras pré-sinápticas de recaptação celular.\n- **Etapa 2:** O bloqueio desses transportadores pelos ISRS faz o neurotransmissor persistir na fenda por mais tempo, aumentando a ativação dos receptores pós-sinápticos e modulando o humor."
    },
    {
        "enunciado": "O hormônio leptina (produzido pelo tecido adiposo) e a grelina (produzida no estômago vazio) atuam sobre o hipotálamo controlando o balanço calórico. Seus papéis são:",
        "correta": "A grelina atua sinalizando a necessidade de alimento (estimula o apetite) e a leptina atua sinalizando saciedade energética.",
        "distratores": [
            "A leptina estimula o apetite de forma descontrolada enquanto a grelina paralisa a digestão de carboidratos.",
            "Ambos os hormônios atuam exclusivamente diminuindo a absorção de glicose pelos vasos do cólon sigmoide.",
            "A grelina dissolve a gordura nas artérias do fígado e a leptina secreta ácido clorídrico no estômago.",
            "Ambos os hormônios paralisam totalmente o fluxo sanguíneo em direção ao córtex motor frontal cerebral."
        ],
        "res": "A ingestão alimentar é regulada por centros hipotalâmicos de fome e saciedade.\n- **Etapa 1:** A grelina é liberada pelas células da mucosa do estômago vazio e estimula neurônios hipotalâmicos a disparar a sensação de apetite e busca por comida.\n- **Etapa 2:** A leptina, sintetizada pelos adipócitos proporcionalmente à massa gorda acumulada, atua inibindo neurônios estimuladores da fome e ativando vias promotoras de saciedade."
    },
    {
        "enunciado": "Por que o consumo crônico e excessivo de cloreto de sódio (sal de cozinha) predispõe indivíduos ao desenvolvimento de hipertensão arterial sistêmica?",
        "correta": "O excesso de sódio eleva a osmolaridade do líquido extracelular, atraindo água e estimulando a liberação de ADH, aumentando a volemia.",
        "distratores": [
            "O sódio reage quimicamente com os ossos dos quadris gerando gás metano que obstrui as artérias coronárias.",
            "O sal dissolve a bainha de mielina dos nervos sensitivos motores, impedindo o controle do esfíncter vesical.",
            "O excesso de íons cloreto neutraliza todo o oxigênio transportado pelas hemácias nas veias hepáticas.",
            "O sódio é convertido em gordura saturada pelo pâncreas gerando placas rígidas de aterosclerose em minutos."
        ],
        "res": "A osmorregulação e a hemodinâmica corporal estão intrinsecamente conectadas.\n- **Etapa 1:** O excesso de sódio retido no sangue atrai água dos compartimentos intracelulares e ativa os osmorreceptores do hipotálamo.\n- **Etapa 2:** O estímulo contínuo à sede e à secreção de hormônio antidiurético (ADH) expande o volume do líquido intravascular (hipervolemia), elevando cronicamente a pressão arterial."
    },
    {
        "enunciado": "Após 36 horas sem ingestão de alimento, quando as reservas hepáticas de glicogênio estão esgotadas, como o organismo mantém a glicemia cerebral?",
        "correta": "O glucagon e o cortisol estimulam a gliconeogênese hepática a partir de aminoácidos musculares, glicerol e lactato.",
        "distratores": [
            "Os neurônios passam a utilizar oxigênio atmosférico inalado diretamente como combustível metabólico primário.",
            "O baço quebra glóbulos vermelhos velhos e sintetiza glicose pura a partir de suas moléculas de ferro.",
            "O pâncreas passa a secretar insulina pura na urina para recuperar carboidratos pela bexiga.",
            "A tireoide consome todo o iodo armazenado na faringe transformando-o em sacarose metabólica de reserva."
        ],
        "res": "Durante o jejum avançado, a manutenção dos tecidos dependentes de glicose requer a via gliconeogênica.\n- **Etapa 1:** O esgotamento do glicogênio hepático leva à elevação de glucagon e cortisol, que mobilizam glicerol do tecido adiposo e aminoácidos do catabolismo proteico muscular.\n- **Etapa 2:** O fígado capta esses precursores não glicídicos e realiza a gliconeogênese, produzindo e liberando novas moléculas de glicose no sangue para abastecer o sistema nervoso."
    },
    {
        "enunciado": "Na transmissão de uma sinapse química excitatória, qual é a função primordial desempenhada pelo influxo de íons cálcio ($Ca^{2+}$) no botão pré-sináptico?",
        "correta": "Ativar proteínas que coordenam a fusão das vesículas sinápticas com a membrana plasmática para exocitose do neurotransmissor.",
        "distratores": [
            "Fechar os canais de sódio para impedir permanentemente que novos potenciais alcancem o terminal.",
            "Fornecer átomos metálicos condutores que substituem a necessidade de mediadores químicos na fenda.",
            "Destruir a membrana pós-sináptica facilitando a entrada de água salgada no interior do axônio receptor.",
            "Transportar o DNA neuronal do corpo celular em direção aos dendritos receptores do neurônio vizinho."
        ],
        "res": "O cálcio atua como segundo mensageiro obrigatório no acoplamento excitação-secreção.\n- **Etapa 1:** A despolarização chega ao terminal axônico e abre canais de cálcio voltagem-dependentes, gerando rápida entrada de $Ca^{2+}$ a favor de seu gradiente.\n- **Etapa 2:** O cálcio intracelular interage com proteínas vesiculares (sinaptotagmina e SNAREs), deflagrando a exocitose do neurotransmissor na fenda sináptica."
    },
    {
        "enunciado": "A redução na densidade mineral óssea (osteoporose) em mulheres após a menopausa tem como principal fator determinante endócrino:",
        "correta": "Queda abrupta na produção ovariana de estrogênio, hormônio que normalmente inibe a reabsorção óssea excessiva mediada por osteoclastos.",
        "distratores": [
            "Aumento anormal na secreção de prolactina que drena os depósitos de fosfato de cálcio para a saliva.",
            "Superprodução de ocitocina pelas mamas provocando a dissolução química dos ossos chatos do crânio.",
            "Falência dos rins na eliminação de ureia com consequente precipitação de ácido úrico no periósteo.",
            "Interrupção na secreção de calcitonina motivada pela falta crônica de vitamina C na derme facial."
        ],
        "res": "A integridade do esqueleto feminino depende do equilíbrio hormonal esteroideo.\n- **Etapa 1:** O estrogênio exerce efeito protetor sobre os ossos ao limitar a diferenciação e a longevidade dos osteoclastos, células que degradam matriz mineralizada.\n- **Etapa 2:** Com a falência folicular ovariana na menopausa, a queda acentuada do estrogênio remove essa inibição, acelerando a perda de massa óssea e elevando a fragilidade esquelética."
    },
    {
        "enunciado": "O neurotransmissor inibitório GABA (ácido gama-aminobutírico) dificulta a deflagração do potencial de ação na célula pós-sináptica porque:",
        "correta": "Promove a abertura de canais de cloreto ($Cl^-$), causando influxo aniônico e hiperpolarização que afasta a membrana do limiar.",
        "distratores": [
            "Injeta grandes volumes de íons sódio forçando a membrana a ultrapassar o limiar de despolarização basal.",
            "Consome todo o ATP da célula impedindo a síntese de proteínas no complexo de Golgi pós-sináptico.",
            "Degrada a camada fosfolipídica externa gerando poros irreversíveis que descarregam todo o oxigênio.",
            "Promove a precipitação instantânea de fosfato de cálcio dentro do núcleo da célula receptora."
        ],
        "res": "O GABA é o mediador inibitório clássico no encéfalo de vertebrados.\n- **Etapa 1:** Ao ligar-se a receptores ionotrópicos $GABA_A$ pós-sinápticos, abre canais seletivos para a passagem de ânions cloreto ($Cl^-$).\n- **Etapa 2:** O influxo de cargas negativas deixa o potencial de membrana mais negativo do que o repouso basal (-80 mV, hiperpolarização), exigindo estímulos excitatórios muito maiores para atingir o limiar."
    },
    {
        "enunciado": "O uso inadequado de esteroides anabolizantes sintéticos derivados da testosterona por homens pode causar atrofia testicular e azoospermia porque:",
        "correta": "O excesso de andrógenos circulantes exerce feedback negativo sobre a hipófise e o hipotálamo, bloqueando a secreção de LH e FSH.",
        "distratores": [
            "Os anabolizantes sintéticos dissolvem mecanicamente as células germinativas dos túbulos seminíferos por atrito.",
            "A testosterona exógena é transformada em adrenalina que contrai e fecha definitivamente as artérias pudendas.",
            "A hipófise passa a produzir insulina maciça que destrói o esperma armazenado no interior dos epidídimos.",
            "Os rins passam a excretar todos os testículos através da bexiga urinária junto com a ureia matinal."
        ],
        "res": "A espermatogênese e a função testicular dependem estritamente do eixo hormonal hipotálamo-hipófise-gonadal.\n- **Etapa 1:** Doses suprafisiológicas de esteroides anabolizantes atingem o hipotálamo e a adenoipófise, suprimindo fortemente a liberação de GnRH, LH e FSH.\n- **Etapa 2:** Sem LH (que estimula as células de Leydig) e sem FSH (que estimula as células de Sertoli), a síntese endógena de testosterona e a produção de espermatozoides cessam, gerando atrofia gonadal."
    },
    {
        "enunciado": "Em um momento de perigo iminente na rua, o indivíduo experimenta dilatação das pupilas (midríase), taquicardia e boca seca. Como o sistema simpático atua?",
        "correta": "Libera noradrenalina que estimula o miocárdio, contrai o músculo radial da íris e promove vasoconstrição nas glândulas salivares.",
        "distratores": [
            "Estimula o parassimpático a liberar grandes quantidades de acetilcolina nos alvéolos pulmonares.",
            "Inibe o fluxo sanguíneo em direção ao coração para que todo o oxigênio permaneça na mucosa bucal.",
            "Estimula as paratireoides a excretar adrenalina e glicose para o interior das veias superficiais.",
            "Paralisa os centros respiratórios bulbares forçando o organismo a fermentar ácido úrico nas pernas."
        ],
        "res": "A reação neurovegetativa de emergência otimiza o organismo para o confronto ou a fuga imediata.\n- **Etapa 1:** Fibras pós-ganglionares simpáticas liberam noradrenalina em receptores adrenérgicos cardíacos (aumentando frequência e força de contração) e oculares (dilatando as pupilas para melhorar o campo visual).\n- **Etapa 2:** Ao mesmo tempo, a estimulação adrenérgica simpática promove vasoconstrição dos leitos vasculares de órgãos digestivos e salivares, reduzindo a salivação aquosa e gerando a sensação de boca seca."
    },
    {
        "enunciado": "Um paciente que apresenta polidipsia constante e diurese diária superior a 12 litros de urina translúcida e sem glicose apresenta quadro suspeito de:",
        "correta": "Diabetes insípido, motivado por deficiência de síntese ou resistência renal à ação do hormônio antidiurético (ADH).",
        "distratores": [
            "Diabetes Mellitus avançado com saturação severa de transportadores de amido na bexiga urinária.",
            "Hipertireoidismo primário severo acompanhado de superprodução de cristais de iodo pelos rins.",
            "Falência das ilhotas pancreáticas com transformação de todo o sangue arterial em água doce desoxigenada.",
            "Excesso de secreção de calcitonina que drena os estoques de água da medula óssea para os ureteres."
        ],
        "res": "O diabetes insípido é uma patologia clássica do balanço hídrico corporal.\n- **Etapa 1:** A falta de ADH neuroipofisário ou a insensibilidade dos receptores $V_2$ no ducto coletor impede a translocação de aquaporinas para as membranas luminais dos néfrons.\n- **Etapa 2:** Sem a capacidade de reabsorver água osmoticamente no ducto coletor, os rins eliminam volumes colossais de urina hipotônica e clarificada (poliúria), sem qualquer alteração na taxa glicêmica."
    },
    {
        "enunciado": "Por que traumas mecânicos graves na região posterior inferior do tronco encefálico (bulbo raquidiano) representam risco imediato de óbito?",
        "correta": "Porque no bulbo residem os núcleos autonômicos que controlam os movimentos respiratórios automáticos e o ritmo vasomotor cardíaco.",
        "distratores": [
            "Porque o bulbo é o único local anatômico onde ocorre a digestão de carboidratos complexos do corpo.",
            "Porque o bulbo comanda a divisão meiótica de todas as células hematopoéticas da medula óssea.",
            "Porque no bulbo ocorre a síntese de quase todo o sangue arterial que irriga os membros inferiores.",
            "Porque o bulbo abriga a totalidade dos neurônios responsáveis pelo aprendizado de línguas escritas."
        ],
        "res": "O bulbo raquidiano integra centros reflexos vitais autônomos de alta relevância fisiológica.\n- **Etapa 1:** Neurônios quimiorreceptores centrais e marcapassos bulbares monitoram o $pH$ e a pressão de $CO_2$ sanguíneo, coordenando os impulsos rítmicos para o diafragma e músculos intercostais.\n- **Etapa 2:** Juntamente com os núcleos respiratórios, o bulbo abriga centros vasomotores e cardioaceleradores/cardioinibidores; danos nessa região acarretam parada cardiorrespiratória instantânea."
    },
    {
        "enunciado": "Aclimatação fisiológica de atletas de alto rendimento que treinam em cidades de grande altitude (como La Paz, a 3.600 metros) decorre de qual mecanismo hormonal?",
        "correta": "A hipóxia tecidual renal estimula a secreção de eritropoietina (EPO), que induz a medula óssea vermelha a produzir mais hemácias.",
        "distratores": [
            "A baixa pressão atmosférica estimula o pâncreas a secretar mais glucagon para queimar lipídios dos ossos.",
            "O ar rarefeito induz a tireoide a produzir oxigênio puro a partir de aminoácidos estocados na musculatura.",
            "As paratireoides liberam calcitonina maciça para endurecer as paredes dos capilares pulmonares expostos.",
            "A adenoipófise interrompe a liberação de GH para evitar que o corpo aumente de peso contra a gravidade."
        ],
        "res": "A resposta de adaptação crônica à baixa pressão parcial de oxigênio em altitudes envolve regulação neuroendócrina renal.\n- **Etapa 1:** Em altitudes elevadas, a menor $pO_2$ atmosférica reduz a saturação de oxi-hemoglobina, gerando hipóxia tecidual crônica nas células renais peri-tubulares.\n- **Etapa 2:** As células renais expressam e secretam no sangue o hormônio eritropoietina (EPO), que estimula a proliferação de precursores eritroides na medula óssea, elevando o hematócrito e a oxigenação corporal."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    # Cabeçalho Frontmatter e Título
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Fisiologia Humana V: Sistemas Nervoso e Endócrino — Potencial de Ação, Sinapses, Arco Reflexo, Eixo Hipotálamo-Hipófise e Homeostase Hormonal"')
    linhas.append('ebook_fonte: "em-bio-c40-obj1-fisiologia-humana-nervoso-endocrino.md"')
    linhas.append('habilidades: "EM13CNT202, EM13CNT301"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: Fisiologia Humana V — Comunicação e Controle Integrado: Sistemas Nervoso e Endócrino")
    linhas.append("")

    for i, q in enumerate(raw_questoes):
        idx = i + 1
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
        hab = "EM13CNT202" if idx % 2 != 0 else "EM13CNT301"

        # Rotação estrita do gabarito: A, B, C, D, E em ciclo
        target_letra = letras[i % 5]
        target_idx = i % 5

        # Montar 5 alternativas
        alts_lista = [None] * 5
        alts_lista[target_idx] = q["correta"]

        dist_idx = 0
        for pos in range(5):
            if pos != target_idx:
                alts_lista[pos] = q["distratores"][dist_idx]
                dist_idx += 1

        linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: fisiologia-humana-nervoso-endocrino -->")
        linhas.append(f"### Questão {idx}")
        linhas.append("")
        linhas.append(q["enunciado"])
        linhas.append("")
        for l_idx, l in enumerate(["a", "b", "c", "d", "e"]):
            linhas.append(f"{l}) {alts_lista[l_idx]}")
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
    linhas.append("1. AIRES, Margarida de Mello. *Fisiologia*. 5. ed. Rio de Janeiro: Guanabara Koogan, 2018.")
    linhas.append("2. BERNE, Robert M.; LEVY, Matthew N.; KOEPPEN, Bruce M.; STANTON, Bruce A. *Fisiologia*. 6. ed. Rio de Janeiro: Elsevier, 2009.")
    linhas.append("3. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("4. GUYTON, Arthur C.; HALL, John E. *Tratado de Fisiologia Médica*. 13. ed. Rio de Janeiro: Elsevier, 2017.")
    linhas.append("5. JUNQUEIRA, Luiz Carlos Uchoa; CARNEIRO, José. *Histologia Básica: texto e atlas*. 13. ed. Rio de Janeiro: Guanabara Koogan, 2018.")
    linhas.append("6. SILVERTHORN, Dee Unglaub. *Fisiologia Humana: uma abordagem integrada*. 7. ed. Porto Alegre: Artmed, 2017.")

    return "\n".join(linhas)

if __name__ == "__main__":
    caminho_base = os.path.dirname(os.path.abspath(__file__))
    draft_path = os.path.join(caminho_base, "temp_draft_bio_em_c40_recalib.md")
    dest_path = os.path.join(
        caminho_base,
        "content", "medio", "volume-unico", "biologia",
        "cap-40-fisiologia-humana-nervoso-endocrino", "ebooks",
        "em-bio-c40-obj1-fisiologia-humana-nervoso-endocrino-exercicios.md"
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
        print("[SUCESSO] Capítulo 40 RECALIBRADO e homologado com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

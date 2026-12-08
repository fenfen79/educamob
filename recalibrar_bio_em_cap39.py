# -*- coding: utf-8 -*-
"""
Script de Recalibração Pedagógica - Padrão ENEM / Ensino Médio
Capítulo 39: Fisiologia Humana IV — Sistema Excretor e Osmorregulação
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
        "enunciado": "Qual é a função primordial desempenhada pelo sistema excretor no corpo humano?",
        "alts": {
            "a": "Eliminar resíduos do metabolismo celular como as excretas nitrogenadas e manter o equilíbrio hidroeletrolítico.",
            "b": "Absorver glicose e ácidos graxos dos alimentos através das vilosidades da mucosa estomacal.",
            "c": "Produzir hemácias e leucócitos a partir da digestão de proteínas no interior da bexiga.",
            "d": "Bombear sangue oxigenado para as artérias dos membros inferiores sob altas pressões.",
            "e": "Sintetizar bile para emulsionar gorduras nos túbulos coletores do córtex renal."
        },
        "gab": "A",
        "res": "O sistema excretor tem como papel biológico fundamental eliminar resíduos tóxicos do metabolismo (especialmente excretas nitrogenadas) e regular a quantidade de água e sais minerais no organismo."
    },
    {
        "enunciado": "As principais excretas nitrogenadas eliminadas pelos animais derivam do catabolismo celular de quais macromoléculas orgânicas?",
        "alts": {
            "a": "Amilose e amilopectina provenientes do amido vegetal ingerido.",
            "b": "Aminoácidos (das proteínas) e bases nitrogenadas (dos ácidos nucleicos).",
            "c": "Triglicerídeos e fosfolipídios estocados no tecido adiposo subcutâneo.",
            "d": "Monossacarídeos como frutose e galactose absorvidos no intestino delgado.",
            "e": "Sais de cálcio e fosfato dissolvidos na matriz óssea descalcificada."
        },
        "gab": "B",
        "res": "A degradação de proteínas (aminoácidos) e de ácidos nucleicos (bases nitrogenadas) gera grupos amina (-NH2), que são convertidos em excretas nitrogenadas como amônia, ureia e ácido úrico."
    },
    {
        "enunciado": "Na espécie humana e na grande maioria dos mamíferos, qual é a principal substância nitrogenada eliminada na urina?",
        "alts": {
            "a": "Ácido úrico em cristais semissólidos insolúveis.",
            "b": "Amônia livre altamente concentrada e volátil.",
            "c": "Ureia, sintetizada no fígado a partir de amônia e dióxido de carbono.",
            "d": "Glicose pura não polimerizada vinda da respiração celular.",
            "e": "Ácido lático acumulado após a realização de exercícios físicos."
        },
        "gab": "C",
        "res": "Os mamíferos são ureotélicos: produzem ureia no fígado pelo ciclo da ornitina, substância solúvel e de toxicidade intermediária eliminada na urina pelos rins."
    },
    {
        "enunciado": "Os peixes ósseos de água doce eliminam seus resíduos nitrogenados diretamente na água na forma de amônia. Como são classificados os animais que têm a amônia como principal excreta?",
        "alts": {
            "a": "Uricotélicos.",
            "b": "Amonotélicos.",
            "c": "Ureotélicos.",
            "d": "Homeotérmicos.",
            "e": "Heterotróficos."
        },
        "gab": "B",
        "res": "Animais amonotélicos excretam amônia, substância muito solúvel e tóxica que exige grande disponibilidade de água no ambiente para ser eliminada de forma segura."
    },
    {
        "enunciado": "Aves, répteis e insetos excretam predominantemente ácido úrico. Qual é a principal vantagem adaptativa dessa excreta para a vida no ambiente terrestre?",
        "alts": {
            "a": "O ácido úrico é muito solúvel e ajuda a resfriar o corpo através do suor da pele.",
            "b": "A excreção de ácido úrico gasta menos energia metabólica que a produção de amônia.",
            "c": "O ácido úrico é atóxico e quase insolúvel em água, permitindo ser eliminado como pasta com mínima perda de água.",
            "d": "Ele serve como fonte direta de oxigênio para a respiração embrionária no ninho.",
            "e": "O ácido úrico atrai predadores da mesma espécie para defender o território comum."
        },
        "gab": "C",
        "res": "O ácido úrico é pouco tóxico e insolúvel em água, sendo eliminado como pasta pastosa semissólida, o que poupa água corporal e permite o desenvolvimento em ovos com casca."
    },
    {
        "enunciado": "O sistema urinário humano é composto anatomicamente pelos seguintes órgãos em sequência:",
        "alts": {
            "a": "Dois rins, dois ureteres, uma bexiga urinária e uma uretra.",
            "b": "Dois rins, uma uretra única, uma bexiga e dois ureteres terminais.",
            "c": "Um rim único central, dois ductos hepáticos e uma vesícula biliar urinária.",
            "d": "Dois rins, dois canais deferentes, duas bexigas e um ureter externo.",
            "e": "Dois ureteres, dois rins, uma próstata e duas uretras independentes."
        },
        "gab": "A",
        "res": "O sistema urinário é formado por dois rins (que produzem a urina), dois ureteres (que conduzem a urina dos rins à bexiga), uma bexiga urinária (que armazena a urina) e uma uretra (que elimina a urina)."
    },
    {
        "enunciado": "Qual é a distinção anatômica e funcional correta entre os ureteres e a uretra no aparelho excretor humano?",
        "alts": {
            "a": "Os ureteres conduzem a urina dos rins até a bexiga; a uretra conduz a urina da bexiga para fora do corpo.",
            "b": "A uretra liga os rins à bexiga; os ureteres eliminam a urina para o meio externo.",
            "c": "Os ureteres produzem o hormônio ADH; a uretra é responsável pela filtração glomerular.",
            "d": "A uretra armazena a urina por vários dias; os ureteres conectam a bexiga ao fígado.",
            "e": "Não há diferença biológica, sendo dois nomes sinônimos para o mesmo canal condutor."
        },
        "gab": "A",
        "res": "Ureteres são os dois ductos que transportam a urina de cada rim até a bexiga; a uretra é o canal único que conduz a urina da bexiga para o exterior."
    },
    {
        "enunciado": "Qual estrutura microscópica é considerada a unidade morfofuncional básica do rim, responsável pela formação da urina?",
        "alts": {
            "a": "O alvéolo pulmonar.",
            "b": "O neurônio sensitivo.",
            "c": "O néfron.",
            "d": "O osteócito compacto.",
            "e": "O sarcômero estriado."
        },
        "gab": "C",
        "res": "O néfron é a unidade funcional do rim; cada rim humano possui cerca de 1 milhão de néfrons encarregados de filtrar o sangue e formar a urina."
    },
    {
        "enunciado": "Um néfron típico é estruturado por quais partes anatômicas fundamentais em sequência ao longo do fluxo do filtrado?",
        "alts": {
            "a": "Cápsula de Bowman com glomérulo, túbulo contorcido proximal, alça de Henle, túbulo contorcido distal e ducto coletor.",
            "b": "Uretra esponjosa, ducto pancreático, túbulo proximal, alça de Henle e veia renal.",
            "c": "Glomérulo de Malpighi, cálice maior, veia cava inferior e bexiga urinária.",
            "d": "Pelve renal, artéria aorta, túbulo distal, ureter e cápsula de Bowman.",
            "e": "Ventrículo direito, capilar pulmonar, alça de Henle e ducto biliar comum."
        },
        "gab": "A",
        "res": "O néfron inicia-se na cápsula renal (Bowman) envolvendo o glomérulo, segue pelo túbulo contorcido proximal, alça de Henle, túbulo contorcido distal e desemboca no ducto coletor."
    },
    {
        "enunciado": "A formação da urina pelos néfrons nos rins humanos ocorre por meio de quais três etapas fisiológicas consecutivas?",
        "alts": {
            "a": "Hematose alveolar, difusão facilitada e condensação celular.",
            "b": "Filtração glomerular, reabsorção tubular e secreção tubular.",
            "c": "Diapedese leucocitária, fagocitose de ureia e pinocitose plasmática.",
            "d": "Digestão enzimática, emulsificação lipídica e absorção de água.",
            "e": "Sístole renal, diástole tubular e coagulação capilar."
        },
        "gab": "B",
        "res": "A urina é gerada em três etapas: 1) Filtração do sangue no glomérulo; 2) Reabsorção de água e nutrientes úteis nos túbulos; 3) Secreção de resíduos e íons adicionais para a urina."
    },
    {
        "enunciado": "Na primeira etapa da formação da urina (filtração glomerular), o que impulsiona a passagem de substâncias dos capilares glomerulares para a cápsula de Bowman?",
        "alts": {
            "a": "A alta pressão hidrostática do sangue no interior dos capilares do glomérulo.",
            "b": "O transporte ativo de oxigênio realizado pelas hemácias nos túbulos renais.",
            "c": "A contração voluntária dos músculos da pelve durante a expiração pulmonar.",
            "d": "A atração magnética exercida pelo ferro da hemoglobina sobre os sais minerais.",
            "e": "A absorção de luz solar pelas células endoteliais do córtex renal."
        },
        "gab": "A",
        "res": "A filtração é um processo físico impulsionado pela pressão do sangue nos capilares glomerulares, que empurra água e pequenas moléculas para dentro da cápsula de Bowman."
    },
    {
        "enunciado": "Em um indivíduo saudável com funcionamento renal normal, quais componentes do sangue NÃO atravessam a barreira de filtração glomerular e não devem estar presentes na urina?",
        "alts": {
            "a": "Água livre e íons cloreto dissolvidos.",
            "b": "Ureia e ácido úrico solúveis.",
            "c": "Células sanguíneas (hemácias e leucócitos) e proteínas grandes como a albumina.",
            "d": "Sais de sódio e potássio filtrados nos túbulos.",
            "e": "Vitaminas hidrossolúveis em excesso eliminadas no dia."
        },
        "gab": "C",
        "res": "Os poros dos capilares glomerulares e a membrana de filtração retêm células do sangue e macromoléculas proteicas; sua presença na urina indica dano ou inflamação renal."
    },
    {
        "enunciado": "O que ocorre durante a etapa da 'reabsorção tubular' ao longo do túbulo contorcido proximal e da alça de Henle do néfron?",
        "alts": {
            "a": "Substâncias úteis do filtrado (como 100% da glicose, aminoácidos, água e sais) retornam para a corrente sanguínea.",
            "b": "Toda a água do corpo é eliminada na bexiga para reduzir a pressão das artérias.",
            "c": "O filtrado transforma-se em bile para digerir gorduras no interior dos rins.",
            "d": "Ocorre produção de insulina para diminuir os níveis de potássio da urina.",
            "e": "As hemácias velhas são destruídas e convertidas em sais biliares na medula renal."
        },
        "gab": "A",
        "res": "Na reabsorção tubular, cerca de 99% da água e a totalidade de nutrientes fundamentais (glicose e aminoácidos) são recuperados do filtrado e retornam ao sangue dos capilares peritubulares."
    },
    {
        "enunciado": "A secreção tubular é a etapa em que substâncias passam ativamente do sangue dos capilares peritubulares para o interior dos túbulos do néfron. Quais substâncias são tipicamente secretadas?",
        "alts": {
            "a": "Íons hidrogênio ($H^+$), íons potássio ($K^+$) e resíduos de medicamentos e toxinas.",
            "b": "Glicose e proteínas da dieta que voltam para os músculos das pernas.",
            "c": "Hemoglobina oxigenada para nutrir as paredes da bexiga urinária.",
            "d": "Células-tronco da medula que formam novos néfrons no ducto coletor.",
            "e": "Glóbulos vermelhos inteiros para conferir coloração amarela à urina."
        },
        "gab": "A",
        "res": "A secreção tubular elimina ativamente do sangue para a urina o excesso de íons $H^+$ (ajustando o pH), íons $K^+$ e metabólitos de fármacos (como antibióticos)."
    },
    {
        "enunciado": "O hormônio antidiurético (ADH ou vasopressina) atua diretamente sobre os rins humanos. Qual é o seu efeito fisiológico principal?",
        "alts": {
            "a": "Aumentar a reabsorção de água nos túbulos distais e ductos coletores, reduzindo o volume de urina e tornando-a mais concentrada.",
            "b": "Inibir a filtração de glicose fazendo o paciente eliminar açúcar nas fezes.",
            "c": "Estimular a perda de água na urina provocando desidratação proposital do corpo.",
            "d": "Dilatar as veias cavas para resfriar os rins durante caminhadas sob o sol.",
            "e": "Destruir a ureia presente no sangue convertendo-a em oxigênio gasoso."
        },
        "gab": "A",
        "res": "O ADH aumenta a permeabilidade dos túbulos coletores à água, promovendo sua reabsorção de volta ao sangue; assim, o organismo economiza água e produz urina menos volumosa e mais concentrada."
    },
    {
        "enunciado": "Em um dia muito quente em que uma pessoa transpira intensamente e ingere pouca água, qual resposta hormonal e renal é esperada para manter a hidratação?",
        "alts": {
            "a": "Aumento na secreção de ADH, fazendo os rins reabsorverem mais água e produzirem urina concentrada e de pequeno volume.",
            "b": "Queda na produção de ADH, resultando em grande eliminação de urina clara e diluída.",
            "c": "Parada total na produção de urina com destruição das células da bexiga urinária.",
            "d": "Eliminação de hemácias no suor para compensar a perda de água dos pulmões.",
            "e": "Inibição de todos os néfrons com vazamento de glicose para o intestino grosso."
        },
        "gab": "A",
        "res": "A perda de água pelo suor concentra o sangue; os osmorreceptores hipotalâmicos estimulam a liberação de ADH, que força os rins a reterem o máximo de água, produzindo pouca urina e escura."
    },
    {
        "enunciado": "Se uma pessoa bebe vários copos de água pura em repouso, como o organismo responde hormonalmente para eliminar o excesso de líquido?",
        "alts": {
            "a": "A liberação de ADH é inibida, os túbulos renais reabsorvem menos água e a urina sai abundante e diluída.",
            "b": "Ocorre aumento na secreção de aldosterona que fecha a uretra temporariamente.",
            "c": "A medula renal retém todo o sal consumido provocando inchaço imediato dos braços.",
            "d": "A hipófise libera eritropoietina para transformar a água em glóbulos vermelhos.",
            "e": "O coração bombeia toda a água ingerida diretamente para os alvéolos pulmonares."
        },
        "gab": "A",
        "res": "O excesso de água dilui o plasma sanguíneo, inibindo a secreção de ADH na neuro-hipófise; sem ADH, a água do filtrado não é reabsorvida e é eliminada como urina clara, copiosa e diluída."
    },
    {
        "enunciado": "Por qual motivo o consumo de bebidas alcoólicas faz as pessoas urinarem com grande frequência durante festas e confraternizações?",
        "alts": {
            "a": "O álcool inibe a secreção do hormônio antidiurético (ADH) na hipófise, bloqueando a reabsorção de água nos rins.",
            "b": "O álcool estimula a multiplicação mitótica de néfrons novos no córtex renal.",
            "c": "A cerveja contém bactérias que convertem a ureia em água pura dentro da bexiga.",
            "d": "O álcool atua como um anticoagulante que dilata as válvulas do ventrículo direito.",
            "e": "A bebida alcoólica destrói o fígado em poucos minutos liberando bile na corrente sanguínea."
        },
        "gab": "A",
        "res": "O etanol inibe a liberação de ADH no cérebro; sem o sinal hormonal para reabsorver água nos ductos coletores renais, grandes volumes de água são perdidos na urina, causando a desidratação da ressaca."
    },
    {
        "enunciado": "Qual é a ação do hormônio aldosterona, secretado pelo córtex da glândula adrenal, no funcionamento dos néfrons?",
        "alts": {
            "a": "Estimula a reabsorção ativa de sódio ($Na^+$) e a secreção de potássio ($K^+$), puxando água por osmose e elevando a pressão arterial.",
            "b": "Acelera a eliminação de glicose na urina para reduzir as taxas de açúcar do sangue.",
            "c": "Destrói os capilares glomerulares para impedir a perda de proteínas plasmáticas.",
            "d": "Inibe a formação de urina fazendo o paciente suar continuamente pelas axilas.",
            "e": "Converte a amônia em cristais de ácido úrico no interior dos ureteres."
        },
        "gab": "A",
        "res": "A aldosterona atua nos túbulos distais e coletores promovendo a retenção de sódio ($Na^+$) e água, além da excreção de potássio ($K^+$), auxiliando na manutenção da volemia e pressão arterial."
    },
    {
        "enunciado": "Como os peixes ósseos de água doce (meio hipotônico) realizam a osmorregulação para não sofrerem inchaço e perda de sais vitais?",
        "alts": {
            "a": "Eles ganham água continuamente por osmose e perdem sais; adaptam-se produzindo grande volume de urina muito diluída e absorvendo sais ativamente pelas brânquias.",
            "b": "Eles bebem água salgada do mar o tempo todo para concentrar o sangue nas escamas.",
            "c": "Eles eliminam todo o sal do corpo pelas fezes e não possuem rins funcionais.",
            "d": "Eles acumulam ácido úrico sólido nos olhos para impedir a entrada de água doce.",
            "e": "Eles nunca urinam ao longo de toda a vida para economizar oxigênio muscular."
        },
        "gab": "A",
        "res": "Na água doce (hipotônica), a água entra por osmose pelas brânquias e os sais saem por difusão; o peixe compensa excretando muita urina diluída, não bebendo água e absorvendo íons ativamente."
    },

    # -------------------------------------------------------------------------
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — DIFICULDADE MÉDIA (2 passos)
    # -------------------------------------------------------------------------
    {
        "enunciado": "Diferentemente dos peixes de água doce, os peixes ósseos marinhos vivem em um meio fortemente hipertônico (água do mar). Como esses animais resolvem o desafio de perder água por osmose para o oceano?",
        "alts": {
            "a": "Bebem água do mar continuamente, excretam o excesso de sais ativamente pelas brânquias e produzem pouca urina e muito concentrada.",
            "b": "Inalam vapor de água pelo espiráculo dorsal para transformar o sal marinho em glicose.",
            "c": "Absorvem água pelas escamas impermeáveis sem precisar de rins para filtrar o sangue.",
            "d": "Produzem urina abundante e diluída eliminando cem litros de água por hora de nado.",
            "e": "Transformam seus órgãos internos em conchas calcárias durante as marés baixas."
        },
        "gab": "A",
        "res": "No mar (hipertônico), o peixe perde água por osmose; para não desidratar, ele bebe água do mar, expele o excesso de íons pelas brânquias por transporte ativo e excreta pouca urina concentrada."
    },
    {
        "enunciado": "Em um paciente com diabetes mellitus descompensado, constata-se a presença de glicose na urina (glicosúria). Qual é a explicação fisiológica para o surgimento de açúcar na urina?",
        "alts": {
            "a": "A concentração de glicose no sangue ultrapassa a capacidade máxima de reabsorção dos transportadores do túbulo proximal, sendo o excesso eliminado na urina.",
            "b": "Os rins passam a fabricar glicose a partir da degradação das hemácias nos glomérulos.",
            "c": "O hormônio ADH destrói a glicose do plasma transformando-a em ácido úrico nos ureteres.",
            "d": "Ocorre rompimento espontâneo da bexiga urinária que libera carboidratos no peritônio.",
            "e": "A glicose é filtrada exclusivamente pelas glândulas sudoríparas e reabsorvida pela uretra."
        },
        "gab": "A",
        "res": "Os transportadores de glicose nos túbulos contorcidos proximais têm um limite de saturação (limiar renal); quando a glicemia está muito alta, nem toda glicose é reabsorvida e ela sai na urina."
    },
    {
        "enunciado": "A detecção de quantidades significativas de proteínas plasmáticas (como a albumina) ou de hemácias intactas em um exame de urina (EAS) é um sinal clínico de alerta que aponta para:",
        "alts": {
            "a": "Lesão ou perda de seletividade na membrana de filtração dos glomérulos renais.",
            "b": "Aumento natural da imunidade adaptativa após a prática de corrida esportiva.",
            "c": "Consumo excessivo de água mineral sem gás durante as refeições principais.",
            "d": "Funcionamento exemplar da alça de Henle na retenção de sais de cálcio.",
            "e": "Produção normal de urina concentrada durante as horas de sono noturno."
        },
        "gab": "A",
        "res": "Glomérulos saudáveis impedem a passagem de proteínas e hemácias; proteinúria ou hematúria indicam alteração na permeabilidade glomerular (como em glomerulonefrites)."
    },
    {
        "enunciado": "Ao comparar o néfron de mamíferos que habitam desertos áridos (como o rato-canguru) com o de mamíferos aquáticos (como a lontra e o castor), qual diferença anatômica na alça de Henle é observada?",
        "alts": {
            "a": "Os mamíferos do deserto possuem alças de Henle muito longas que penetram fundo na medula renal, permitindo reabsorver o máximo de água e gerar urina hiperconcentrada.",
            "b": "Os animais do deserto não possuem alça de Henle para evitar o atrito da urina com os rins.",
            "c": "Os animais aquáticos possuem alças de Henle dez vezes maiores para estocar água nos ossos.",
            "d": "Os animais do deserto substituem a alça de Henle por brânquias internas respiratórias.",
            "e": "Não há nenhuma diferença anatômica, sendo os néfrons de todos os mamíferos perfeitamente iguais."
        },
        "gab": "A",
        "res": "Alças de Henle longas criam um forte gradiente hiperosmótico na medula do rim, possibilitando uma reabsorção maciça de água no ducto coletor e gerando urina altamente concentrada (adaptação ao deserto)."
    },
    {
        "enunciado": "O cálculo renal (conhecido popularmente como 'pedra nos rins') é uma condição dolorosa caracterizada pela formação de massas minerais sólidas nas vias urinárias. Qual hábito diário é um dos fatores preventivos mais recomendados pelos médicos?",
        "alts": {
            "a": "Ingerir quantidade adequada de água ao longo do dia para evitar a supersaturação e cristalização de sais na urina.",
            "b": "Evitar completamente a prática de qualquer exercício físico para não agitar os rins.",
            "c": "Substituir a ingestão de água por refrigerantes açucarados ricos em fósforo inorgânico.",
            "d": "Dormir de cabeça para baixo para que os minerais sejam eliminados pelas narinas.",
            "e": "Consumir altas quantidades de sal refinado para dissolver o oxalato de cálcio urinário."
        },
        "gab": "A",
        "res": "A hidratação abundante dilui a concentração de sais (como cálcio, oxalato e ácido úrico) no filtrado urinário, reduzindo drasticamente o risco de precipitação e formação de cálculos."
    },
    {
        "enunciado": "Em pacientes com insuficiência renal crônica grave cujos rins perderam a capacidade de depurar o sangue, o procedimento médico que filtra o sangue externamente por meio de membranas artificiais chama-se:",
        "alts": {
            "a": "Hemodiálise.",
            "b": "Ressonância magnética.",
            "c": "Eletrocardiograma.",
            "d": "Angioplastia coronária.",
            "e": "Vacinação ativa."
        },
        "gab": "A",
        "res": "A hemodiálise utiliza uma máquina dialisadora com membrana semipermeável para remover toxinas nitrogenadas, excesso de eletrólitos e água do sangue, devolvendo-o limpo ao paciente."
    },
    {
        "enunciado": "Além de eliminar excretas nitrogenadas, os rins desempenham papel central na regulação do equilíbrio ácido-base do sangue humano. Quando o sangue torna-se ácido, como os néfrons atuam para normalizar o pH?",
        "alts": {
            "a": "Secretam íons hidrogênio ($H^+$) na urina e reabsorvem íons bicarbonato ($HCO_3^-$) para a corrente sanguínea.",
            "b": "Eliminam todo o oxigênio do plasma diretamente através da uretra.",
            "c": "Transformam os leucócitos em ácido clorídrico dentro da bexiga urinária.",
            "d": "Interrompem a produção de urina retendo gás carbônico em todos os tecidos.",
            "e": "Sintetizam hemoglobina ácida para neutralizar as bases no interior do miocárdio."
        },
        "gab": "A",
        "res": "Os rins regulam o pH sanguíneo (faixa de 7,35 a 7,45) excretando ativamente íons $H^+$ na urina ácida e retendo/reabsorvendo bicarbonato ($HCO_3^-$), que atua como tampão no sangue."
    },
    {
        "enunciado": "Em situações de hemorragia aguda ou queda brusca da pressão arterial, os rins liberam no sangue a enzima renina. Qual é a cascata fisiológica disparada pela renina para restaurar a pressão?",
        "alts": {
            "a": "A renina ativa a angiotensina no sangue, promovendo vasoconstrição e estimulando a liberação de aldosterona para reter sódio e água.",
            "b": "A renina destrói a hemoglobina das hemácias diminuindo a viscosidade do plasma nos membros.",
            "c": "A enzima converte a ureia em glicose no interior dos alvéolos pulmonares.",
            "d": "A renina bloqueia as válvulas do coração esquerdo forçando o refluxo de sangue venoso.",
            "e": "A renina estimula a transpiração imediata para esvaziar o volume arterial em excesso."
        },
        "gab": "A",
        "res": "O sistema Renina-Angiotensina-Aldosterona (SRAA) responde à hipotensão: a renina forma angiotensina (vasoconstritora), que estimula a aldosterona a reter água e sal, elevando a pressão arterial."
    },
    {
        "enunciado": "Ao comparar a amônia e a ureia sob o ponto de vista da toxicidade e do gasto energético para sua produção, constata-se que:",
        "alts": {
            "a": "A amônia é muito tóxica e requer grande volume de água para excreção; a ureia é menos tóxica, mas exige gasto de ATP pelo fígado para ser sintetizada.",
            "b": "A amônia é completamente atóxica e pode ser estocada por meses na bexiga urinária.",
            "c": "A síntese de amônia consome mais energia metabólica que a produção de ácido úrico.",
            "d": "A ureia só pode ser eliminada em forma de gás através da expiração nos pulmões.",
            "e": "Não há diferença de toxicidade entre a amônia, a ureia e a água potável pura."
        },
        "gab": "A",
        "res": "A amônia é altamente tóxica e exige diluição imediata em muita água; a conversão em ureia pelo fígado protege os tecidos da toxicidade, porém demanda investimento energético (gasto de ATP)."
    },
    {
        "enunciado": "O ciclo da ureia (ou ciclo da ornitina) ocorre nas células de qual órgão do corpo humano, sendo fundamental para evitar a intoxicação do cérebro por amônia?",
        "alts": {
            "a": "No fígado.",
            "b": "No pâncreas.",
            "c": "Na medula espinhal.",
            "d": "No estômago.",
            "e": "Nos pulmões."
        },
        "gab": "A",
        "res": "O fígado é o órgão responsável pelo ciclo da ureia; os hepatócitos convertem a amônia tóxica em ureia solúvel, que é lançada na circulação e filtrada pelos rins."
    },
    {
        "enunciado": "As glândulas sudoríparas da pele eliminam o suor. Além do papel primordial na termorregulação (resfriamento por evaporação), qual relação funcional o suor mantém com a excreção?",
        "alts": {
            "a": "O suor contém água, íons sódio e pequenas quantidades de ureia e ácido úrico, auxiliando na eliminação de excretas.",
            "b": "O suor é idêntico ao filtrado glomerular concentrado contendo 100% de hemácias vivas.",
            "c": "As glândulas sudoríparas substituem completamente a função dos dois rins no inverno.",
            "d": "O suor atua absorvendo oxigênio da atmosfera para nutrir as células da derme.",
            "e": "A pele elimina o excesso de glicose na forma de amido cristalino sobre os pelos."
        },
        "gab": "A",
        "res": "O suor é uma solução aquosa diluída que contém cloreto de sódio e pequenas frações de compostos nitrogenados (ureia), atuando de forma secundária como via de excreção corporal."
    },
    {
        "enunciado": "Medicamentos da classe dos diuréticos são frequentemente receitados a pessoas que sofrem de hipertensão arterial. Como esses fármacos atuam nos néfrons para reduzir a pressão nas artérias?",
        "alts": {
            "a": "Inibem a reabsorção de sódio e água nos túbulos renais, aumentando o volume de urina e diminuindo o volume de sangue circulante (volemia).",
            "b": "Estimulam os rins a absorverem todo o sal da urina para endurecer as paredes venosas.",
            "c": "Bloqueiam a sístole ventricular forçando o coração a trabalhar em diástole permanente.",
            "d": "Transformam a ureia em glicogênio muscular para queimar calorias durante o sono.",
            "e": "Aumentam a viscosidade do plasma para impedir a passagem de hemácias pelos capilares."
        },
        "gab": "A",
        "res": "Ao inibir transportadores de sódio nos néfrons, os diuréticos fazem o paciente eliminar mais água e sal na urina; a redução da volemia (volume de sangue) diminui a tensão e a pressão arterial."
    },
    {
        "enunciado": "O consumo de café ou chá preto em grandes quantidades pode provocar aumento passageiro no volume urinário. A qual propriedade da cafeína deve-se esse leve efeito diurético?",
        "alts": {
            "a": "A cafeína promove leve aumento no fluxo sanguíneo renal e discreta inibição na reabsorção tubular de sódio.",
            "b": "A cafeína destrói temporariamente os néfrons forçando o plasma a vazar para a bexiga.",
            "c": "A substância transforma a água dos capilares em ácido úrico de excreção obrigatória.",
            "d": "O café paralisa a ação da aldosterona impedindo a contração das veias cavas.",
            "e": "A cafeína substitui o hormônio ADH nas membranas das hemácias circulantes."
        },
        "gab": "A",
        "res": "A cafeína estimula moderadamente a circulação renal e reduz a reabsorção de eletrólitos nos túbulos, levando a um aumento temporário na formação e eliminação de urina."
    },
    {
        "enunciado": "A bexiga urinária humana possui paredes formadas por musculatura lisa (músculo detrusor) e epitélio de transição elástico. Como é controlado o ato da micção sob o ponto de vista voluntário e involuntário?",
        "alts": {
            "a": "O enchimento da bexiga ativa receptores reflexos involuntários, mas a micção é controlada voluntariamente pelo esfíncter uretral externo de músculo esquelético.",
            "b": "A micção é um ato 100% involuntário impossível de ser controlado pelo sistema nervoso central.",
            "c": "O controle da bexiga é exercido exclusivamente pelas válvulas semilunares da aorta.",
            "d": "A urina só é liberada quando a pessoa corre e contrai os músculos da panturrilha.",
            "e": "A uretra não possui músculos e permanece aberta de maneira permanente durante o dia."
        },
        "gab": "A",
        "res": "O reflexo medular de micção comanda a contração do músculo liso detrusor da bexiga, mas o relaxamento do esfíncter uretral externo é voluntário e depende do comando consciente do córtex cerebral."
    },
    {
        "enunciado": "Na evolução dos vertebrados, a maioria das aves não possui bexiga urinária (com exceção de emas e avestruzes). Qual vantagem adaptativa ecológica está associada a essa ausência anatômica?",
        "alts": {
            "a": "Redução do peso corporal para facilitar o voo, somada à excreção rápida de ácido úrico pastoso junto às fezes pela cloaca.",
            "b": "Aumento no volume de sangue para permitir o mergulho em águas geladas do oceano.",
            "c": "Necessidade de acumular água doce nos pulmões para hidratar as penas no verão.",
            "d": "Incapacidade congênita das aves de realizarem respiração celular aeróbica.",
            "e": "Proteção dos ossos pneumáticos contra a invasão de fungos e bactérias da casca do ovo."
        },
        "gab": "A",
        "res": "Não reter urina líquida em bexiga diminui o peso da ave, favorecendo a aerodinâmica do voo; o ácido úrico quase seco é eliminado diretamente pela cloaca misturado aos dejetos fecais."
    },
    {
        "enunciado": "A infecção urinária bacteriana (cistite) é consideravelmente mais comum em mulheres do que em homens. Qual fator anatômico justifica essa diferença epidemiológica?",
        "alts": {
            "a": "A uretra feminina é mais curta e sua abertura externa situa-se mais próxima à região anal, facilitando a ascensão de bactérias intestinais.",
            "b": "O sistema imunológico feminino não produz anticorpos contra bactérias gram-negativas.",
            "c": "Os rins femininos produzem urina mais doce que atrai insetos para o trato reprodutor.",
            "d": "A bexiga das mulheres não possui camada muscular lisa e não consegue se esvaziar.",
            "e": "As mulheres possuem quatro ureteres que aumentam a pressão bacteriana nos néfrons."
        },
        "gab": "A",
        "res": "A uretra feminina tem cerca de 4 cm (contra ~20 cm no homem) e seu orifício externo está próximo ao ânus, encurtando o caminho para bactérias da flora intestinal (como E. coli) colonizarem a bexiga."
    },
    {
        "enunciado": "Além de filtrar o sangue e formar a urina, os rins atuam como uma glândula endócrina vital. Qual hormônio é produzido nos rins em resposta à diminuição do oxigênio sanguíneo?",
        "alts": {
            "a": "A eritropoietina (EPO), que estimula a medula óssea vermelha a produzir mais hemácias.",
            "b": "A insulina, encarregada de quebrar o glicogênio estocado nas fibras musculares.",
            "c": "A tiroxina, responsável por acelerar a absorção de iodo nos alvéolos pulmonares.",
            "d": "O glucagon, que converte a ureia em glicose nas células da pele.",
            "e": "A ocitocina, que comanda a contração das veias cavas durante a sístole."
        },
        "gab": "A",
        "res": "A eritropoietina (EPO) é um hormônio sintetizado pelas células renais quando detectam hipóxia (baixo $O_2$); a EPO viaja até a medula óssea para aumentar a fabricação de glóbulos vermelhos."
    },
    {
        "enunciado": "Em dias de temperatura ambiente muito elevada, uma pessoa nota que sua urina tornou-se escassa e com coloração amarelo-escura. A que se deve essa alteração na cor e no volume da urina?",
        "alts": {
            "a": "À intensa reabsorção de água estimulada pelo ADH para compensar a perda pelo suor, concentrando os pigmentos como o urocromo.",
            "b": "Ao vazamento de bile da vesícula diretamente para o interior da bexiga urinária.",
            "c": "À queima de hemoglobina provocada pelo calor externo que mancha o filtrado renal.",
            "d": "À interrupção definitiva da filtração glomerular pelo fechamento da artéria aorta.",
            "e": "Ao aumento do número de leucócitos na urina que absorvem a luz solar refletida."
        },
        "gab": "A",
        "res": "Com a transpiração, o ADH força os rins a reabsorverem água de volta ao sangue; com menos água na urina, solutos e pigmentos normais (como o urocromo) ficam mais concentrados e escuros."
    },
    {
        "enunciado": "Tubarões e raias (peixes cartilaginosos elasmobrânquios) apresentam uma estratégia osmorregulatória única na água salgada. Qual adaptação bioquímica sanguínea caracteriza esses animais marinhos?",
        "alts": {
            "a": "Retenção de altas concentrações de ureia e óxido de trimetilamina no sangue, tornando seus tecidos isotônicos ou discretamente hipertônicos em relação ao mar.",
            "b": "Excreção de amônia em estado gasoso pelas brânquias para evitar o acúmulo de sais na boca.",
            "c": "Infiltração de queratina sólida nas escamas para impedir a circulação de sangue nos olhos.",
            "d": "Eliminação de toda a água corporal através da pele para flutuar nas ondas superficiais.",
            "e": "Transformação da água do mar em gordura pura no interior do estômago espiral."
        },
        "gab": "A",
        "res": "Os elasmobrânquios acumulam ureia no sangue protegidos pelo TMAO; isso eleva a osmolaridade interna a níveis semelhantes aos do mar, evitando a perda desidratante de água por osmose."
    },
    {
        "enunciado": "A gota (artrite gotosa) é uma doença metabólica dolorosa caracterizada pelo acúmulo de cristais nas articulações (comumente no dedão do pé). Qual excreta nitrogenada está com níveis elevados no sangue desses pacientes?",
        "alts": {
            "a": "Ácido úrico, cujos cristais de urato de sódio precipitam nas articulações provocando inflamação aguda.",
            "b": "Ureia cristalizada por excesso de ingestão de água mineral nos dias frios.",
            "c": "Amônia livre que queima as cartilagens da tíbia e do fêmur no joelho.",
            "d": "Glicose polimerizada em celulose no interior dos tendões do calcanhar.",
            "e": "Sais de cloreto de sódio que endurecem a circulação venosa da sola do pé."
        },
        "gab": "A",
        "res": "A gota decorre da hiperuricemia (excesso de ácido úrico no sangue); quando os níveis ultrapassam o limite de solubilidade, formam-se microcristais de urato que causam dor lancinante e artrite."
    },

    # -------------------------------------------------------------------------
    # NÍVEL DIFÍCIL (Questões 41 a 60 - Situações-problema ENEM / Vestibular)
    # -------------------------------------------------------------------------
    {
        "enunciado": "Em uma comemoração, um jovem ingeriu quatro copos de cerveja e observou que precisou urinar várias vezes em curto período de tempo. Na manhã seguinte, acordou com dor de cabeça, boca seca e sede intensa (ressaca). Qual é a explicação endócrina e renal para essa desidratação?",
        "alts": {
            "a": "O álcool inibiu a liberação de ADH na neuro-hipófise, impedindo a reabsorção de água nos túbulos renais e provocando diurese excessiva e desidratação corporal.",
            "b": "O etanol estimulou a secreção de aldosterona, forçando os rins a eliminarem todo o potássio nas fezes.",
            "c": "A cerveja destruiu os capilares glomerulares, fazendo o sangue vazar integralmente para a bexiga.",
            "d": "O álcool induziu a transformação de glicose em ureia no coração, reduzindo a volemia de oxigênio.",
            "e": "A bebida paralisou os ureteres, acumulando água nos alvéolos pulmonares e gerando sede."
        },
        "gab": "A",
        "res": "O álcool atua como um potente inibidor do eixo hipotálamo-hipófise.\n- **Etapa 1:** A presença de etanol no sangue bloqueia a secreção do hormônio antidiurético (ADH) pela neuro-hipófise.\n- **Etapa 2:** Sem ADH, as paredes dos túbulos coletores renais tornam-se impermeáveis à água; a água do filtrado não é reabsorvida e é perdida em grande volume na urina (poliúria alcoólica), desidratando os neurônios e causando a cefaleia e a sede da ressaca."
    },
    {
        "enunciado": "Um atleta disputa uma corrida de longa distância sob sol forte em um dia quente, suando intensamente sem reposição hídrica adequada. Ao final da prova, sua urina apresenta volume muito reduzido e cor amarelo-escura. Quais respostas hormonais integradas atuaram nos néfrons para poupar água?",
        "alts": {
            "a": "Aumento na secreção de ADH para reabsorver água livre nos ductos coletores e aumento na secreção de aldosterona para reter sódio e água nos túbulos distais.",
            "b": "Inibição total do ADH e da aldosterona para que os rins eliminem o calor na forma de suor urinário.",
            "c": "Queda na produção de eritropoietina forçando as hemácias a reterem o plasma nos músculos.",
            "d": "Liberação maciça de insulina para transformar o sal da urina em glicogênio na bexiga.",
            "e": "Fechamento permanente das artérias renais impedindo que o sangue atinja os rins na corrida."
        },
        "gab": "A",
        "res": "A resposta integrada à desidratação combina osmolalidade e volemia.\n- **Etapa 1:** A perda massiva de água pelo suor aumenta a concentração osmótica do sangue, estimulando a neuro-hipófise a liberar altas doses de ADH, que abre canais nos ductos coletores para reabsorver água.\n- **Etapa 2:** Concomitantemente, a redução do volume de sangue (volemia) e da pressão aciona o sistema renina-aldosterona no córtex da adrenal; a aldosterona retém sódio e atrai mais água por osmose, concentrando a urina ao máximo."
    },
    {
        "enunciado": "Um paciente com diabetes mellitus tipo 1 não controlado apresenta glicemia de 380 mg/dL e relata urinar muitas vezes ao dia em grande volume (poliúria), além de sede constante (polidipsia). Como a hiperglicemia no sangue gera esse aumento do volume de urina?",
        "alts": {
            "a": "O excesso de glicose filtrada excede a capacidade de reabsorção tubular, permanecendo na urina e retendo água por atração osmótica (diurese osmótica).",
            "b": "A glicose queima as células da bexiga urinária forçando o paciente a urinar por espasmos musculares.",
            "c": "O açúcar no sangue destrói o hormônio antidiurético no estômago impedindo sua absorção.",
            "d": "A glicose transforma as hemácias em cristais de oxalato que bloqueiam a reabsorção de sódio.",
            "e": "O excesso de carboidrato estimula a proliferação de bactérias que produzem água nos néfrons."
        },
        "gab": "A",
        "res": "A saturação dos transportadores tubulares provoca diurese osmótica.\n- **Etapa 1:** No glomérulo, a glicose é filtrada livremente; quando sua concentração no filtrado ultrapassa o limiar renal (~180 mg/dL), os transportadores do túbulo proximal saturam-se e não conseguem reabsorver todo o açúcar.\n- **Etapa 2:** A glicose não reabsorvida permanece na luz do néfron, elevando a pressão osmótica do líquido tubular; por osmose, a água é impedida de retornar ao sangue e é arrastada para a urina, provocando poliúria e sede reflexa."
    },
    {
        "enunciado": "Um paciente realiza exame de urina de rotina que revela a presença de albumina (proteinúria) e pequenas quantidades de glóbulos vermelhos (hematúria). Sabendo que esses componentes não atravessam a barreira de filtração em condições normais, qual diagnóstico anatômico no néfron é indicado?",
        "alts": {
            "a": "Comprometimento ou inflamação na integridade da membrana de filtração glomerular, que perdeu a seletividade e permitiu a passagem de macromoléculas e células.",
            "b": "Crescimento anormal da alça de Henle que passou a produzir hemácias no interior do rim.",
            "c": "Excesso de reabsorção de glicose no túbulo contorcido proximal que vazou para o ureter.",
            "d": "Acúmulo de bile na uretra que manchou a urina de vermelho simulando sangue.",
            "e": "Funcionamento exemplar dos ductos coletores que aumentaram a absorção de água."
        },
        "gab": "A",
        "res": "A barreira de filtração glomerular depende da integridade do endotélio e da membrana basal.\n- **Etapa 1:** Em rins saudáveis, os poros dos capilares glomerulares e as cargas negativas da membrana basal impedem rigorosamente a passagem de eritrócitos e de proteínas com peso superior a 60 kDa (como a albumina).\n- **Etapa 2:** Em processos inflamatórios (como glomerulonefrites) ou danos hipertensivos/diabéticos, a quebra da barreira física e elétrica permite o extravasamento de albumina e hemácias para a cápsula de Bowman e para a urina."
    },
    {
        "enunciado": "Se um peixe de água doce (como a carpa) for transferido bruscamente para um aquário de água salgada marinha, ele morrerá em pouco tempo desidratado. Qual desequilíbrio osmótico fatal ocorre em suas brânquias e tecidos?",
        "alts": {
            "a": "A água do mar é fortemente hipertônica em relação aos fluidos internos do peixe, provocando perda maciça e rápida de água corporal por osmose pelas brânquias.",
            "b": "O peixe absorverá tanta água do mar que suas células explodirão por lise osmótica.",
            "c": "A água salgada destrói o nodo sinoatrial do coração impedindo o fluxo de linfa.",
            "d": "O sal marinho converte a amônia do peixe em oxigênio nos túbulos renais.",
            "e": "Ocorre parada da respiração porque peixes de água doce não possuem hemoglobina."
        },
        "gab": "A",
        "res": "A disparidade osmótica inverte o fluxo de água pelas superfícies permeáveis.\n- **Etapa 1:** Os peixes dulcícolas possuem osmolaridade corporal interna de cerca de 300 mOsm/L, enquanto a água do mar atinge cerca de 1.000 mOsm/L (meio externo hiperosmótico).\n- **Etapa 2:** Em contato com o mar, a água do corpo do peixe flui rapidamente para o meio externo por osmose através das finas lamelas branquiais; desprovido de mecanismos fisiológicos para bombear sal para fora ou concentrar urina, o animal desidrata e morre."
    },
    {
        "enunciado": "Um náufrago em alto-mar sem água potável decide beber água do oceano para tentar saciar a sede. Por que essa atitude acelera a desidratação e a falência renal em vez de hidratar o organismo?",
        "alts": {
            "a": "A água do mar tem concentração de sais (~3,5%) superior à capacidade máxima dos rins humanos de concentrar a urina (~2%), exigindo mais água do corpo para excretar o sal ingerido.",
            "b": "O sal da água do mar transforma o sangue em ácido clorídrico no interior do estômago.",
            "c": "A água salgada bloqueia a sístole cardíaca paralisando o bombeamento das veias cavas.",
            "d": "O sal ingerido destrói as plaquetas provocando hemorragia imediata na bexiga.",
            "e": "A água marinha estimula a produção de glicose que consome toda a água dos músculos."
        },
        "gab": "A",
        "res": "A capacidade máxima de concentração dos rins humanos é inferior à salinidade do mar.\n- **Etapa 1:** A água do mar possui salinidade média de 35 g/L (~3,5% de sais), enquanto o rim humano consegue concentrar no máximo cerca de 2% de solutos na urina mais hiperosmótica possível.\n- **Etapa 2:** Para eliminar a quantidade de sal contida em 1 litro de água do mar ingerida, os rins precisariam produzir cerca de 1,5 litro de urina; o balanço hídrico torna-se severamente negativo, acelerando a desidratação e o colapso circulatório."
    },
    {
        "enunciado": "A transição evolutiva dos vertebrados ancestrais da água para a terra firme exigiu adaptações reprodutivas e excretoras. Por que a excreção de ácido úrico pelos répteis e aves foi fundamental para o surgimento do ovo com casca?",
        "alts": {
            "a": "O ácido úrico é insolúvel e atóxico, podendo acumular-se no interior do alantoide sem atrair água por osmose nem envenenar o embrião dentro do ovo fechado.",
            "b": "O ácido úrico atua dissolvendo a casca do ovo no momento exato da eclosão do filhote.",
            "c": "A excreção de ácido úrico elimina as bactérias que tentam invadir a gema do ovo.",
            "d": "O ácido úrico fornece calor metabólico que substitui a necessidade do choco materno.",
            "e": "Ele é convertido em albumina na gema para nutrir as penas em desenvolvimento."
        },
        "gab": "A",
        "res": "O confinamento embrionário no ovo amniótico requer excretas insolúveis.\n- **Etapa 1:** O embrião em desenvolvimento no interior do ovo fechado não pode eliminar dejetos nitrogenados para o meio externo, acumulando-os no anexo alantoide durante semanas.\n- **Etapa 2:** Se o embrião excretasse amônia ou ureia solúveis, a toxicidade e o efeito osmótico desidratariam e matariam os tecidos; o ácido úrico precipita como pasta cristalina inerte, poupando água e garantindo o desenvolvimento seguro."
    },
    {
        "enunciado": "Em pacientes com insuficiência renal crônica em estágio avançado, observa-se frequentemente o desenvolvimento de anemia crônica resistente a suplementos de ferro. Qual disfunção endócrina do parênquima renal justifica esse quadro hematológico?",
        "alts": {
            "a": "A destruição das células renais reduz drasticamente a síntese do hormônio eritropoietina (EPO), privando a medula óssea do estímulo para produzir novas hemácias.",
            "b": "Os rins com insuficiência passam a filtrar as hemácias eliminando-as integralmente na urina.",
            "c": "A falta de ureia no sangue impede que o oxigênio se ligue ao ferro na hemoglobina.",
            "d": "Ocorre aumento excessivo de insulina renal que destrói as plaquetas na veia cava.",
            "e": "A lesão renal converte os glóbulos vermelhos em glóbulos brancos de defesa alérgica."
        },
        "gab": "A",
        "res": "A anemia da doença renal crônica decorre da deficiência de eritropoietina.\n- **Etapa 1:** Os rins normais produzem cerca de 90% da eritropoietina (EPO) do organismo através de células especializadas sensíveis à tensão de oxigênio.\n- **Etapa 2:** Na perda crônica de néfrons funcionais, a produção de EPO cai a níveis insuficientes; sem esse sinal hormonal estimulador na medula óssea vermelha, a taxa de eritropoiese desaba, gerando anemia normocítica e normocrômica."
    },
    {
        "enunciado": "Um paciente que sofreu um traumatismo craniano atinge a região do hipotálamo e desenvolve uma afecção rara denominada Diabetes Insipidus central. Ele passa a urinar cerca de 15 litros por dia de urina transparente e sem glicose. Qual falha hormonal originou essa condição?",
        "alts": {
            "a": "Ausência ou deficiência na secreção do hormônio antidiurético (ADH), impedindo a reabsorção de água livre nos ductos coletores dos néfrons.",
            "b": "Destruição das células beta do pâncreas provocando perda de insulina no suco gástrico.",
            "c": "Hipersecreção de aldosterona que força a quebra de hemácias nos capilares renais.",
            "d": "Acúmulo de glicose cristalizada na uretra que impede o fechamento da bexiga.",
            "e": "Inibição das enzimas do fígado que realizam o ciclo da ureia nos hepatócitos."
        },
        "gab": "A",
        "res": "O Diabetes Insipidus central é a síndrome da deficiência de ADH.\n- **Etapa 1:** A lesão no hipotálamo ou na haste hipofisária interrompe a síntese ou a liberação do hormônio antidiurético (ADH/vasopressina) para a corrente sanguínea.\n- **Etapa 2:** Sem ADH, os canais de água (aquaporinas) não são inseridos na membrana dos ductos coletores; o rim perde a capacidade de concentrar a urina e excreta enormes volumes de fluido extremamente diluído (poliúria maciça) acompanhado de sede intensa."
    },
    {
        "enunciado": "A formação de cálculos renais (litíase urinária) de oxalato de cálcio é comum em pessoas que consomem pouca água e ingerem dietas ricas em proteínas animais e sal. Qual mecanismo físico-químico na urina explica a formação dessas 'pedras'?",
        "alts": {
            "a": "A desidratação reduz o volume do filtrado urinário, elevando a concentração e supersaturação de íons cálcio e oxalato, que se precipitam em microcristais sólidos.",
            "b": "O excesso de sal destrói as bactérias da bexiga que dissolviam o calcário na uretra.",
            "c": "A falta de água faz os glóbulos brancos secretarem cimento ósseo nos ureteres.",
            "d": "O ácido úrico queima a gordura dos rins formando pedras de colesterol vesicular.",
            "e": "Ocorre dilatação dos capilares glomerulares que acumulam dízimas de cálcio."
        },
        "gab": "A",
        "res": "A litogênese renal decorre da quebra do equilíbrio de solubilidade urinária.\n- **Etapa 1:** A baixa ingestão de água reduz o fluxo do filtrado nos néfrons, aumentando a concentração relativa de sais como oxalato e cálcio até ultrapassar o ponto de saturação da solução urinária.\n- **Etapa 2:** Com a supersaturação e a carência de inibidores naturais (como citrato), formam-se núcleos de cristalização que se agregam em cristais maiores; essas massas sólidas obstruem cálices ou ureteres, causando cólicas renais intensas."
    },
    {
        "enunciado": "Ao analisar a anatomia dos néfrons de um roedor que vive no deserto (como o rato-canguru) em comparação com um mamífero de ambiente aquático doce (como o castor), o que se verifica em relação ao comprimento da alça de Henle e qual é o significado ecológico?",
        "alts": {
            "a": "O roedor do deserto possui alças de Henle extremamente longas que geram um gradiente osmótico medular alto, permitindo reabsorver quase 100% da água do filtrado.",
            "b": "O castor possui alças de Henle dez vezes maiores para impedir a entrada de sais no sangue.",
            "c": "Ambos possuem néfrons de comprimento idêntico, pois a anatomia renal independe do clima.",
            "d": "O rato-canguru não possui alça de Henle e elimina suas excretas na forma de amônia volátil.",
            "e": "O castor acumula água nos túbulos distais para resfriar a cauda durante a natação."
        },
        "gab": "A",
        "res": "O comprimento da alça néfrica correlaciona-se com a economia de água.\n- **Etapa 1:** A alça de Henle atua como um multiplicador de contracorrente, bombeando sais na medula renal para criar um ambiente hiperosmótico ao redor dos ductos coletores.\n- **Etapa 2:** No roedor do deserto, alças de Henle extremamente longas aprofundam-se na medula criando um gradiente de atração osmótica fortíssimo; isso permite que a urina final seja extraordinariamente concentrada, permitindo que o animal sobreviva sem beber água líquida (apenas com água metabólica)."
    },
    {
        "enunciado": "Durante um quadro de hemorragia severa com queda crítica da pressão arterial, o organismo aciona o sistema Renina-Angiotensina-Aldosterona. Como a ação combinada da angiotensina e da aldosterona atua para evitar o choque hipovolêmico?",
        "alts": {
            "a": "A angiotensina promove vasoconstrição arteriolar imediata e estimula a aldosterona a reabsorver sódio e água nos rins, restaurando a pressão arterial e a volemia.",
            "b": "A angiotensina dilata todos os vasos corporais e a aldosterona elimina o sangue na urina.",
            "c": "Ambos os hormônios paralisam a respiração celular para economizar o oxigênio arterial.",
            "d": "A aldosterona converte a ureia em glicose para fornecer energia ao coração em diástole.",
            "e": "A renina atua digerindo a hemoglobina livre para diminuir o tamanho dos capilares."
        },
        "gab": "A",
        "res": "O eixo renina-angiotensina-aldosterona atua na vasoconstrição e na retenção volêmica.\n- **Etapa 1:** A angiotensina II liga-se a receptores nos vasos sanguíneos promovendo potente vasoconstrição sistêmica, elevando a resistência vascular periférica em poucos minutos.\n- **Etapa 2:** Concomitantemente, a angiotensina II estimula a secreção de aldosterona no córtex da adrenal; a aldosterona reabsorve sódio e água nos túbulos distais e coletores, expandindo o volume de sangue (volemia) e sustentando a pressão arterial."
    },
    {
        "enunciado": "Nas primeiras 24 horas após uma grande cirurgia sob anestesia geral, é fisiologicamente esperado que o paciente apresente volume urinário reduzido (oligúria transitória) mesmo recebendo soro na veia. Qual é a causa hormonal desse fenômeno pós-cirúrgico?",
        "alts": {
            "a": "O estresse do procedimento e o trauma tecidual disparam a liberação reflexa aumentada de ADH e aldosterona, retendo água e sódio para proteger o volume circulante.",
            "b": "A anestesia destrói os dois rins do paciente exigindo hemodiálise permanente no hospital.",
            "c": "O paciente perde toda a capacidade de produzir urina por quebra da hemoglobina no fígado.",
            "d": "A bexiga sofre contração espástica permanente que impede a passagem de líquido para os ureteres.",
            "e": "Ocorre secreção de amônia pelo estômago que queima os capilares glomerulares do néfron."
        },
        "gab": "A",
        "res": "A resposta endócrina ao estresse cirúrgico prioriza a conservação de líquidos.\n- **Etapa 1:** A estimulação simpática provocada pela incisão cirúrgica, dor e anestésicos ativa o hipotálamo e as adrenais a liberarem mediadores de estresse (cortisol, adrenalina, ADH e aldosterona).\n- **Etapa 2:** Níveis elevados de ADH e aldosterona forçam os néfrons a reabsorverem praticamente toda a água e sódio filtrados, resultando em menor débito urinário nas primeiras 24 horas como mecanismo homeostático de proteção contra hipotensão."
    },
    {
        "enunciado": "Em exames bioquímicos de rotina, a dosagem de ureia e creatinina no soro sanguíneo é o principal método para avaliar a função renal. Por que a elevação dessas duas substâncias no sangue indica perda de função dos rins?",
        "alts": {
            "a": "Porque a ureia e a creatinina são resíduos eliminados quase exclusivamente pela filtração renal; se os rins falham, elas deixam de ser excretadas e acumulam-se no sangue.",
            "b": "Porque a creatinina é um hormônio que estimula a produção de hemácias no interior do baço.",
            "c": "Porque a ureia é produzida nos rins e, quando eles adoecem, vazam esse mineral para a circulação.",
            "d": "Porque esses compostos transformam o plasma em suco pancreático destruindo os vasos capilares.",
            "e": "Porque a elevação de creatinina indica que o paciente parou de praticar musculação esportiva."
        },
        "gab": "A",
        "res": "Ureia e creatinina são marcadores clássicos de filtração glomerular.\n- **Etapa 1:** A creatinina (derivada do metabolismo muscular) e a ureia (do catabolismo proteico) são filtradas nos glomérulos e eliminadas continuamente na urina em taxas previsíveis.\n- **Etapa 2:** Quando a taxa de filtração glomerular (TFG) desaba devido à perda de néfrons funcionais, a depuração desses metabólitos é interrompida e eles acumulam-se na corrente sanguínea proporcionalmente à gravidade da lesão renal."
    },
    {
        "enunciado": "Pacientes que fazem uso contínuo de medicamentos diuréticos eliminam maior volume de urina e apresentam diminuição da pressão arterial. Qual é o mecanismo de transporte iônico nos túbulos renais alterado por esses medicamentos?",
        "alts": {
            "a": "Os diuréticos inibem a reabsorção ativa de sódio nos túbulos do néfron; o sódio que permanece no filtrado atrai água por osmose, aumentando o volume urinário.",
            "b": "Os remédios convertem o potássio em oxigênio livre que evapora através da uretra.",
            "c": "Eles estimulam a absorção de proteínas da urina de volta para a artéria aorta do paciente.",
            "d": "Eles paralisam a contração do ventrículo direito diminuindo a hematose nos alvéolos.",
            "e": "Os diuréticos destroem a camada de queratina que reveste a mucosa interna da bexiga."
        },
        "gab": "A",
        "res": "A inibição da reabsorção de sódio induz diurese por gradiente osmótico.\n- **Etapa 1:** Fármacos diuréticos (como furosemida ou hidroclorotiazida) bloqueiam transportadores de sódio ($Na^+$) e cloreto ($Cl^-$) na alça de Henle ou no túbulo distal.\n- **Etapa 2:** A maior quantidade de solutos iônicos retida no lúmen tubular exerce força osmótica que impede a água de retornar ao sangue; a água é excretada na urina, diminuindo a volemia plasmática e a pressão hidrostática arterial."
    },
    {
        "enunciado": "Ao entrar em uma piscina com água gelada ou nadar no mar no inverno, as pessoas costumam sentir vontade rápida de urinar ('diurese pelo frio'). Qual mecanismo circulatório e endócrino explica essa reação do corpo?",
        "alts": {
            "a": "O frio provoca vasoconstrição periférica na pele, deslocando sangue para os órgãos internos e ativando barorreceptores que inibem temporariamente a liberação de ADH.",
            "b": "A baixa temperatura destrói o músculo detrusor da bexiga provocando vazamento reflexo de urina.",
            "c": "A água fria entra diretamente pelos poros da pele acumulando-se nos ureteres dos rins.",
            "d": "Ocorre aumento na síntese de hemoglobina que queima a glicose do plasma nas pernas.",
            "e": "O frio estimula as glândulas sudoríparas a liberarem urina diretamente nas axilas."
        },
        "gab": "A",
        "res": "A redistribuição de fluxo térmico induz a inibição central do ADH.\n- **Etapa 1:** A baixa temperatura ambiental promove vasoconstrição nas arteríolas cutâneas para poupar calor, deslocando um volume apreciável de sangue da periferia para a circulação central profunda.\n- **Etapa 2:** O aumento de pressão nas cavidades cardíacas centrais estimula barorreceptores, que interpretam o sinal como excesso de líquido e inibem a liberação de ADH na neuro-hipófise; os néfrons diminuem a reabsorção de água e enchem a bexiga rapidamente."
    },
    {
        "enunciado": "A cistite bacteriana é uma infecção urinária comum na população. Por que as mulheres apresentam maior vulnerabilidade anatômica a esse tipo de infecção em comparação aos homens?",
        "alts": {
            "a": "A uretra feminina tem menor comprimento (~4 cm) e sua terminação externa localiza-se muito próxima ao ânus, facilitando a ascensão de bactérias intestinais até a bexiga.",
            "b": "O sistema imunológico das mulheres não produz anticorpos da classe IgG contra bactérias.",
            "c": "Os rins femininos produzem urina desprovida de sais que atua como alimento para fungos.",
            "d": "As mulheres possuem dois canais uretrais que dividem o fluxo de urina pela metade.",
            "e": "A bexiga feminina armazena urina por meses sem sofrer contração muscular voluntária."
        },
        "gab": "A",
        "res": "A anatomia da uretra é o fator de risco preponderante para infecções ascendentes.\n- **Etapa 1:** A uretra feminina é muito mais curta (~4 cm) que a masculina (~20 cm), e seu meato uretral externo localiza-se próximo à vagina e ao ânus (região de colonização por Escherichia coli da microbiota fecal).\n- **Etapa 2:** O trajeto curto reduz a distância que os microrganismos precisam percorrer contra o fluxo urinário para atingir e colonizar a mucosa da bexiga urinária, elevando a incidência de infecções do trato urinário baixo."
    },
    {
        "enunciado": "Em trabalhadores que realizam esforço físico sob altas temperaturas por meses, observa-se que o suor torna-se gradativamente menos salgado (mais diluído) que o de pessoas não adaptadas ao calor. Qual adaptação hormonal explica essa economia de sais?",
        "alts": {
            "a": "A aclimatação eleva a secreção de aldosterona, que estimula a reabsorção de sódio nos ductos das glândulas sudoríparas da pele antes que o suor seja eliminado.",
            "b": "O calor queima os sais minerais da derme transformando-os em gás oxigênio livre.",
            "c": "Os leucócitos passam a fagocitar o cloreto de sódio acumulado nas unhas das mãos.",
            "d": "A hipófise para de produzir hormônio antidiurético eliminando o sal na urina noturna.",
            "e": "Ocorre fechamento definitivo dos poros sudoríparos com transpiração exclusivamente pulmonar."
        },
        "gab": "A",
        "res": "A aldosterona atua nos ductos secretores sudoríparos para poupar eletrólitos.\n- **Etapa 1:** O estresse térmico crônico e a perda contínua de fluidos estimulam as adrenais a aumentarem a secreção basal do mineralocorticoide aldosterona.\n- **Etapa 2:** A aldosterona atua nas células dos ductos das glândulas sudoríparas da pele, aumentando a taxa de reabsorção de íons sódio ($Na^+$) e cloreto ($Cl^-$) de volta para o sangue antes da expulsão do suor, poupando sais e prevenindo a hiponatremia."
    },
    {
        "enunciado": "Pessoas com gota sofrem crises de artrite aguda devido à precipitação de cristais de urato de sódio nas articulações. Por que o tratamento médico prescreve aumento expressivo na ingestão diária de água e redução no consumo de carnes e bebidas alcoólicas?",
        "alts": {
            "a": "As carnes são ricas em purinas que geram ácido úrico, o álcool prejudica a excreção renal de urato, e a água abundante dilui a urina evitando a supersaturação e cristalização.",
            "b": "A carne vermelha converte a ureia em glicose acelerando a inflamação dos tendões do pé.",
            "c": "A água pura destrói as plaquetas que estavam acumulando cálcio na cartilagem articular.",
            "d": "O álcool reage com a hemoglobina transformando o sangue em cristais de oxalato no joelho.",
            "e": "A carne queima o hormônio ADH impedindo a filtração do sangue nos glomérulos dos rins."
        },
        "gab": "A",
        "res": "A prevenção de crises gotosas apoia-se no controle de substrato e na solubilidade renal.\n- **Etapa 1:** Proteínas de carnes vermelhas contêm alta densidade de ácidos nucleicos (purinas), cuja degradação hepática gera ácido úrico; além disso, o etanol inibe a secreção tubular renal de ácido úrico, elevando sua taxa sérica.\n- **Etapa 2:** A hidratação volumosa expande o volume do filtrado urinário e dilui os níveis de urato no sangue e nos néfrons, impedindo que a concentração alcance o ponto de saturação e precipite cristais pontiagudos de urato nas articulações."
    },
    {
        "enunciado": "Em um quadro de choque circulatório grave em que a pressão arterial sistólica do paciente despenca para menos de 50 mmHg, observa-se que os rins interrompem imediatamente a produção de urina (anúria aguda reflexa). Qual é a explicação hemodinâmica para essa parada na filtração?",
        "alts": {
            "a": "A filtração depende da pressão hidrostática do sangue superar as pressões contrárias na cápsula; quando a pressão arterial cai abaixo do limiar de oposição, a pressão efetiva de filtração torna-se nula.",
            "b": "Os rins sofrem destruição mecânica irreversível em menos de um segundo de hipotensão.",
            "c": "O paciente passa a eliminar toda a urina através dos alvéolos pulmonares pela tosse.",
            "d": "A bexiga contrai-se com tanta força que empurra a urina de volta para o ventrículo esquerdo.",
            "e": "A queda de pressão faz o hormônio ADH transformar todo o plasma em queratina rígida."
        },
        "gab": "A",
        "res": "A dinâmica de filtração glomerular depende de uma pressão líquida positiva.\n- **Etapa 1:** A pressão que empurra o sangue para a cápsula de Bowman (pressão hidrostática capilar glomerular, ~50 a 60 mmHg) é contrabalançada pela pressão coloidosmótica das proteínas plasmáticas (~30 mmHg) e pela pressão hidrostática da própria cápsula (~15 mmHg), somando ~45-50 mmHg de forças de oposição.\n- **Etapa 2:** Se a pressão arterial sistólica cai abaixo de 50 mmHg, a pressão nos capilares do glomérulo torna-se insuficiente para superar as forças resistentes (pressão efetiva de filtração $\le 0$), interrompendo a formação do filtrado glomerular (anúria funcional de choque)."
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
    linhas.append('objeto_de_conhecimento: "Fisiologia Humana IV: Sistema Excretor, Fisiologia Renal, Formação da Urina, Equilíbrio Hidroeletrolítico e Osmorregulação"')
    linhas.append('ebook_fonte: "em-bio-c39-obj1-fisiologia-humana-excrecao-osmorregulacao.md"')
    linhas.append('habilidades: "EM13CNT202, EM13CNT302"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: Fisiologia Humana IV — Sistema Excretor e Osmorregulação")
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

        linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: fisiologia-humana-excrecao-osmorregulacao -->")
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
    linhas.append("1. AIRES, Margarida de Mello. *Fisiologia*. 5. ed. Rio de Janeiro: Guanabara Koogan, 2018.")
    linhas.append("2. BERNE, Robert M.; LEVY, Matthew N.; KOEPPEN, Bruce M.; STANTON, Bruce A. *Fisiologia*. 6. ed. Rio de Janeiro: Elsevier, 2009.")
    linhas.append("3. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("4. GUYTON, Arthur C.; HALL, John E. *Tratado de Fisiologia Médica*. 13. ed. Rio de Janeiro: Elsevier, 2017.")
    linhas.append("5. JUNQUEIRA, Luiz Carlos Uchoa; CARNEIRO, José. *Histologia Básica: texto e atlas*. 13. ed. Rio de Janeiro: Guanabara Koogan, 2018.")
    linhas.append("6. SILVERTHORN, Dee Unglaub. *Fisiologia Humana: uma abordagem integrada*. 7. ed. Porto Alegre: Artmed, 2017.")

    return "\n".join(linhas)

if __name__ == "__main__":
    caminho_base = os.path.dirname(os.path.abspath(__file__))
    draft_path = os.path.join(caminho_base, "temp_draft_bio_em_c39_recalib.md")
    dest_path = os.path.join(
        caminho_base,
        "content", "medio", "volume-unico", "biologia",
        "cap-39-fisiologia-humana-excrecao-osmorregulacao", "ebooks",
        "em-bio-c39-obj1-fisiologia-humana-excrecao-osmorregulacao-exercicios.md"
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
        print("[SUCESSO] Capítulo 39 RECALIBRADO e homologado com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

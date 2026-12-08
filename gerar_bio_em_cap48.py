# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 48: Biologia Molecular - Dogma Central e Regulação da Expressão Gênica
Padrão-Ouro Educamob / ENEM e Grandes Vestibulares (15 a 17 anos).
"""

import sys
import os
import subprocess
import difflib

raw_questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20) — 1 passo cognitivo
    # =========================================================================
    {
        "enunciado": "A replicação do DNA celular é classificada como semiconservativa porque, ao final do processo de duplicação:",
        "correta": "Cada nova molécula de DNA é formada por uma fita original parental e uma fita recém-sintetizada.",
        "distratores": [
            "Ambas as fitas parentais se degradam totalmente para formar duas moléculas constituídas apenas de novos nucleotídeos.",
            "As duas fitas recém-produzidas se unem em uma hélice separada das duas fitas matrizes intactas.",
            "Apenas uma das moléculas filhas herda o material genético original, enquanto a outra herda RNA.",
            "Ocorre a conservação exclusiva dos telômeros, perdendo-se as sequências centrais do cromossomo."
        ],
        "res": "A experiência de Meselson e Stahl comprovou o modelo semiconservativo: cada dupla-hélice filha retém uma fita molde intacta da molécula original e incorpora uma fita complementar recém-sintetizada."
    },
    {
        "enunciado": "Qual enzima atua na abertura da dupla-hélice de DNA durante a replicação, rompendo as ligações de hidrogênio entre as bases nitrogenadas?",
        "correta": "DNA helicase, que separa as fitas abrindo a forquilha de replicação.",
        "distratores": [
            "DNA ligase, que cria pontes de hidrogênio entre nucleotídeos livres.",
            "RNA polimerase, que remove nucleotídeos das extremidades teloméricas.",
            "Peptidil-transferase, que catalisa a quebra de ligações fosfodiéster.",
            "Topoisomerase, que une os fragmentos de Okazaki da fita contínua."
        ],
        "res": "A DNA helicase é responsável por desenovelar a dupla-hélice e romper as ligações de hidrogênio entre as bases nitrogenadas complementares, permitindo a progressão da forquilha de duplicação."
    },
    {
        "enunciado": "A enzima topoisomerase (ou DNA girase em bactérias) desempenha qual papel funcional essencial na forquilha de replicação?",
        "correta": "Aliviar a tensão torcional gerada pelo superenrolamento à frente da forquilha de duplicação.",
        "distratores": [
            "Sintetizar pequenos iniciadores de RNA complementares à fita molde.",
            "Adicionar desoxirribonucleotídeos na extremidade 5' livre do primer.",
            "Degradar os primers de RNA após o término da polimerização da fita retardada.",
            "Realizar a ligação covalente entre riboses adjacentes no núcleo celular."
        ],
        "res": "À medida que a helicase avança desenrolando a dupla-fita, surge forte tensão torcional. A topoisomerase corta e religa momentaneamente as fitas, aliviando o estresse torcional."
    },
    {
        "enunciado": "Por que a DNA polimerase necessita da atividade da enzima primase para iniciar a polimerização de uma fita de DNA?",
        "correta": "Porque a DNA polimerase exige uma extremidade 3'-OH livre pré-existente fornecida pelo iniciador de RNA.",
        "distratores": [
            "Porque a primase transforma o DNA nuclear em moléculas lineares de fita simples.",
            "Porque os desoxirribonucleotídeos só se ligam a fitas duplas sem primers.",
            "Porque a DNA polimerase só reconhece uracilas como molde inicial.",
            "Porque a primase fornece energia na forma de ATP para a formação de telômeros."
        ],
        "res": "As DNA polimerases são incapazes de iniciar uma fita de novo; elas precisam de uma ponta 3'-OH livre, papel desempenhado pelo primer sintetizado pela primase."
    },
    {
        "enunciado": "A fita retardada (lagging strand) da forquilha de replicação é sintetizada de maneira descontínua, gerando pequenos segmentos denominados:",
        "correta": "Fragmentos de Okazaki, que posteriormente são unidos covalentemente pela DNA ligase.",
        "distratores": [
            "Íntrons ribossômicos, que são exportados para fora do envoltório nuclear.",
            "Códons de terminação, que bloqueiam a adição de aminoácidos à fita.",
            "Sequências TATA box, que atraem fatores gerais de transcrição gênica.",
            "Telômeros primários, que degradam o cromossomo após a mitose."
        ],
        "res": "Como a síntese ocorre exclusivamente no sentido 5' para 3', a fita retardada cresce em direção oposta ao avanço da forquilha, gerando os fragmentos de Okazaki."
    },
    {
        "enunciado": "Qual é a função da enzima DNA ligase durante a etapa de finalização da duplicação do material genético?",
        "correta": "Formar a ligação fosfodiéster unindo os fragmentos de Okazaki adjacentes.",
        "distratores": [
            "Adicionar capuz de 7-metilguanosina na ponta 5' das moléculas de DNA.",
            "Remover os éxons não codificantes da dupla-hélice nuclear.",
            "Sintetizar nucleotídeos de adenina para formar a cauda poli-A terminal.",
            "Cortar ligações peptídicas que prendem as histonas aos cromossomos."
        ],
        "res": "A DNA ligase catalisa a união covalente (ligação fosfodiéster) entre a extremidade 3'-OH de um fragmento e o grupo 5'-fosfato do fragmento vizinho."
    },
    {
        "enunciado": "Em eucariontes, o processo de transcrição consiste fundamentalmente em:",
        "correta": "Copiar a informação de uma fita molde de DNA para a síntese de uma molécula complementar de RNA.",
        "distratores": [
            "Traduzir sequências de aminoácidos citoplasmáticos diretamente em DNA nuclear.",
            "Duplicar integralmente as duas fitas da molécula de DNA antes da divisão celular.",
            "Unir ribossomos às membranas do retículo endoplasmático liso.",
            "Degradar RNA mensageiro defeituoso no interior de lisossomos secundários."
        ],
        "res": "A transcrição é a síntese de uma fita de RNA utilizando como molde uma das fitas de DNA, sob catálise da enzima RNA polimerase."
    },
    {
        "enunciado": "Na transcrição gênica, a RNA polimerase reconhece e se liga a uma região específica do DNA denominada:",
        "correta": "Região promotora (promotor), que sinaliza o local e a direção do início da transcrição.",
        "distratores": [
            "Códon de parada (stop códon), que desencadeia a separação ribossômica.",
            "Anticódon transportador, que carrega o aminoácido ativado.",
            "Corpúsculo de Barr, que inativa a síntese protéica no citoplasma.",
            "Sítio catalítico P, que executa o corte de bases nitrogenadas alteradas."
        ],
        "res": "O promotor é a sequência de DNA (como a TATA box) reconhecida pela maquinaria transcricional para posicionar a RNA polimerase no ponto correto de início."
    },
    {
        "enunciado": "Se a fita molde de DNA possui a sequência 3'-TAC-GGC-TTA-5', a fita de RNA mensageiro transcrita terá a sequência:",
        "correta": "5'-AUG-CCG-AAU-3'.",
        "distratores": [
            "5'-AUG-CCG-AAT-3'.",
            "5'-UAC-GGC-UUA-3'.",
            "3'-AUG-CCG-AAU-5'.",
            "5'-ATG-CCG-AAT-3'."
        ],
        "res": "O emparelhamento é complementar e antiparalelo: Timina pareia com Adenina, Adenina com Uracila no RNA, Citosina com Guanina e Guanina com Citosina (3'-TAC-GGC-TTA-5' gera 5'-AUG-CCG-AAU-3')."
    },
    {
        "enunciado": "O pré-RNA mensageiro em células eucarióticas passa por modificações pós-transcricionais. Uma dessas modificações na extremidade 5' é a adição de:",
        "correta": "Um capuz de 7-metilguanosina (5'-cap), que protege o RNA contra exonucleases e auxilia na ligação ao ribossomo.",
        "distratores": [
            "Uma cauda de poli-timina (poli-T), que orienta o transporte ativo pelo complexo nuclear.",
            "Uma sequência promotora TATA, que atrai fatores de liberação ribossômica.",
            "Um íntron de interferência, que bloqueia a tradução de genes mitocondriais.",
            "Um fosfato cíclico terminal, que transforma o RNA mensageiro em RNA transportador."
        ],
        "res": "O capeamento 5' adiciona uma 7-metilguanosina invertida, protegendo o transcrito contra a degradação e atuando como sítio de reconhecimento para o ribossomo."
    },
    {
        "enunciado": "A modificação na ponta 3' do RNA mensageiro de eucariontes que confere estabilidade e regula sua vida média celular é:",
        "correta": "A cauda poli-A, formada por uma longa cadeia de resíduos de adenina.",
        "distratores": [
            "A inserção de dez bases de uracila metilada em loop fechado.",
            "A ligação covalente a uma subunidade ribossômica maior.",
            "O anel lipídico de esterilização enzimática.",
            "A incorporação de peptídeos sinais para secreção citoplasmática."
        ],
        "res": "A poliadenilação consiste na adição enzimática de 100 a 250 resíduos de adenina na extremidade 3', retardando a degradação e facilitando a exportação nuclear."
    },
    {
        "enunciado": "O processo de splicing celular no processamento do pré-RNA mensageiro consiste na:",
        "correta": "Remoção dos íntrons e união contígua dos éxons para formar o RNA mensageiro maduro.",
        "distratores": [
            "Eliminação dos éxons funcionais e retenção exclusiva dos íntrons não codificantes.",
            "Degradação das pontes dissulfeto presentes nas proteínas histonas.",
            "Substituição de todas as citosinas do transcrito por timinas funcionais.",
            "Quebra do RNA mensageiro maduro em fragmentos de vinte nucleotídeos livres."
        ],
        "res": "No splicing convencional, as regiões não codificantes (íntrons) são retiradas pelo spliceossomo, enquanto os fragmentos expressos (éxons) são reunidos."
    },
    {
        "enunciado": "O que caracteriza o splicing alternativo e qual sua consequência direta para a expressão gênica em eucariontes?",
        "correta": "Permite que um mesmo gene gere múltiplos tipos de RNA maduro e diferentes isoformas de proteínas.",
        "distratores": [
            "Converte DNA mitocondrial em DNA cromossômico sem utilização de enzimas de restrição.",
            "Elimina a necessidade de ribossomos para a tradução citoplasmática.",
            "Gera a duplicação espontânea do número total de cromossomos na meiose.",
            "Substitui completamente o RNA mensageiro por moléculas de glicogênio de reserva."
        ],
        "res": "O splicing alternativo combina diferentes éxons de um mesmo transcrito primário, permitindo que um único gene codifique várias proteínas distintas."
    },
    {
        "enunciado": "Dizer que o código genético é 'degenerado' ou 'redundante' significa que:",
        "correta": "Diferentes trincas de códons podem codificar o mesmo aminoácido.",
        "distratores": [
            "Um mesmo códon pode determinar dezenas de aminoácidos diferentes conforme o tecido.",
            "O código genético perde sua função ao longo do envelhecimento celular.",
            "Cada aminoácido existente na natureza só pode ser codificado por um único códon.",
            "As bases nitrogenadas se degradam espontaneamente durante a síntese de proteínas."
        ],
        "res": "A degeneração do código refere-se ao fato de que, existindo 61 códons para 20 aminoácidos (excluindo os 3 códons de parada), a maioria dos aminoácidos é especificada por mais de um códon."
    },
    {
        "enunciado": "Qual é o códon de iniciação clássico presente no RNA mensageiro e qual aminoácido ele codifica em eucariontes?",
        "correta": "AUG, que codifica o aminoácido metionina.",
        "distratores": [
            "UAA, que codifica o aminoácido leucina.",
            "UAG, que codifica o aminoácido triptofano.",
            "UGA, que codifica o aminoácido glicina.",
            "CCG, que codifica o aminoácido fenilalanina."
        ],
        "res": "O códon AUG sinaliza o sítio de partida para o ribossomo iniciar a síntese proteica, determinando a incorporação da metionina."
    },
    {
        "enunciado": "Os códons UAA, UAG e UGA presentes no RNA mensageiro desempenham qual função no processo de tradução?",
        "correta": "Atuam como códons de parada (stop codons), determinando o término da síntese da cadeia polipeptídica.",
        "distratores": [
            "Sintetizam a cauda poli-A diretamente sobre a membrana do retículo.",
            "Codificam aminoácidos essenciais modificados contendo enxofre.",
            "Fazem a ligação covalente entre a subunidade menor do ribossomo e o nucleólo.",
            "Desativam permanentemente o promotor transcricional na cromatina."
        ],
        "res": "Esses três códons não codificam aminoácidos normais; eles são reconhecidos por fatores de liberação que promovem a dissociação do complexo de tradução."
    },
    {
        "enunciado": "A molécula adaptadora que carrega um aminoácido específico em uma extremidade e apresenta um anticódon na outra é o:",
        "correta": "RNA transportador (RNAt).",
        "distratores": [
            "RNA ribossômico (RNAr).",
            "DNA polimerase mitocondrial.",
            "Spliceossomo primário.",
            "Complexo de poro nuclear."
        ],
        "res": "O RNA transportador faz a ponte física entre a mensagem genética (códons do RNAm) e os monômeros proteicos (aminoácidos ligados na ponta 3'-CCA)."
    },
    {
        "enunciado": "O ribossomo celular possui três sítios fundamentais para a dinâmica dos RNAt durante a tradução. São eles:",
        "correta": "Sítio A (aminoacil), sítio P (peptidil) e sítio E (exit/saída).",
        "distratores": [
            "Sítio alfa, sítio beta e sítio gama de clivagem lisossômica.",
            "Sítio 5', sítio 3' e sítio de replicação semiconservativa.",
            "Sítio TATA, sítio CAAT e sítio enhancer de cromatina.",
            "Sítio condutor, sítio receptor e sítio de translocação fosfórica."
        ],
        "res": "O sítio A recebe o novo RNAt carregado; o sítio P segura a cadeia peptídica em crescimento; o sítio E libera o RNAt descarregado após a translocação."
    },
    {
        "enunciado": "No modelo do óperon da lactose em Escherichia coli, qual molécula atua como indutor desativando o repressor proteico?",
        "correta": "A alolactose (derivada da lactose disponível no meio celular).",
        "distratores": [
            "O oxigênio molecular livre dissolvido no citoplasma bacteriano.",
            "A enzima DNA girase em estado desfosforilado no nucleoide.",
            "O ácido desoxirribonucleico em fita dupla circular intacta.",
            "O peptídeo sinal de exportação para a membrana plasmática."
        ],
        "res": "Quando a lactose está presente, converte-se em alolactose, que se liga à proteína repressora LacI, causando mudança conformacional que solta o repressor do operador."
    },
    {
        "enunciado": "A modificação epigenética caracterizada pela ligação de grupos acetil às caudas de histonas resulta em:",
        "correta": "Descondensação da cromatina (eucromatina), facilitando o acesso da RNA polimerase e estimulando a transcrição.",
        "distratores": [
            "Empacotamento denso da cromatina (heterocromatina), silenciando totalmente o gene.",
            "Mutação pontual que altera a sequência de bases nitrogenadas do DNA.",
            "Degradação lisossômica imediata das moléculas de DNA nuclear.",
            "Formação de pontes cruzadas irreversíveis que impedem a divisão mitótica."
        ],
        "res": "A acetilação neutraliza as cargas positivas das lisinas nas histonas, reduzindo sua atração pelo DNA fosfatado e relaxando a fibra cromatínica para a transcrição."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos
    # =========================================================================
    {
        "enunciado": "Considere que uma fita de DNA em replicação possui a sequência 5'-GATCGA-3'. A fita recém-sintetizada complementar crescerá em qual orientação e com qual sequência?",
        "correta": "Crescerá na orientação 5' para 3', apresentando a sequência 5'-TCGATC-3'.",
        "distratores": [
            "Crescerá na orientação 3' para 5', apresentando a sequência 3'-CUAGCU-5'.",
            "Crescerá na orientação 5' para 3', apresentando a sequência 5'-CTAGCT-3'.",
            "Crescerá na orientação 3' para 5', apresentando a sequência 3'-AUCGAU-5'.",
            "Crescerá na orientação 5' para 3', apresentando a sequência 5'-GAUCGA-3'."
        ],
        "res": "A síntese ocorre sempre no sentido 5'->3'. Como a fita molde é 5'-GATCGA-3', sua fita complementar antiparalela é 3'-CTAGCT-5', cuja leitura convencional 5'->3' é 5'-TCGATC-3'."
    },
    {
        "enunciado": "A telomerase é uma ribonucleoproteína que impede o encurtamento cromossômico em células com alta capacidade proliferativa. Seu mecanismo envolve:",
        "correta": "Utilizar uma molécula própria de RNA como molde para estender as extremidades 3' do DNA cromossômico por retrotranscrição.",
        "distratores": [
            "Cortar os fragmentos de Okazaki que não contêm promotores funcionais.",
            "Converter ribose em desoxirribose nas fitas recém-duplicadas do núcleo.",
            "Adicionar pares de uracila na fita contínua para acelerar a forquilha.",
            "Inibir a DNA helicase no final da interfase celular."
        ],
        "res": "A telomerase contém um RNA interno que serve de molde para sintetizar repetições de DNA telomérico (ação de transcriptase reversa), compensando a perda do primer terminal."
    },
    {
        "enunciado": "Durante a transcrição eucariótica, o reconhecimento da sequência de DNA denominada TATA box pelos fatores basais de transcrição resulta em:",
        "correta": "Posicionamento preciso da RNA polimerase II sobre o sítio exato de início da síntese do RNA mensageiro.",
        "distratores": [
            "Deslocamento do ribossomo diretamente para o retículo endoplasmático rugoso.",
            "Bloqueio da dissociação das histonas durante o período S da interfase.",
            "Degradação do promotor pela ação catalítica de exonucleases nucleares.",
            "Ligação covalente de aminoácidos nas pontas dos RNAs transportadores."
        ],
        "res": "A TATA box localiza-se na região promotora. Os fatores de transcrição (como TFIID/TBP) ligam-se a ela e recrutam a RNA polimerase II no alinhamento correto."
    },
    {
        "enunciado": "Em uma cultura bacteriana exposta simultaneamente a altas concentrações de glicose e lactose, o que ocorre com a transcrição do óperon de lactose?",
        "correta": "A transcrição do óperon de lactose permanece em níveis mínimos porque os níveis de AMP cíclico (AMPc) são baixos e o complexo CAP-AMPc não se forma.",
        "distratores": [
            "A transcrição do óperon de lactose atinge seu nível máximo para consumir toda a lactose antes da glicose.",
            "O repressor LacI é destruído termicamente pela presença de glicose no meio de cultura.",
            "A bactéria paralisa a síntese de proteínas constitutivas e entra em lise imediata.",
            "Ocorre a transcrição imediata exclusiva do gene lacZ sem envolver o operador."
        ],
        "res": "A glicose exerce repressão por catabólito: inibe a adenilato ciclase, mantendo baixos os níveis de AMPc. Sem CAP-AMPc ligado ao promotor, a transcrição é residual."
    },
    {
        "enunciado": "A metilação do DNA em eucariontes ocorre predominantemente em citosinas adjacentes a guaninas (ilhas CpG) e está correlacionada com:",
        "correta": "O silenciamento transcricional estável e a condensação da cromatina na região promotora do gene.",
        "distratores": [
            "A hiperativação da transcrição por favorecer a ligação da RNA polimerase.",
            "A expulsão definitiva das histonas do interior do carioplasma.",
            "A conversão do DNA de fita dupla em moléculas circulares mitocondriais.",
            "A diminuição da taxa de replicação durante a fase G1 do ciclo celular."
        ],
        "res": "Grupos metil ligados a citosinas em ilhas CpG recrutam proteínas de repressão e desacetilases de histonas, resultando em heterocromatinização e silenciamento gênico."
    },
    {
        "enunciado": "O mecanismo de RNA de interferência (RNAi) mediado por microRNAs (miRNAs) regula a expressão gênica ao nível pós-transcricional através de:",
        "correta": "Pareamento com o RNA mensageiro alvo no citoplasma, levando à sua degradação ou ao bloqueio de sua tradução pelo complexo RISC.",
        "distratores": [
            "Incorporação de novos aminoácidos sintéticos na cadeia polipeptídica em síntese.",
            "Alteração da sequência nucleotídica dos íntrons antes do término do splicing.",
            "Fosforilação direta da RNA polimerase para aumentar a taxa de elongação.",
            "Estímulo à síntese de novos ribossomos no interior do nucléolo celular."
        ],
        "res": "Os miRNAs ligam-se ao complexo RISC e, por pareamento de bases com sequências do RNAm alvo, promovem clivagem do transcrito ou repressão de sua tradução."
    },
    {
        "enunciado": "Se um segmento de RNA mensageiro maduro apresenta a sequência 5'-AUG-GCA-UUC-UGA-3', a sequência de anticódons nos RNAt que participam da síntese é:",
        "correta": "3'-UAC-5', 3'-CGU-5' e 3'-AAG-5', sem RNAt para o códon UGA de término.",
        "distratores": [
            "5'-UAC-5', 5'-CGU-5', 5'-AAG-5' e 5'-ACU-3' para todos os quatro códons.",
            "3'-ATG-5', 3'-GCA-5', 3'-TTC-5' e 3'-TGA-5' contendo timinas ativas.",
            "3'-AUG-5', 3'-GCA-5' e 3'-UUC-5' idênticos aos códons da matriz.",
            "5'-CAU-3', 5'-ACG-3' e 5'-CUU-3' com encaixe no sítio de saída do ribossomo."
        ],
        "res": "Os códons codificantes são AUG (anticódon 3'-UAC-5'), GCA (anticódon 3'-CGU-5') e UUC (anticódon 3'-AAG-5'). UGA é stop códon, reconhecido por fator de liberação proteico, não por RNAt."
    },
    {
        "enunciado": "A fidelidade da tradução genética depende criticamente da ação das enzimas aminoacil-RNAt sintetases. Essas enzimas têm como função:",
        "correta": "Ligar com alta especificidade cada aminoácido ao seu respectivo RNA transportador correspondente, consumindo ATP.",
        "distratores": [
            "Cortar o pré-RNA mensageiro nas junções de éxons e íntrons nucleares.",
            "Catalisar a ligação fosfodiéster entre ribotrímeros na fase de elongação.",
            "Remover radicais metil de bases oxidadas no citoplasma celular.",
            "Transportar os ribossomos ativos do citosol para as cristas mitocondriais."
        ],
        "res": "As aminoacil-RNAt sintetases realizam o acoplamento do aminoácido correto ao RNAt correspondente, constituindo o verdadeiro evento de decifração molecular do código."
    },
    {
        "enunciado": "Durante a fase de elongação da tradução, a formação da ligação peptídica entre o aminoácido do sítio A e a cadeia do sítio P é catalisada por:",
        "correta": "Uma atividade de ribozima do RNA ribossômico (peptidil-transferase) presente na subunidade maior.",
        "distratores": [
            "Uma proteína fosfatase mitocondrial presente na subunidade menor.",
            "A DNA polimerase I associada ao complexo do poro nuclear.",
            "A transcriptase reversa citoplasmática dependente de magnésio.",
            "A RNA helicase acoplada à extremidade da cauda poli-A."
        ],
        "res": "A peptidil-transferase não é uma enzima puramente proteica, mas sim uma ribozima (o próprio RNAr 28S em eucariontes ou 23S em bactérias) da subunidade maior."
    },
    {
        "enunciado": "O antibiótico estreptomicina liga-se à subunidade menor do ribossomo bacteriano e induz erros na leitura dos códons do RNAm. Como consequência direta:",
        "correta": "Ocorre a incorporação incorreta de aminoácidos, produzindo proteínas não funcionais ou tóxicas para a bactéria.",
        "distratores": [
            "A síntese de peptídeos em células humanas é bloqueada da mesma forma no núcleo.",
            "Ocorre a conversão imediata de todo o genoma da bactéria em fitas de RNA.",
            "A duplicação semiconservativa dos plasmídeos bacterianos é hiperestimulada.",
            "Ocorre a expulsão espontânea da parede celular de peptidoglicano."
        ],
        "res": "Ao alterar a conformação do sítio de decodificação da subunidade 30S bacteriana, a estreptomicina causa desemparelhamento códon-anticódon e síntese de proteínas defeituosas."
    },
    {
        "enunciado": "A ubiquitinação de proteínas em células eucarióticas representa um mecanismo crucial de regulação pós-traducional que tem como destino:",
        "correta": "O direcionamento da proteína marcada para degradação controlada no proteassomo 26S.",
        "distratores": [
            "A secreção imediata da proteína para a matriz extracelular via vesículas.",
            "O transporte da proteína madura para o interior do nucléolo celular.",
            "A conversão da proteína em ribonucleotídeos para a transcrição gênica.",
            "A proteção permanente da cadeia polipeptídica contra ataques enzimáticos."
        ],
        "res": "A ligação covalente de cadeias de ubiquitina atua como etiqueta molecular que direciona proteínas desdobradas ou regulatórias para proteólise no complexo do proteassomo."
    },
    {
        "enunciado": "O que diferencia funcionalmente os elementos regulatórios do DNA do tipo enhancer (potencializador) em relação aos promotores proximais?",
        "correta": "Enhancers podem atuar a milhares de pares de bases de distância do gene, em orientação direta ou invertida, por meio de dobramento da cromatina.",
        "distratores": [
            "Enhancers só atuam se estiverem exatamente adjacentes ao primeiro nucleotídeo do íntron 1.",
            "Enhancers ligam-se a ribossomos para regular o término da tradução no citoplasma.",
            "Enhancers são compostos unicamente por sequências de RNA transportador funcional.",
            "Enhancers inibem universalmente a transcrição de todos os genes contíguos."
        ],
        "res": "Os enhancers são sequências regulatórias distais que interagem com o promotor através de fatores ativadores e do complexo Mediador, auxiliados pelo encurvamento do DNA."
    },
    {
        "enunciado": "A atividade de revisão (proofreading) desempenhada pela DNA polimerase durante a duplicação do genoma é baseada em sua capacidade de:",
        "correta": "Exonuclease no sentido 3' para 5', que remove nucleotídeos incorretamente incorporados na terminação da fita.",
        "distratores": [
            "Endonuclease no sentido 5' para 3', que cliva ambos os telômeros celulares.",
            "Helicase reversa, que reconstrói pontes de hidrogênio antes da mitose.",
            "Girase dependente de cálcio, que desfaz superenrolamentos nos centrômeros.",
            "Transcriptase reversa, que converte erros pontuais em pares estáveis de uracila."
        ],
        "res": "Quando um nucleotídeo incorreto é emparelhado, a DNA polimerase retrocede com sua atividade exonucleásica 3'->5', remove a base errada e retoma a síntese 5'->3'."
    },
    {
        "enunciado": "Uma mutação pontual no sítio de reconhecimento do promotor de um gene eucariótico que impeça a ligação da proteína TBP (TATA-binding protein) causará:",
        "correta": "A falha na montagem do complexo basal de transcrição e a consequente ausência de síntese do RNA mensageiro.",
        "distratores": [
            "A tradução direta do gene sem necessidade de formação de transcrito primário.",
            "A duplicação descontrolada do segmento de DNA durante a citocinese.",
            "A proliferação acelerada de ribossomos no retículo endoplasmático liso.",
            "O splicing anormal com retenção obrigatória de todos os éxons vizinhos."
        ],
        "res": "Sem a ligação de TBP à TATA box, o complexo de pré-iniciação não se ancora no promotor e a RNA polimerase II não inicia a transcrição, silenciando o gene."
    },
    {
        "enunciado": "Por que o splicing alternativo do gene da tropomiosina em mamíferos produz proteínas com funções e tamanhos diferentes em músculos esqueléticos e no cérebro?",
        "correta": "Porque fatores de regulação celular específicos em cada tecido selecionam combinações distintas de éxons no pré-RNAm.",
        "distratores": [
            "Porque os neurônios cerebrais utilizam o uracila como desoxirribonucleotídeo no DNA genômico.",
            "Porque o tecido muscular sofre deleções irreversíveis de sequências codificantes do DNA.",
            "Porque o cérebro não utiliza ribossomos para a tradução de moléculas de tropomiosina.",
            "Porque os músculos realizam tradução na direção 3' para 5' da molécula mensageira."
        ],
        "res": "A maquinaria celular de cada tecido possui proteínas reguladoras de splicing (ativadores e silenciadores de splicing) que definem quais éxons serão incluídos no produto maduro."
    },
    {
        "enunciado": "A hipótese do oscilamento (wobble hypothesis) formulada por Francis Crick explica por que:",
        "correta": "O emparelhamento flexível na terceira base do códon permite que um mesmo RNAt reconheça mais de um códon sinônimo.",
        "distratores": [
            "A dupla-hélice de DNA oscila entre dextrógira e levógira a cada ciclo respiratório.",
            "A RNA polimerase alterna a velocidade de transcrição entre éxons e íntrons.",
            "Os ribossomos giram em torno do próprio eixo para translocar a cadeia polipeptídica.",
            "As histonas se soltam ciclicamente da cromatina durante os períodos noturnos."
        ],
        "res": "O pareamento de bases na 3ª posição do códon (extremidade 5' do anticódon) tolera emparelhamentos não canônicos, reduzindo o número de tipos de RNAt necessários na célula."
    },
    {
        "enunciado": "Um determinado peptídeo é composto por 50 aminoácidos. Desconsiderando a metionina inicial e o códon de terminação, o RNAm maduro codificante continha no mínimo:",
        "correta": "153 nucleotídeos (51 códons incluindo o stop códon multiplicados por 3 bases).",
        "distratores": [
            "50 nucleotídeos (um para cada aminoácido presente no peptídeo).",
            "100 nucleotídeos (dois para cada resíduo de aminoácido sintetizado).",
            "300 nucleotídeos (seis bases nitrogenadas por ligação peptídica formada).",
            "53 nucleotídeos (adicionando três bases para cada uma das pontas)."
        ],
        "res": "50 códons para os aminoácidos + 1 códon de parada (stop) = 51 códons. Como cada códon possui 3 nucleotídeos: 51 x 3 = 153 nucleotídeos."
    },
    {
        "enunciado": "A fosforilação de fatores de iniciação da tradução, como o eIF2, em resposta a situações de estresse celular (choque térmico ou infecção viral), acarreta:",
        "correta": "A inibição global da síntese protéica geral para poupar energia celular e combater o estresse.",
        "distratores": [
            "A replicação acelerada dos cromossomos celulares para recompor estoques de ATP.",
            "A síntese compulsiva de proteínas estruturais do citoesqueleto celular.",
            "O desligamento permanente das mitocôndrias e migração celular para tecidos vizinhos.",
            "A transformação espontânea de células somáticas em gametas meióticos."
        ],
        "res": "A fosforilação de eIF2 bloqueia a troca de GDP por GTP, impedindo a formação do complexo ternário de iniciação da tradução e diminuindo a tradução global."
    },
    {
        "enunciado": "O modelo de repressão do óperon do triptofano (trp) em bactérias é classificado como repressível porque:",
        "correta": "A presença abundante de triptofano ativa a proteína repressora, que se liga ao operador e interrompe a transcrição dos genes estruturais.",
        "distratores": [
            "O triptofano degrada fisicamente o DNA do promotor da bactéria hospedeira.",
            "A ausência de triptofano liga o repressor ao operador de forma irreversível.",
            "A bactéria consome o triptofano para produzir glicose por gliconeogênese.",
            "O óperon trp só é ativado quando o óperon de lactose sofre mutação deletéria."
        ],
        "res": "Ao contrário do óperon de lactose (induzível), o óperon trp é reprimível: o produto da via (triptofano) atua como correpressor, ligando-se ao aporepressor para bloquear a transcrição."
    },
    {
        "enunciado": "Qual dos seguintes eventos epigenéticos é considerado um exemplo clássico de herança mitótica estável que não altera a sequência de nucleotídeos?",
        "correta": "A inativação do cromossomo X em fêmeas de mamíferos formando o corpúsculo de Barr.",
        "distratores": [
            "A perda irreversível de genes teloméricos por clivagem de restrição.",
            "A translocação recíproca entre cromossomos não homólogos durante a interfase.",
            "A deleção de nucleotídeos provocada pela exposição prolongada a raios UV.",
            "A fusão meiótica de cromossomos homólogos em indivíduos com poliploidia."
        ],
        "res": "A lyonização (inativação do X) é mediada pelo transcrito não codificante Xist e por alterações epigenéticas (metilação de DNA e desacetilação de histonas), mantidas por mitoses."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — 3 passos cognitivos / Scaffolding
    # =========================================================================
    {
        "enunciado": "Pesquisadores investigam uma linhagem de células na qual uma mutação inativa a porção proteica com atividade de primase da DNA polimerase alfa. Ao analisar a síntese de DNA nessa linhagem, qual será o efeito observado na forquilha de replicação?",
        "correta": "Haverá bloqueio completo tanto da síntese da fita contínua quanto da fita retardada, pois nenhuma fita consegue ser iniciada sem o primer de RNA.",
        "distratores": [
            "A fita contínua será sintetizada normalmente, mas os fragmentos de Okazaki não serão formados na fita retardada.",
            "Apenas a união dos fragmentos pela DNA ligase será afetada, acumulando primers de RNA intactos no genoma.",
            "A replicação ocorrerá com erros frequentes, pois a primase atua exclusivamente na atividade de revisão proofreading.",
            "A taxa de replicação aumentará consideravelmente, pois a DNA polimerase utilizará desoxirribonucleotídeos livres como iniciadores."
        ],
        "res": "- **Etapa 1:** Compreender que as DNA polimerases são dependentes de um primer pré-existente (com 3'-OH livre) para iniciar a polimerização, não podendo começar fitas de novo.\n- **Etapa 2:** Concluir que a ausência de atividade de primase impede o fornecimento de primers na origem de replicação (fita líder) e no início de cada fragmento de Okazaki (fita retardada), inviabilizando totalmente a duplicação de ambas as fitas."
    },
    {
        "enunciado": "Uma molécula de RNA mensageiro transcrita primariamente contém 3 éxons (E1, E2, E3) e 2 íntrons (I1, I2). Uma mutação no sítio aceptor de splicing de I1 provoca o salto do éxon 2 (exon skipping). Qual será a composição e a consequência no RNAm maduro?",
        "correta": "O RNAm maduro apresentará a fusão direta de E1 com E3, gerando uma proteína mais curta com deleção interna de aminoácidos ou alteração do quadro de leitura.",
        "distratores": [
            "O RNAm maduro reterá o íntron I1 completo unido a E2 e E3, sem qualquer impacto na cadeia polipeptídica traduzida.",
            "O spliceossomo deixará de reconhecer todo o transcrito primário, exportando os dois íntrons intactos para o citosol.",
            "Ocorrerá a transcrição de uma molécula complementar de DNA retrotranscrita diretamente no citoplasma.",
            "O RNAm maduro conterá apenas o éxon E2 isolado, duplicando as sequências de nucleotídeos dos telômeros celulares."
        ],
        "res": "- **Etapa 1:** Analisar o processamento pós-transcricional: quando um sítio de splicing funcional é destruído, a maquinaria do spliceossomo salta para o próximo sítio aceptor viável, eliminando o éxon intermediário (E2) junto com os íntrons adjacentes.\n- **Etapa 2:** Deduzir que a exclusão de E2 resulta em um RNAm maduro contendo apenas E1 unido a E3, o que gera uma cadeia polipeptídica truncada ou com quadro de leitura alterado."
    },
    {
        "enunciado": "Considere um gene eucariótico cuja fita molde de DNA apresenta a trinca 3'-ACC-5' correspondente a um determinado aminoácido. Uma mutação por transição substitui a primeira base dessa trinca por Timina (3'-TCC-5'). Sabendo que o códon de parada clássico é UGA, qual é a consequência transcricional e traducional?",
        "correta": "A fita de RNAm mudará o códon de 5'-UGG-3' (triptofano) para 5'-AGG-3' (arginina), caracterizando uma mutação de sentido trocado (missense).",
        "distratores": [
            "A fita de RNAm apresentará um códon de parada precoce 5'-UGA-3', interrompendo prematuramente a tradução da proteína.",
            "A transcrição será imediatamente bloqueada pela RNA polimerase II por incapacidade de ler a base timina na fita molde.",
            "O ribossomo sofrerá deslocamento de fase de leitura (frameshift), alterando todos os aminoácidos subsequentes da proteína.",
            "A tradução ocorrerá sem modificação proteica, pois o códon 5'-AGG-3' codifica o mesmo aminoácido triptofano."
        ],
        "res": "- **Etapa 1:** Identificar o produto original e o mutado no RNAm: 3'-ACC-5' na fita molde produz 5'-UGG-3' (que codifica triptofano). A trinca mutada 3'-TCC-5' transcreve o códon 5'-AGG-3'.\n- **Etapa 2:** Avaliar o código genético: 5'-AGG-3' codifica arginina (não é stop códon). Trata-se de uma substituição de aminoácido viável, configurando mutação missense com manutenção da leitura dos códons seguintes."
    },
    {
        "enunciado": "Um pesquisador trata células humanas em divisão com um fármaco inibidor da histona desacetilase (HDACi). Qual é o impacto esperado na dinâmica cromatínica e no perfil de expressão gênica celular?",
        "correta": "Manutenção das histonas em estado hiperacetilado, descondensação generalizada da cromatina e ativação transcricional de genes anteriormente silenciados.",
        "distratores": [
            "Compactação excessiva das fibras de cromatina em heterocromatina densa, silenciando todos os genes nucleares.",
            "Desmetilação irreversível das bases nitrogenadas com fragmentação do DNA nuclear em microfita única.",
            "Paralisação da síntese protéica por destruição química dos fatores de liberação ribossômicos no citosol.",
            "Bloqueio da atividade de reparo do DNA por excisão de bases, acumulando dímeros de pirimidina na interfase."
        ],
        "res": "- **Etapa 1:** Compreender a função da HDAC: ela remove grupos acetil das histonas, favorecendo a compactação da cromatina (heterocromatina) e o silenciamento gênico.\n- **Etapa 2:** Concluir que a inibição da HDAC impede a remoção dos grupos acetil; as histonas permanecem acetiladas, as cargas positivas ficam neutralizadas, a cromatina se descondensa (eucromatina) e a transcrição é reativada."
    },
    {
        "enunciado": "Em um experimento de biologia molecular, um mutante de Escherichia coli apresenta uma alteração no gene lacI que impede a proteína repressora de se ligar à alolactose, mas mantém sua capacidade de ligação ao operador. Em meio com lactose e sem glicose, o que ocorrerá?",
        "correta": "O óperon de lactose permanecerá constitutivamente reprimido, sem transcrição dos genes estruturais, pois o repressor não consegue ser desativado pelo indutor.",
        "distratores": [
            "O óperon de lactose será expresso constitutivamente em níveis máximos, independentemente da concentração de açúcares no meio.",
            "A bactéria sintetizará apenas a enzima beta-galactosidase, sem expressar a lactose permease.",
            "A RNA polimerase destruirá a sequência operadora por clivagem nucleotídica para restaurar o crescimento bacteriano.",
            "Ocorre acúmulo de glicose citoplasmática decorrente da conversão espontânea de galactose em lactose livre."
        ],
        "res": "- **Etapa 1:** Avaliar o mecanismo alostérico do repressor LacI: normalmente, a ligação com a alolactose altera sua conformação, impedindo-o de se ligar ao operador e liberando a passagem da RNA polimerase.\n- **Etapa 2:** Como o repressor mutante é incapaz de ligar a alolactose (mutante super-repressor $lacI^s$), ele permanece continuamente ligado ao operador, impedindo a transcrição dos genes estruturais mesmo na presença abundante de lactose."
    },
    {
        "enunciado": "Ao analisar um paciente com xeroderma pigmentoso, observa-se extrema sensibilidade à luz solar e alto risco de câncer de pele. Esse quadro decorre de um defeito molecular na via de:",
        "correta": "Reparo por excisão de nucleotídeos (NER), incapaz de remover dímeros de timina induzidos pela radiação ultravioleta.",
        "distratores": [
            "Splicing alternativo, que impede a remoção dos íntrons do pré-RNA mensageiro da telomerase celular.",
            "Tradução mitocondrial, que paralisa a fosforilação oxidativa em células basais da epiderme.",
            "Telomerase constitutiva, que encurta prematuramente os cromossomos dos queratinócitos.",
            "Metilação de citosinas, que induz a transformação de todas as ilhas CpG em promotores ativos."
        ],
        "res": "- **Etapa 1:** Identificar o dano genético causado pela radiação ultravioleta: a formação de ligações covalentes anômalas entre timinas adjacentes (dímeros de timina), que distorcem a dupla-hélice de DNA.\n- **Etapa 2:** Relacionar a patologia à via molecular lesada: o xeroderma pigmentoso é causado por mutações em enzimas da via NER (Nucleotide Excision Repair), impedindo o corte e a substituição do segmento lesionado, levando a mutações somáticas."
    },
    {
        "enunciado": "Em uma linhagem tumoral, detectou-se superexpressão de uma proteína reguladora que hiperfosforila o fator basal eIF4E (proteína de ligação ao cap 5' do RNAm). Qual o impacto esperado no controle pós-transcricional e traducional dessas células?",
        "correta": "Aumento significativo na taxa de recrutamento de ribossomos para os RNAs mensageiros, acelerando a tradução de oncoproteínas e favorecendo a proliferação.",
        "distratores": [
            "Bloqueio da saída do pré-RNA mensageiro do núcleo, acumulando transcritos não processados no carioplasma.",
            "Inibição da replicação do DNA por bloqueio alostérico das enzimas helicase e topoisomerase nuclear.",
            "Desacetilação generalizada das histonas, provocando a inativação global dos promotores de divisão celular.",
            "Degradação acelerada dos RNAs transportadores por ação de ribozimas líticas da membrana plasmática."
        ],
        "res": "- **Etapa 1:** Reconhecer o papel de eIF4E: liga-se ao cap 5' do RNAm e forma o complexo de iniciação da tradução, atuando como fator limitante para a montagem dos ribossomos.\n- **Etapa 2:** A ativação/hiperfosforilação de eIF4E estimula fortemente a atração do complexo ribossômico 43S, aumentando a síntese de proteínas envolvidas na divisão celular (como ciclinas e fatores de crescimento), promovendo a oncogênese."
    },
    {
        "enunciado": "Considere que uma sequência de DNA codificante sofre uma inserção de dois nucleotídeos no meio do segundo éxon. Qual é a consequência direta dessa alteração para a cadeia polipeptídica traduzida?",
        "correta": "Mudança completa no quadro de leitura (frameshift) a partir do ponto de inserção, gerando uma sequência totalmente diferente de aminoácidos e término prematuro.",
        "distratores": [
            "Adição de exatamente dois novos aminoácidos na cadeia proteica, mantendo intactos todos os demais aminoácidos seguintes.",
            "Substituição de um único aminoácido polar por outro apolar, sem alterar o comprimento total da proteína sintetizada.",
            "Bloqueio da transcrição da fita molde de DNA pela RNA polimerase II imediatamente após a inserção das bases.",
            "Degradação do promotor do gene por mecanismos epigenéticos mediados por microRNAs de interferência citoplasmática."
        ],
        "res": "- **Etapa 1:** Lembrar que o código genético é lido em trincas consecutivas sem pontuação. A inserção ou deleção de um número de nucleotídeos que não seja múltiplo de 3 altera a pauta de leitura ribossômica (frameshift).\n- **Etapa 2:** Concluir que a adição de 2 bases desalinha todas as trincas subsequentes, levando à incorporação de aminoácidos aberrantes e ao aparecimento estatisticamente provável de um stop códon prematuro."
    },
    {
        "enunciado": "Um biólogo molecular sintetizou artificialmente um RNA mensageiro policistrônico contendo três genes bacterianos distintos (A, B e C), cada um com seu próprio sítio de início ribossômico. Ao introduzir esse RNAm em células eucarióticas, qual será o resultado observado?",
        "correta": "Apenas o primeiro gene (A) será traduzido com eficiência, pois os ribossomos eucarióticos iniciam pelo cap 5' e realizam varredura monoscistrônica.",
        "distratores": [
            "Os três genes serão traduzidos simultaneamente com a mesma taxa que em bactérias, gerando as três proteínas ativas.",
            "Nenhum gene será expresso, pois eucariontes utilizam desoxirribonucleotídeos para iniciar a leitura de códons.",
            "Apenas o gene C (mais próximo da cauda 3') será traduzido devido à atração exercida pelas caudas de poli-A.",
            "O RNAm será imediatamente integrado ao genoma nuclear por ação de transposases de fita dupla eucarióticas."
        ],
        "res": "- **Etapa 1:** Comparar o mecanismo de iniciação da tradução entre procariontes e eucariontes: bactérias traduzem RNAm policistrônicos porque seus ribossomos reconhecem sinais de iniciação internos antes de cada gene.\n- **Etapa 2:** Eucariontes reconhecem o 5'-cap com o complexo eIF4F e varrem a fita até o primeiro códon AUG (mecanismo monoscistrônico), dissociando-se no primeiro stop códon; logo, apenas o gene distal à ponta 5' (Gene A) é eficientemente traduzido."
    },
    {
        "enunciado": "Deseja-se silenciar especificamente a expressão do gene de uma proteína viral em células hospedeiras sem introduzir mutações no genoma celular. Qual ferramenta molecular baseada na regulação endógena é a mais apropriada para atingir esse objetivo?",
        "correta": "Introdução de pequenos RNAs de fita dupla (siRNAs) desenhados para guiar o complexo RISC até o RNAm viral complementar para sua clivagem seletiva.",
        "distratores": [
            "Aplicação de DNA polimerase bacteriana para sintetizar cópias mutadas do DNA cromossômico do hospedeiro.",
            "Uso de inibidores da topoisomerase para causar quebras irreversíveis de fita dupla no DNA nuclear da célula.",
            "Tratamento com agentes desacetilantes de histonas para forçar a hiperativação da transcrição do RNA mensageiro viral.",
            "Adição de nucleotídeos de uracila na extremidade telomérica dos cromossomos para impedir a meiose hospedeira."
        ],
        "res": "- **Etapa 1:** Identificar a necessidade: destruição ou inibição seletiva do RNA mensageiro maduro sem alterar a sequência de DNA cromossômico (bloqueio pós-transcricional).\n- **Etapa 2:** Escolher a ferramenta adequada: o RNA de interferência exógeno (via siRNAs) monta-se ao complexo RISC, reconhece com alta especificidade de bases o RNAm viral alvo e catalisa sua clivagem nucleolítica precisa."
    },
    {
        "enunciado": "Em um estudo sobre o controle epigenético da transcrição, verificou-se que a região promotora do gene supressor de tumor RB1 apresenta alta taxa de metilação de citosinas em biópsias de retinoblastoma. Qual mecanismo causal explica a progressão neoplásica nesse tecido?",
        "correta": "O silenciamento epigenético de RB1 impede a transcrição da proteína de parada do ciclo celular, desregulando o ponto de checagem G1/S e induzindo proliferação.",
        "distratores": [
            "A hipermetilação recruta a enzima telomerase para duplicar os telômeros do gene RB1 em todas as fases da mitose.",
            "A metilação transforma a proteína RB1 em uma enzima ativadora de receptores tirosina-quinase de membrana.",
            "Ocorre a destruição imediata de todos os ribossomos citoplasmáticos por ausência do capuz de 7-metilguanosina.",
            "A proliferação decorre da fusão celular forçada induzida por ribonucleotídeos metilados na fita retardada."
        ],
        "res": "- **Etapa 1:** Compreender o efeito da hipermetilação de promotores: atrai proteínas que se ligam a metil-citosinas (MeCP2) e histona desacetilases, gerando heterocromatina e reprimindo a transcrição do gene supressor de tumor.\n- **Etapa 2:** Conectar à função da proteína RB1: pRb hipofosforilada bloqueia a progressão de G1 para S ao reter o fator E2F. Sem expressão de pRb, as células ultrapassam livremente o ponto de checagem, proliferando descontroladamente."
    },
    {
        "enunciado": "A puromicina é um antibiótico cuja estrutura molecular assemelha-se fortemente à extremidade de um RNAt ligado à tirosina (aminoacil-RNAt). Quando a puromicina penetra no sítio A do ribossomo durante a tradução, o efeito provocado é:",
        "correta": "Incorporação à cadeia polipeptídica em crescimento seguida pela liberação precoce do peptídeo incompleto, interrompendo a síntese protéica.",
        "distratores": [
            "Formação de um primer de DNA que retrotranscreve a proteína em fita simples de RNA mensageiro maduro.",
            "Aceleração da velocidade de tradução por bloqueio definitivo do sítio de saída (sítio E) do ribossomo.",
            "Remoção dos éxons restantes da cadeia polipeptídica por clivagem de ligações dissulfeto intracelulares.",
            "Conversão do códon de início AUG em stop códon UAA na fita de RNA mensageiro em leitura."
        ],
        "res": "- **Etapa 1:** Avaliar a semelhança estrutural da puromicina: ela entra no sítio A e a peptidil-transferase catalisa a formação da ligação peptídica entre a cadeia nascente e a molécula de puromicina.\n- **Etapa 2:** Como a puromicina carece do restante da estrutura do RNAt, ela não se sustenta no ribossomo, provocando a dissociação imediata do complexo e o término prematuro da cadeia polipeptídica (peptidil-puromicina)."
    },
    {
        "enunciado": "Durante a replicação em eucariontes, a remoção dos primers de RNA da fita retardada envolve a ação concertada da DNA polimerase delta (ao deslocar o primer formando uma aba) e da endonuclease flap 1 (FEN1). Se FEN1 for inativada em uma célula, o que ocorrerá?",
        "correta": "Permanência de fragmentos de RNA não removidos na fita retardada e incapacidade da DNA ligase de selar as descontinuidades da dupla-hélice.",
        "distratores": [
            "Abertura prematura da forquilha com destruição imediata de todas as pontes de hidrogênio dos telômeros.",
            "Síntese ilimitada de fragmentos de Okazaki que se transformam em cromossomos supranumerários circulares.",
            "Bloqueio da atividade de transcrição da RNA polimerase I nos nucléolos de todas as células somáticas.",
            "Degradação espontânea dos desoxirribonucleotídeos livres presentes no citoplasma celular."
        ],
        "res": "- **Etapa 1:** Compreender o papel de FEN1: cliva a aba (flap) de fita simples contendo o primer de RNA gerada pelo avanço da DNA polimerase delta na fita descontínua.\n- **Etapa 2:** Sem a clivagem do flap por FEN1, a remoção do primer de RNA falha; sobram falhas na cadeia e a DNA ligase não consegue formar as ligações fosfodiéster, acumulando quebras de fita simples e instabilidade genômica."
    },
    {
        "enunciado": "Um gene contém 5 éxons. Através de splicing alternativo, o pré-RNAm pode produzir uma isoforma contendo os éxons 1-2-3-5 e outra contendo os éxons 1-3-4-5. Uma análise de Western blot revela que a primeira isoforma tem afinidade por DNA e a segunda não. Isso se explica porque:",
        "correta": "O éxon 2 codifica o domínio específico de interação com ácidos nucleicos, o qual foi excluído da segunda isoforma protéica.",
        "distratores": [
            "A segunda isoforma foi traduzida na mitocôndria, onde proteínas perdem a capacidade de reconhecer nucleotídeos.",
            "A primeira isoforma sofreu metilação do DNA em suas lisinas durante a etapa de transcrição nuclear.",
            "O éxon 4 destruiu todas as pontes de hidrogênio da molécula de DNA alvo por clivagem de restrição.",
            "A segunda isoforma foi convertida em RNA transportador maduro por ação de aminoacil-RNAt sintetases."
        ],
        "res": "- **Etapa 1:** Compreender que éxons frequentemente codificam domínios proteicos discretos com funções biológicas definidas (como domínios de ligação ao DNA, catalíticos ou de ancoragem em membrana).\n- **Etapa 2:** Deduzir que, se a inclusão do éxon 2 confere a capacidade de se ligar ao DNA e sua exclusão (na isoforma 1-3-4-5) elimina essa função, o éxon 2 é o responsável direto por codificar esse domínio funcional."
    },
    {
        "enunciado": "Considere o Dogma Central da Biologia Molecular clássico formulado por Crick (DNA -> RNA -> Proteína). Qual descoberta histórica expandiu formalmente esse dogma ao demonstrar que a informação genética pode fluir do RNA para o DNA?",
        "correta": "A identificação da enzima transcriptase reversa em retrovírus por Howard Temin e David Baltimore.",
        "distratores": [
            "A descrição da estrutura da dupla-hélice do DNA por Watson e Crick em 1953.",
            "A comprovação do modelo de replicação semiconservativa por Meselson e Stahl.",
            "O isolamento da enzima DNA polimerase III em bactérias por Arthur Kornberg.",
            "A elucidação da cristalografia de raios X do ribossomo por Ada Yonath."
        ],
        "res": "- **Etapa 1:** Relembrar a formulação inicial de Crick: o fluxo sequencial de transferência de informação genética unidirecional DNA -> RNA -> Proteína.\n- **Etapa 2:** Reconhecer a exceção molecular documentada: os retrovírus (como o HIV e retrovírus oncogênicos) possuem a enzima transcriptase reversa (DNA polimerase dependente de RNA), que sintetiza DNA a partir de um molde de RNA, formalizando o fluxo RNA -> DNA."
    },
    {
        "enunciado": "A ativação de fatores de transcrição induzíveis por hormônios esteróides (como o receptor de estrógeno) envolve a translocação do complexo receptor-ligante para o núcleo. No interior do núcleo, esse complexo atua:",
        "correta": "Ligando-se a sequências específicas de DNA chamadas elementos de resposta hormonal (HREs) nos promotores ou enhancers de genes-alvo.",
        "distratores": [
            "Degradando diretamente os ribossomos citoplasmáticos para diminuir o consumo de aminoácidos celulares.",
            "Sintetizando novos cromossomos circulares na matriz nuclear para acelerar o processo de tradução.",
            "Inibindo a DNA helicase para estabilizar a dupla-hélice durante os períodos de divisão meiótica.",
            "Cortando os íntrons do DNA genômico antes que a enzima RNA polimerase inicie a transcrição."
        ],
        "res": "- **Etapa 1:** Descrever o mecanismo de ação dos receptores nucleares: hormônios lipossolúveis atravessam a membrana, ligam-se ao receptor citoplasmático/nuclear e induzem dimerização e dissociação de chaperonas.\n- **Etapa 2:** O dímero ativado migra para o núcleo, liga-se a sítios HRE no DNA genômico e recruta coativadores com atividade de histona acetiltransferase, modulando a transcrição de genes específicos."
    },
    {
        "enunciado": "Em um ensaio in vitro de tradução, adiciona-se um polirribonucleotídeo sintético composto exclusivamente por repetições do dinucleotídeo UG (5'-UGUGUGUGUG...-3'). Quais aminoácidos serão incorporados na cadeia polipeptídica sintetizada?",
        "correta": "Dois aminoácidos alternados (cisteína e valina), correspondentes aos códons de leitura 5'-UGU-3' e 5'-GUG-3'.",
        "distratores": [
            "Apenas o aminoácido metionina, pois toda síntese celular depende exclusivamente do códon AUG.",
            "Três aminoácidos repetidos em blocos de quatro resíduos de fenilalanina contínuos.",
            "Nenhum aminoácido será incorporado, pois o códon UGU atua universalmente como stop códon.",
            "Apenas uma cadeia homopolimérica de lisina decorrente do pareamento antiparalelo de bases."
        ],
        "res": "- **Etapa 1:** Analisar a pauta de leitura da fita sintética 5'-UGUGUGUGUG...-3' em trincas consecutivas: códon 1 = UGU, códon 2 = GUG, códon 3 = UGU, códon 4 = GUG...\n- **Etapa 2:** Consultar o código genético: a trinca UGU codifica cisteína e a trinca GUG codifica valina. A leitura contínua sem interrupções resulta em um polipeptídeo composto pela alternância estrita de cisteína e valina ao longo de toda a cadeia."
    },
    {
        "enunciado": "A metilação de resíduos de histonas pode ter efeitos antagônicos sobre a expressão gênica dependendo do aminoácido específico modificado. A trimetilação da lisina 4 da histona H3 (H3K4me3) e da lisina 9 da histona H3 (H3K9me3) estão associadas, respectivamente, a:",
        "correta": "Ativação transcricional ativa em promotores e silenciamento transcricional por formação de heterocromatina.",
        "distratores": [
            "Inativação do spliceossomo no citoplasma e clivagem irreversível de éxons do pré-RNA mensageiro.",
            "Bloqueio da replicação meiótica e destruição dos telômeros pela atividade de exonucleases.",
            "Hiperpolarização da membrana celular e secreção acelerada de proteínas lisossômicas intactas.",
            "Silenciamento universal de todos os genes celulares e degradação física dos cromossomos."
        ],
        "res": "- **Etapa 1:** Entender o código de histonas: modificações covalentes atuam como sinais reconhecidos por complexos proteicos específicos (efetores de cromatina).\n- **Etapa 2:** Conhecer as principais marcas: H3K4me3 localiza-se nos promotores transcricionalmente ativos, facilitando o recrutamento de TFIID; já H3K9me3 recruta a proteína HP1, induzindo a compactação da cromatina em heterocromatina facultativa ou constitutiva."
    },
    {
        "enunciado": "O vírus da imunodeficiência humana (HIV) utiliza a transcriptase reversa para copiar seu genoma de RNA de fita simples em DNA de fita dupla. Uma característica marcante dessa enzima que contribui decisivamente para a evasão imunológica e a resistência a antirretrovirais é:",
        "correta": "A ausência de atividade de revisão proofreading 3' para 5', gerando uma taxa extremamente elevada de mutações a cada ciclo de replicação.",
        "distratores": [
            "A capacidade de sintetizar telômeros artificiais que conferem imortalidade celular aos linfócitos T infectados.",
            "O corte direto de proteínas histonas do hospedeiro por ação de peptidil-transferases citoplasmáticas.",
            "A incorporação preferencial de uracila na fita de DNA proviral para evitar a ligação de anticorpos neutralizantes.",
            "A inibição permanente do complexo de poro nuclear impedindo a exportação de qualquer RNA celular."
        ],
        "res": "- **Etapa 1:** Analisar o funcionamento da transcriptase reversa viral: é uma DNA polimerase dirigida por RNA e DNA que carece do domínio catalítico exonucleásico 3'->5' (revisão de leitura).\n- **Etapa 2:** Concluir que a fidelidade de cópia é muito baixa, introduzindo cerca de 1 mutação a cada $10^4$ nucleotídeos polimerizados, o que cria enorme diversidade de quasispécies virais resistentes a fármacos e ao sistema imune."
    },
    {
        "enunciado": "Durante a replicação do cromossomo bacteriano circular, duas forquilhas de replicação bidirecionais partem de uma única origem (oriC) e se encontram na região terminal (ter). Ao final da duplicação, os dois anéis de DNA encontram-se entrelaçados como elos de uma corrente (catenanos). A enzima que resolve esse entrelaçamento permitindo a segregação é:",
        "correta": "A topoisomerase IV, que realiza uma quebra transitória de fita dupla em um anel, passa o outro anel pela abertura e o religa.",
        "distratores": [
            "A DNA helicase, que corta as pontes de hidrogênio dos promotores de RNA ribossômico.",
            "A DNA ligase, que remove as bases nitrogenadas dos fragmentos de Okazaki residuais.",
            "A primase celular, que adiciona iniciadores de RNA nas duas extremidades dos telômeros bacterianos.",
            "A RNA polimerase dependente de RNA, que transforma um dos catenanos em plasmídeo linear."
        ],
        "res": "- **Etapa 1:** Reconhecer o problema topológico final da replicação bacteriana circular: a conclusão da síntese gera moléculas de DNA filhas fisicamente encadeadas (catenanos).\n- **Etapa 2:** Identificar a enzima responsável pela decatenação: a topoisomerase IV (uma topoisomerase do tipo II) cliva ambas as fitas de uma molécula, transporta a outra dupla-hélice intacta através da quebra e religa a fita clivada, permitindo a separação limpa dos cromossomos para as células-filhas."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Biologia Molecular: Dogma Central da Biologia Molecular (Replicação, Transcrição, Tradução) e Regulação da Expressão Gênica em Procariontes e Eucariontes"')
    linhas.append('ebook_fonte: "em-bio-c48-obj1-biologia-molecular-dogma-central-regulacao.md"')
    linhas.append('habilidades: "EM13CNT202, EM13CNT301"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: Biologia Molecular - Dogma Central e Regulação da Expressão Gênica")
    linhas.append("")

    for idx, q in enumerate(raw_questoes, 1):
        if idx == 1:
            linhas.append("## Nível Básico (Questões 1-20)")
            linhas.append("")
        elif idx == 21:
            linhas.append("## Nível Intermediário (Questões 21-40)")
            linhas.append("")
        elif idx == 41:
            linhas.append("## Nível Difícil (Questões 41-60)")
            linhas.append("")

        if idx <= 20:
            dif = "basico"
        elif idx <= 40:
            dif = "intermediario"
        else:
            dif = "dificil"

        objeto = "Biologia Molecular: Dogma Central da Biologia Molecular e Regulação da Expressão Gênica"
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT202 | dificuldade: {dif} | objeto: {objeto} -->"
        linhas.append(tag)
        linhas.append(f"### Questão {idx:02d}")
        linhas.append("")
        linhas.append(q["enunciado"])
        linhas.append("")

        target_letra = letras[(idx - 1) % 5]
        target_idx = letras.index(target_letra)

        opts = [None] * 5
        opts[target_idx] = q["correta"]

        d_idx = 0
        for i in range(5):
            if i != target_idx:
                opts[i] = q["distratores"][d_idx]
                d_idx += 1

        for i, opt in enumerate(opts):
            l = letras[i].lower()
            linhas.append(f"{l}) {opt}")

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
    linhas.append("1. ALBERTS, Bruce et al. *Biologia Molecular da Célula*. 6. ed. Porto Alegre: Artmed, 2017.")
    linhas.append("2. AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. *Biologia Moderna*. 1. ed. São Paulo: Moderna, 2016.")
    linhas.append("3. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("4. LODISH, Harvey et al. *Biologia Celular e Molecular*. 7. ed. Porto Alegre: Artmed, 2014.")
    linhas.append("5. LOPES, Sônia; ROSSO, Sergio. *Bio: Volume Único*. 3. ed. São Paulo: Saraiva, 2016.")
    linhas.append("6. NELSON, David L.; COX, Michael M. *Princípios de Bioquímica de Lehninger*. 7. ed. Porto Alegre: Artmed, 2019.")

    return "\n".join(linhas)

if __name__ == "__main__":
    caminho_base = os.path.dirname(os.path.abspath(__file__))
    draft_path = os.path.join(caminho_base, "temp_draft_bio_em_c48.md")
    dest_path = os.path.join(
        caminho_base,
        "content", "medio", "volume-unico", "biologia",
        "cap-48-biologia-molecular-dogma-central-regulacao", "ebooks",
        "em-bio-c48-obj1-biologia-molecular-dogma-central-regulacao-exercicios.md"
    )

    # Verificações prévias rigorosas
    print("[INFO] Executando auditoria prévia de qualidade...")
    assert len(raw_questoes) == 60, f"Total de questões deve ser 60, obtido {len(raw_questoes)}"
    
    # 1. Checagem de tamanho de enunciados e alternativas
    for i, q in enumerate(raw_questoes, 1):
        if len(q["enunciado"]) > 500:
            print(f"[ALERTA] Enunciado Q{i} tem {len(q['enunciado'])} caracteres (> 500)!")
        if len(q["correta"]) > 250:
            print(f"[ALERTA] Correta Q{i} tem {len(q['correta'])} caracteres (> 250)!")
        for d_i, d in enumerate(q["distratores"]):
            if len(d) > 250:
                print(f"[ALERTA] Distrator {d_i+1} Q{i} tem {len(d)} caracteres (> 250)!")
        if i > 40:
            assert "- **Etapa 1:**" in q["res"] and "- **Etapa 2:**" in q["res"], f"Q{i} sem scaffolding!"

    # 2. Checagem de similaridade pairwise entre enunciados
    enunciados = [(i+1, q["enunciado"]) for i, q in enumerate(raw_questoes)]
    max_r = 0.0
    pior_par = None
    for i in range(len(enunciados)):
        for j in range(i+1, len(enunciados)):
            r = difflib.SequenceMatcher(None, enunciados[i][1], enunciados[j][1]).ratio()
            if r > max_r:
                max_r = r
                pior_par = (enunciados[i][0], enunciados[j][0], enunciados[i][1][:50], enunciados[j][1][:50])
                
    print(f"[INFO] Maior similaridade entre enunciados: {max_r:.1%} (Par Q{pior_par[0]} vs Q{pior_par[1]})")
    if max_r >= 0.60:
        print(f"[ERRO CRÍTICO] Similaridade pairwise de {max_r:.1%} excede o teto de 60%!")
        sys.exit(1)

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
        print("[SUCESSO] Capítulo 48 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

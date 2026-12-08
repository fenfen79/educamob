# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 47: Mutações Gênicas e Mutações Cromossômicas (Estruturais e Numéricas)
Padrão-Ouro Educamob / ENEM e Grandes Vestibulares (15 a 17 anos).
"""

import sys
import os
import subprocess
import difflib

raw_questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20) — 1 passo cognitivo direto
    # =========================================================================
    {
        "enunciado": "Em biologia e genética celular, o termo mutação define com exatidão qualquer:",
        "correta": "Alteração hereditária ou pontual na sequência de nucleotídeos do DNA ou na estrutura/número de cromossomos.",
        "distratores": [
            "Modificação temporária na conformação do ribossomo durante a síntese de proteínas no citosol.",
            "Troca fisiológica natural de íons através da membrana plasmática durante a respiração celular.",
            "Condensação reversível da cromatina que ocorre no início de toda divisão mitótica padrão.",
            "Reparação perfeita e sem falhas de uma fita de DNA executada pela enzima polimerase."
        ],
        "res": "Mutações são modificações permanentes no material genético (DNA), podendo envolver substituições de bases pontuais ou alterações na estrutura e quantidade dos cromossomos."
    },
    {
        "enunciado": "A respeito da transmissão biológica das alterações genéticas para as gerações seguintes, as mutações somáticas caracterizam-se por:",
        "correta": "Ocorrerem em células corporais não germinativas, não sendo transmitidas hereditariamente à prole.",
        "distratores": [
            "Afetarem exclusivamente espermatozoides e óvulos, passando a 100% dos descendentes.",
            "Serem causadas unicamente por crossing-over ocorrido durante o paquíteno da meiose I.",
            "Produzirem invariavelmente duplicação completa de todos os cromossomos em zigotos.",
            "Induzirem sempre a formação de anticorpos protetores contra qualquer infecção viral."
        ],
        "res": "Mutações somáticas atingem células do corpo (não gaméticas), podendo gerar patologias ou tumores no próprio indivíduo, mas não são herdadas pelos descendentes."
    },
    {
        "enunciado": "Quando uma base nitrogenada púrica é substituída por outra base púrica (como adenina por guanina), a mutação pontual é classificada como:",
        "correta": "Transição, mantendo a mesma classe química da base nitrogenada substituída.",
        "distratores": [
            "Transversão, com alteração do anel purínico para uma estrutura pirimídica simples.",
            "Deleção cromossômica, com perda irreversível do braço centromérico.",
            "Inversão pericêntrica, abrangendo o centrômero e os dois braços nucleares.",
            "Translocação robertsoniana, fundindo dois cromossomos não homólogos."
        ],
        "res": "Na transição, uma purina é trocada por outra purina ($A \\leftrightarrow G$) ou uma pirimidina por outra pirimidina ($C \\leftrightarrow T$)."
    },
    {
        "enunciado": "Caso ocorra a troca de uma base púrica por uma base pirimídica (como timina por adenina ou citosina por guanina), a mutação é denominada:",
        "correta": "Transversão, caracterizada pela troca de categorias químicas distintas de bases.",
        "distratores": [
            "Transição simples, conservando a proporção de anéis carbônicos do nucleotídeo.",
            "Duplicação gênica, repetindo o mesmo códon no filamento de mRNA mensageiro.",
            "Aneuploidia sexual, decorrente de não disjunção de cromátides irmãs.",
            "Epistasia dominante, que anula a expressão das histonas ribossômicas."
        ],
        "res": "A transversão envolve a troca de uma purina por uma pirimidina ou vice-versa ($A/G \\leftrightarrow C/T$)."
    },
    {
        "enunciado": "Uma mutação pontual no DNA em que a alteração de um único nucleotídeo gera um códon que codifica o mesmo aminoácido original é chamada de:",
        "correta": "Mutação silenciosa (ou sinônima), não provocando nenhuma alteração na proteína final.",
        "distratores": [
            "Mutação missense, que substitui o resíduo peptídico na cadeia primária.",
            "Mutação nonsense, que introduz prematuramente um sinal de parada da tradução.",
            "Mutação frameshift, que desalinha todas as trincas de leitura posteriores.",
            "Mutação letal, que induz a lise imediata da membrana celular interfásica."
        ],
        "res": "Mutações silenciosas alteram a sequência de bases do DNA, mas preservam o aminoácido traduzido devido à redundância dos códons."
    },
    {
        "enunciado": "A ocorrência biológica de mutações silenciosas no DNA é explicada diretamente por qual propriedade do código genético?",
        "correta": "O código genético ser degenerado (ou redundante), com diferentes códons especificando o mesmo aminoácido.",
        "distratores": [
            "O código genético ser universal em todas as bactérias, fungos e animais.",
            "O código genético ser ambíguo, com um mesmo códon traduzindo múltiplos aminoácidos.",
            "A ausência de pontes de hidrogênio entre as fitas antiparalelas do DNA.",
            "O pareamento exclusivo entre bases nitrogenadas idênticas nas cromátides."
        ],
        "res": "O código genético é dito degenerado ou redundante porque 61 códons codificam apenas 20 aminoácidos diferentes, permitindo que alterações na 3ª base do códon muitas vezes não mudem o aminoácido."
    },
    {
        "enunciado": "Quando a troca de um nucleotídeo no DNA acarreta a substituição de um aminoácido por outro na cadeia polipeptídica funcional, temos uma:",
        "correta": "Mutação de sentido trocado (ou missense), que pode alterar a função da proteína.",
        "distratores": [
            "Mutação silenciosa, que preserva totalmente a sequência primária polipeptídica.",
            "Mutação sem sentido, que interrompe de modo prematuro a síntese da cadeia.",
            "Mutação por deleção em bloco, retirando telômeros e centrômeros celulares.",
            "Mutação euploide, com triplicação do conjunto cromossômico somático."
        ],
        "res": "A mutação missense (sentido trocado) substitui um aminoácido por outro na proteína, podendo modificar sua conformação espacial e atividade biológica."
    },
    {
        "enunciado": "O exemplo clássico humano de mutação missense em que o ácido glutâmico é substituído por valina na posição 6 da beta-globina corresponde à:",
        "correta": "Anemia falciforme, que provoca a polimerização da hemoglobina S em baixas tensões de oxigênio.",
        "distratores": [
            "Síndrome de Turner, caracterizada por monossomia do cromossomo sexual feminino.",
            "Síndrome de Down, decorrente da trissomia autossômica do cromossomo 21.",
            "Fibrose cística clássica, causada por deleção pontual do éxon 10 do transportador.",
            "Hemofilia clássica tipo A, resultante de translocação do loco do fator VIII."
        ],
        "res": "A anemia falciforme decorre de uma transversão pontual ($GAG \\rightarrow GTG$) que substitui ácido glutâmico por valina na beta-globina, gerando a hemoglobina S."
    },
    {
        "enunciado": "Uma mutação pontual que transforma um códon codificante de aminoácido em um códon de parada da tradução (stop codon) é denominada:",
        "correta": "Mutação sem sentido (ou nonsense), gerando interrupção prematura da cadeia polipeptídica.",
        "distratores": [
            "Mutação silenciosa, sem repercussão funcional sobre a proteína sintetizada.",
            "Mutação de sentido trocado, trocando um aminoácido apolar por um polar.",
            "Mutação por inversão gênica, alterando a orientação 3'-5' do transcrito.",
            "Mutação somática benigna, com amplificação contínua do número de ribossomos."
        ],
        "res": "A mutação nonsense substitui um códon de aminoácido por um códon de parada ($UAA, UAG, UGA$), truncando a síntese proteica precocemente."
    },
    {
        "enunciado": "O impacto estrutural característico causado por uma mutação nonsense em um gene codificador de proteína é:",
        "correta": "A síntese de uma molécula proteica encurtada (truncada), geralmente desprovida de função biológica.",
        "distratores": [
            "A duplicação exata do tamanho original de todas as cadeias alfa da proteína.",
            "A conversão de todos os aminoácidos hidrofílicos em aminoácidos aromáticos.",
            "A fusão da proteína produzida com o RNA transportador no sítio catalítico.",
            "O prolongamento anormal da cauda carboxiterminal por centenas de resíduos."
        ],
        "res": "A presença prematura de um stop codon interrompe a tradução no ribossomo, resultando em polipeptídeo truncado que comumente sofre degradação intracelular."
    },
    {
        "enunciado": "A inserção ou deleção de um único nucleotídeo no meio da sequência codificadora de um éxon causa um evento genético grave denominado:",
        "correta": "Mudança na matriz de leitura (frameshift), modificando todos os códons traduzidos a partir do ponto da mutação.",
        "distratores": [
            "Mutação silenciosa sinônima, sem qualquer desvio nas trincas de bases lidas.",
            "Inversão cromossômica pericêntrica, que altera a posição espacial do centrômero.",
            "Translocação equilibrada, sem ganho ou perda de material genético funcional.",
            "Aneuploidia meiótica clássica, alterando a contagem de cromossomos metafásicos."
        ],
        "res": "Como o código genético é lido em trincas sucessivas sem pontuação, a adição ou perda de 1 ou 2 bases desloca o quadro de leitura (frameshift), alterando todos os aminoácidos subsequentes."
    },
    {
        "enunciado": "A radiação ultravioleta (UV) proveniente do sol atua como agente mutagênico físico sobre as células epiteliais provocando no DNA a formação de:",
        "correta": "Dímeros de timina, caracterizados por ligações covalentes anômalas entre pirimidinas vizinhas.",
        "distratores": [
            "Quebras duplas na dupla-hélice causadas pela ionização severa do oxigênio.",
            "Desaminação oxidativa espontânea de todos os resíduos de adenina presentes.",
            "Alquilação direta de guaninas com fixação de grupamentos metila nas histonas.",
            "Despolimerização maciça dos microtúbulos que orientam os centríolos celulares."
        ],
        "res": "A luz UV excita elétrons em bases pirimídicas vizinhas na mesma fita de DNA, gerando dímeros de timina que distorcem a dupla-hélice e impedem a replicação."
    },
    {
        "enunciado": "A mutação cromossômica estrutural na qual ocorre a quebra e perda definitiva de um segmento do cromossomo é classificada como:",
        "correta": "Deleção, reduzindo o conteúdo gênico total presente no filamento cromossômico afetado.",
        "distratores": [
            "Duplicação, com repetição em tandem de um trecho cromossômico específico.",
            "Inversão, em que o trecho sofre rotação de 180 graus e é religado no mesmo ponto.",
            "Translocação, que envolve a troca recíproca entre cromossomos não homólogos.",
            "Aneuploidia, caracterizada pela presença de um cromossomo inteiro suplementar."
        ],
        "res": "Na deleção cromossômica estrutural, um bloco de genes é fisicamente perdido após quebra, gerando monossomia parcial para aquele segmento."
    },
    {
        "enunciado": "A Síndrome do Miado de Gato (Cri-du-chat), caracterizada por choro típico na infância e atraso no desenvolvimento, é provocada por qual aberração cromossômica?",
        "correta": "Deleção parcial do braço curto do cromossomo 5 (cariótipo 5p-).",
        "distratores": [
            "Trissomia completa do cromossomo 18 em linhagens celulares linfocitárias.",
            "Monossomia total do cromossomo X em células somáticas femininas (45, X0).",
            "Translocação equilibrada recíproca entre os braços dos cromossomos 9 e 22.",
            "Duplicação terminal em tandem do centrômero do cromossomo sexual masculino."
        ],
        "res": "A síndrome Cri-du-chat é um clássico modelo de deleção estrutural autossômica, causada pela perda de uma porção terminal do braço curto do cromossomo 5 ($5p-$)."
    },
    {
        "enunciado": "Quando um segmento cromossômico quebra em dois pontos, gira 180 graus e é ressoldado no mesmo cromossomo original, ocorre uma:",
        "correta": "Inversão, que inverte a ordem linear dos genes sem alterar a quantidade de DNA.",
        "distratores": [
            "Deleção, provocando a perda mecânica dos genes situados no intervalo quebrado.",
            "Duplicação, gerando duas cópias funcionais adjacentes do mesmo segmento.",
            "Translocação recíproca, transferindo genes para um cromossomo heterólogo.",
            "Monossomia, com ausência completa de um dos membros do par homólogo."
        ],
        "res": "Na inversão cromossômica, o segmento destacado realiza uma rotação de 180° antes de ser reparado, invertendo a sequência dos genes sem ganho ou perda de material."
    },
    {
        "enunciado": "A transferência ou troca de segmentos de DNA entre cromossomos que NÃO pertencem ao mesmo par de homólogos é denominada:",
        "correta": "Translocação, podendo ser recíproca ou envolver fusão cêntrica (robertsoniana).",
        "distratores": [
            "Crossing-over, que envolve troca entre cromátides homólogas na prófase I.",
            "Duplicação em tandem, adicionando cópias repetidas no mesmo filamento.",
            "Inversão paracêntrica, restrita unicamente a um dos braços cromossômicos.",
            "Poliploidia estrita, que multiplica lotes cromossômicos completos na meiose."
        ],
        "res": "A translocação envolve transferência de fragmentos de DNA entre cromossomos não homólogos, alterando grupos de ligação gênica."
    },
    {
        "enunciado": "As alterações no cariótipo de uma espécie dividem-se em aneuploidias e euploidias. As aneuploidias definem-se por:",
        "correta": "Ganho ou perda de um ou poucos cromossomos individuais dentro do cariótipo da espécie.",
        "distratores": [
            "Aumento ou diminuição de conjuntos cromossômicos completos (como 3n ou 4n).",
            "Mutações pontuais silenciosas restritas aos éxons de genes mitocondriais.",
            "Inversões de segmentos sem qualquer impacto na contagem total de centrômeros.",
            "Troca fisiológica de bases induzida pelo estresse hídrico vegetal na raiz."
        ],
        "res": "Aneuploidias são alterações numéricas que afetam apenas um ou poucos cromossomos (ex: $2n + 1$, $2n - 1$), mantendo inalterados os demais pares."
    },
    {
        "enunciado": "O principal erro citológico responsável pelo surgimento de gametas com aneuploidias durante a meiose celular é a:",
        "correta": "Não disjunção meiótica, em que cromossomos homólogos ou cromátides irmãs não se separam na anáfase.",
        "distratores": [
            "Permutação homóloga ocorrida no paquíteno entre cromátides não irmãs pareadas.",
            "Degradação mitocondrial espontânea da membrana nuclear na interfase.",
            "Condensação excessiva dos telômeros na placa metafásica equatorial.",
            "Duplicação semiconservativa do DNA ocorrida regularmente durante o período S."
        ],
        "res": "A não disjunção meiótica consiste na falha de segregação de homólogos na anáfase I ou de cromátides irmãs na anáfase II, gerando gametas com cromossomos a mais ($n+1$) ou a menos ($n-1$)."
    },
    {
        "enunciado": "Um indivíduo que apresenta cariótipo 47, XX, +21 manifesta a condição genética conhecida como:",
        "correta": "Síndrome de Down feminina, caracterizada pela trissomia do cromossomo autossômico 21.",
        "distratores": [
            "Síndrome de Turner, decorrente de monossomia sexual com cariótipo 45, X0.",
            "Síndrome de Klinefelter, que afeta indivíduos masculinos com cariótipo 47, XXY.",
            "Síndrome de Edwards, caracterizada por trissomia específica do cromossomo 18.",
            "Síndrome de Patau, determinada pela presença de um cromossomo 13 extra."
        ],
        "res": "O cariótipo $47, XX, +21$ identifica uma mulher com Síndrome de Down causada pela trissomia livre do cromossomo autossômico 21."
    },
    {
        "enunciado": "A única monossomia cromossômica compatível com a sobrevivência a termo na espécie humana é a:",
        "correta": "Síndrome de Turner (45, X0), afetando mulheres com ausência de um cromossomo sexual.",
        "distratores": [
            "Monossomia do cromossomo 21 (45, -21), comum em recém-nascidos do sexo masculino.",
            "Síndrome do Duplo Y (47, XYY), em virtude da ausência de corpúsculos de Barr.",
            "Síndrome do Miado de Gato, caracterizada pela perda completa do cromossomo 5.",
            "Triploidia humana viável (69, XXX), que atinge adultas jovens com fertilidade normal."
        ],
        "res": "A Síndrome de Turner ($45, X0$) é a única monossomia viável em humanos, pois embriões com monossomias autossômicas são inviáveis e sofrem abortamento precoce."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos
    # =========================================================================
    {
        "enunciado": "Por que a deleção de apenas 1 par de bases no início de um éxon costuma ser muito mais prejudicial à função proteica do que a substituição de 1 base?",
        "correta": "Porque a deleção altera o quadro de leitura de todos os códons seguintes (frameshift), modificando a proteína inteira.",
        "distratores": [
            "Porque a deleção impede mecanicamente a ligação da enzima RNA polimerase ao promotor.",
            "Porque a substituição de base destrói os centrômeros das células somáticas afetadas.",
            "Porque a deleção gera sempre trissomias autossômicas letais no zigoto em clivagem.",
            "Porque o código genético é lido aos pares e a perda de uma base impede a tradução."
        ],
        "res": "A remoção de 1 base altera a leitura de todos os códons posteriores (mutação frameshift) e costuma introduzir um stop codon prematuro, enquanto a substituição afeta no máximo um único aminoácido."
    },
    {
        "enunciado": "Caso uma mutação remova exatamente 3 nucleotídeos contíguos correspondentes a um códon completo no centro de um éxon, o efeito sobre a cadeia peptídica traduzida será:",
        "correta": "A perda de um único aminoácido, sem alteração na matriz de leitura dos códons seguintes.",
        "distratores": [
            "A alteração generalizada de todos os aminoácidos sintetizados a partir daquele ponto.",
            "A parada imediata e definitiva da síntese proteica em todas as organelas celulares.",
            "A duplicação automática do éxon seguinte mediada pela polimerase do citosol.",
            "A perda total da capacidade de enovelamento de todos os ribossomos eucarióticos."
        ],
        "res": "A deleção de múltiplos exatos de 3 nucleotídeos (sem envolver códon de parada) remove ou adiciona aminoácidos específicos sem provocar frameshift nos códons posteriores."
    },
    {
        "enunciado": "Bactérias expostas à luz ultravioleta ativam um mecanismo enzimático de reparo direto do DNA que quebra os dímeros de timina usando luz visível. Esse mecanismo chama-se:",
        "correta": "Fotorreativação, mediada pela ativação enzimática da fotoliase por fótons de luz azul.",
        "distratores": [
            "Recombinação homóloga meiótica, dependente do complexo sinaptonêmico.",
            "Excisão de nucleotídeos em escuro, que cliva fitas inteiras da dupla-hélice.",
            "Junção de pontas não homólogas (NHEJ), que causa grandes deleções cromossômicas.",
            "Metilação epigenética pós-traducional de histonas nucleares mitocondriais."
        ],
        "res": "A fotorreativação celular utiliza a enzima fotoliase, que absorve energia luminosa na faixa visível (azul) para quebrar as ligações anômalas dos dímeros de timina diretamente."
    },
    {
        "enunciado": "Em citogenética, a inversão cromossômica que engloba a região do centrômero e envolve ambos os braços cromossômicos recebe a designação técnica de:",
        "correta": "Inversão pericêntrica, podendo alterar a morfologia visível do cromossomo.",
        "distratores": [
            "Inversão paracêntrica, que ocorre estritamente dentro de um único braço cromossômico.",
            "Translocação robertsoniana, que funde braços longos de cromossomos acrocêntricos.",
            "Deleção terminal telomérica, que remove as sequências repetitivas das extremidades.",
            "Duplicação tandem direta, que replica os alelos adjacentes ao centrômero."
        ],
        "res": "A inversão pericêntrica engloba o centrômero (peri = ao redor), enquanto a inversão paracêntrica ocorre exclusivamente ao lado do centrômero (para = ao lado), em apenas um braço."
    },
    {
        "enunciado": "A translocação Robertsoniana é uma alteração estrutural especializada que ocorre preferencialmente entre cromossomos que possuem centrômero próximo da extremidade, denominados:",
        "correta": "Cromossomos acrocêntricos, como os pares 13, 14, 15, 21 e 22 do cariótipo humano.",
        "distratores": [
            "Cromossomos metacêntricos perfeitos, com braços de tamanho absolutamente idêntico.",
            "Cromossomos telocêntricos artificiais, presentes em todas as células de primatas.",
            "Cromossomos sexuais heterólogos, restritos ao par XY do genoma masculino.",
            "Cromossomos politênicos gigantes, exclusivos das glândulas salivares de drosófilas."
        ],
        "res": "Translocações Robertsonianas ocorrem por fusão cêntrica dos braços longos de cromossomos acrocêntricos (13, 14, 15, 21 e 22), com perda dos diminutos braços curtos (satélites)."
    },
    {
        "enunciado": "Um paciente portador de Síndrome de Down decorrente de translocação Robertsoniana entre os cromossomos 14 e 21 [t(14;21)] apresenta no exame citogenético uma contagem total de:",
        "correta": "46 cromossomos no cariótipo, com o material genético do 21 extra fundido ao cromossomo 14.",
        "distratores": [
            "47 cromossomos no cariótipo, com a presença de três cromossomos 21 livres isolados.",
            "45 cromossomos no cariótipo, manifestando monossomia severa de braços longos.",
            "48 cromossomos no cariótipo, decorrente da duplicação concomitante do cromossomo 14.",
            "69 cromossomos no cariótipo, indicando ocorrência de triploidia completa zigótica."
        ],
        "res": "Na trissomia 21 por translocação robertsoniana, o indivíduo possui 46 cromossomos: dois 21 normais e um terceiro 21 fundido ao cromossomo 14 (cromossomo derivado 14/21)."
    },
    {
        "enunciado": "A translocação recíproca entre os braços dos cromossomos 9 e 22 [t(9;22)] origina um cromossomo encurtado associado à Leucemia Mieloide Crônica, chamado de:",
        "correta": "Cromossomo Filadélfia, que gera o oncogene de fusão quimérico BCR-ABL1.",
        "distratores": [
            "Corpúsculo de Barr, que inativa um cromossomo X nas células somáticas femininas.",
            "Cromossomo de Balbiani, responsável pela síntese de ribonucleoproteínas nucleares.",
            "Cromossomo politênico, típico de larvas de insetos dípteros em desenvolvimento.",
            "Cromossomo metafásico em anel, originado pela fusão covalente dos telômeros."
        ],
        "res": "O cromossomo Filadélfia ($22q-$) resulta da translocação $t(9;22)(q34;q11)$, fundindo os genes *BCR* e *ABL1* e criando uma tirosina-quinase constitutivamente hiperativa."
    },
    {
        "enunciado": "Um paciente do sexo biológico masculino portador do cariótipo 47, XXY manifesta ginecomastia, atrofia testicular e azoospermia, quadro clínico clássico da:",
        "correta": "Síndrome de Klinefelter, aneuploidia sexual com presença de cromossomo X supranumerário.",
        "distratores": [
            "Síndrome de Turner, caracterizada pela ausência de cromatina sexual em mulheres.",
            "Síndrome do Duplo Y, com estatura elevada e produção normal de espermatozoides.",
            "Síndrome do Triplo X, que ocorre exclusivamente em indivíduos do sexo feminino.",
            "Síndrome de Edwards, com múltiplas malformações cardíacas e morte na infância."
        ],
        "res": "A Síndrome de Klinefelter ($47, XXY$) atinge indivíduos fenotipicamente masculinos que possuem um cromossomo X a mais, resultando em hipogonadismo e esterilidade."
    },
    {
        "enunciado": "Em uma paciente com cariótipo 47, XXX (Síndrome do Triplo X), quantos corpúsculos de Barr (cromatinas sexuais) serão observados no núcleo de cada célula somática?",
        "correta": "2 corpúsculos de Barr, em conformidade com a regra de dosagem gênica N - 1.",
        "distratores": [
            "3 corpúsculos de Barr, correspondente à quantidade total de cromossomos X da paciente.",
            "1 corpúsculo de Barr, idêntico ao padrão encontrado em mulheres normais 46, XX.",
            "Nenhum corpúsculo de Barr, pois a trissomia impede a inativação heterocromática.",
            "4 corpúsculos de Barr, somando o lote inativado aos cromossomos autossômicos."
        ],
        "res": "Segundo a hipótese de Lyon, as células mamíferas mantêm apenas um cromossomo X ativo por célula somática; os demais são condensados. Assim, com 3 X, inativam-se $3 - 1 = 2$ corpúsculos de Barr."
    },
    {
        "enunciado": "Um homem com cariótipo 47, XYY (Síndrome do Duplo Y) herda os dois cromossomos Y devido a uma falha de não disjunção meiótica ocorrida especificamente na:",
        "correta": "Anáfase II da espermatogênese paterna, durante a segregação das cromátides irmãs.",
        "distratores": [
            "Anáfase I da ovogênese materna, quando os cromossomos homólogos se separam.",
            "Anáfase I da espermatogênese paterna, durante a disjunção do par bivalente XY.",
            "Anáfase II da ovogênese materna, na expulsão do segundo corpúsculo polar ovular.",
            "Mitose de clivagem embrionária, logo após a formação do pró-núcleo feminino."
        ],
        "res": "O pai possui genótipo $XY$. Na anáfase I, $X$ e $Y$ se separam normalmente. Na anáfase II paterna, as cromátides irmãs do cromossomo $Y$ sofrem não disjunção, originando um espermatozoide $YY$."
    },
    {
        "enunciado": "Se a não disjunção de um par de cromossomos homólogos ocorrer na ANÁFASE I da meiose, a proporção de gametas anômalos formados ao final da divisão será de:",
        "correta": "100% dos gametas anômalos (50% n + 1 e 50% n - 1), não havendo nenhum gameta normal.",
        "distratores": [
            "50% dos gametas anômalos e 50% de gametas com quantidade cromossômica normal (n).",
            "25% dos gametas anômalos e 75% de gametas perfeitamente viáveis e normais.",
            "0%, pois a segunda divisão meiótica corrige espontaneamente o desbalanço cromossômico.",
            "75% de gametas diploides viáveis e 25% de gametas nulos sem núcleo funcional."
        ],
        "res": "Quando a não disjunção ocorre na Anáfase I, as duas células filhas ficam anormais ($n+1$ e $n-1$). Ambas sofrem a meiose II, gerando 100% de gametas com alteração numérica: dois $n+1$ e dois $n-1$."
    },
    {
        "enunciado": "Caso a não disjunção cromossômica ocorra unicamente na ANÁFASE II da meiose (durante a separação das cromátides irmãs), quais gametas serão produzidos?",
        "correta": "50% de gametas normais (n), 25% de gametas n + 1 e 25% de gametas n - 1.",
        "distratores": [
            "100% de gametas anômalos distribuídos igualmente em n + 1 e n - 1.",
            "100% de gametas normais, já que a falha cromatídica é compensada no fuso.",
            "75% de gametas com n + 1 e apenas 25% de gametas com genoma reduzido.",
            "50% de gametas diploides 2n e 50% de gametas sem qualquer cromossomo."
        ],
        "res": "Na anáfase II, apenas uma das duas células meióticas falha na separação. A célula normal produz 2 gametas normais ($n$); a célula alterada produz 1 gameta $n+1$ e 1 gameta $n-1$."
    },
    {
        "enunciado": "A Síndrome de Edwards é uma condição genética grave associada a punhos cerrados com sobreposição de dedos e malformações renais e cardíacas, causada pela:",
        "correta": "Trissomia do cromossomo 18 (cariótipo 47, XX ou XY, +18).",
        "distratores": [
            "Trissomia do cromossomo 13 (cariótipo 47, XX ou XY, +13).",
            "Trissomia do cromossomo 21 (cariótipo 47, XX ou XY, +21).",
            "Monossomia do cromossomo 5 (cariótipo 45, XX ou XY, -5).",
            "Duplicação equilibrada do braço longo do cromossomo X materno."
        ],
        "res": "A Síndrome de Edwards é clinicamente definida pela trissomia do cromossomo autossômico 18 ($47, XX/XY, +18$), caracterizando-se por graves anomalias congênitas."
    },
    {
        "enunciado": "A Síndrome de Patau na espécie humana é caracterizada por fenda labiopalatal grave, holoprosencefalia e polidactilia, sendo causada pela:",
        "correta": "Trissomia do cromossomo 13 (cariótipo 47, XX ou XY, +13).",
        "distratores": [
            "Trissomia do cromossomo 18 (cariótipo 47, XX ou XY, +18).",
            "Trissomia do cromossomo 21 (cariótipo 47, XX ou XY, +21).",
            "Monossomia do cromossomo X (cariótipo 45, X0).",
            "Deleção terminal do braço longo do cromossomo 22."
        ],
        "res": "A Síndrome de Patau decorre da trissomia do cromossomo autossômico 13 ($47, XX/XY, +13$), com alta taxa de mortalidade neonatal precoce."
    },
    {
        "enunciado": "Variedades comerciais de bananas comestíveis (como a cultivar Cavendish) apresentam cariótipo triploide (3n). Qual é a consequência direta dessa triploidia na reprodução da planta?",
        "correta": "Infertilidade por falha no pareamento meiótico, gerando frutos partenocárpicos sem sementes viáveis.",
        "distratores": [
            "Aumento maciço na germinação de sementes férteis por reprodução sexuada cruzada.",
            "Produção exclusiva de flores hermafroditas que realizam autofecundação contínua.",
            "Incapacidade completa de realizar fotossíntese em virtude da ausência de tilacoides.",
            "Multiplicação acelerada de sementes que brotam no interior da casca do fruto."
        ],
        "res": "Organismos com ploidia ímpar ($3n$) não conseguem parear seus cromossomos na meiose I de forma equilibrada, gerando gametas inviáveis e produzindo frutos sem sementes (partenocarpia)."
    },
    {
        "enunciado": "O melhoramento genético de espécies agrícolas explora amplamente variedades poliploides (como trigo hexaploide e morango octoploide) devido ao fenômeno denominado:",
        "correta": "Efeito gigas, caracterizado pelo aumento no volume celular, vigor vegetativo e frutos de maior porte.",
        "distratores": [
            "Heterose negativa, que reduz a área foliar e a síntese de amido nos caules.",
            "Vigor letal, que induz a morte celular programada após a colheita dos grãos.",
            "Inversão cromossômica direcionada, que elimina todas as pragas de insetos.",
            "Epistasia recessiva supressora, que converte cloroplastos em cromoplastos."
        ],
        "res": "Plantas poliploides possuem múltiplos conjuntos cromossômicos, o que amplia o tamanho nuclear e o volume celular (efeito gigas), traduzindo-se em caules robustos e frutos maiores."
    },
    {
        "enunciado": "Em laboratórios de citogenética e melhoramento vegetal, a substância química alcaloide utilizada para induzir artificialmente poliploidia por impedir a formação do fuso mitótico é a:",
        "correta": "Colchicina, que impede a polimerização dos microtúbulos de tubulina na metáfase.",
        "distratores": [
            "Penicilina, que bloqueia a síntese de peptidoglicano nas paredes bacterianas.",
            "Insulina recombinante, que estimula o transporte de glicose no estroma celular.",
            "Actinomicina D, que catalisa a oxigenação dos cloroplastos na fase clara.",
            "Estreptomicina, que atua ligando-se irreversivelmente ao fuso acromático."
        ],
        "res": "A colchicina liga-se às moléculas de tubulina impedindo a formação dos microtúbulos do fuso mitótico; as cromátides duplicam-se mas não segregam na anáfase, duplicando o número cromossômico."
    },
    {
        "enunciado": "Um estudo citogenético pré-natal em vilosidades coriônicas detectou cariótipo 69, XXY em todas as células embrionárias examinadas. Essa alteração genética é classificada como:",
        "correta": "Triploidia, uma alteração cromossômica numérica do grupo das euploidias.",
        "distratores": [
            "Trissomia autossômica, uma alteração numérica do grupo das aneuploidias.",
            "Translocação equilibrada recíproca entre cromossomos sexuais e autossomos.",
            "Mosaicismo pós-zigótico restrito a linhagens de leucócitos circulantes.",
            "Monossomia completa, decorrente da perda mecânica de um genoma inteiro."
        ],
        "res": "A presença de 69 cromossomos ($3n$) representa o ganho de um conjunto genômico haploide inteiro adicional ($23 \\times 3 = 69$), configurando uma triploidia (euploidia)."
    },
    {
        "enunciado": "Por qual razão biológica fundamental as monossomias autossômicas completas (como 45, -21 ou 45, -13) NÃO são encontradas entre recém-nascidos vivos na população humana?",
        "correta": "Porque provocam letalidade precoce intrauterina por desbalanço de dosagem gênica e exposição de alelos letais recessivos.",
        "distratores": [
            "Porque os cromossomos homólogos se duplicam espontaneamente antes da implantação.",
            "Porque as células do trofoblasto eliminam ativamente qualquer embrião com cromatina sexual.",
            "Porque os gametas masculinos anormais perdem o flagelo e nunca conseguem fecundar.",
            "Porque a ausência de um autossomo estimula a poliploidização de todas as células fetais."
        ],
        "res": "A perda de um autossomo inteiro reduz em 50% a dosagem de centenas de enzimas essenciais e expõe mutações letais recessivas no homólogo remanescente, causando inviabilidade embrionária precoce."
    },
    {
        "enunciado": "Estudos epidemiológicos demonstram que a taxa de incidência de trissomias autossômicas por não disjunção meiótica materna (como a Síndrome de Down) eleva-se notavelmente com:",
        "correta": "O aumento da idade materna no momento da concepção, especialmente acima dos 35 anos.",
        "distratores": [
            "A exposição precoce a temperaturas ambientais reduzidas durante a infância.",
            "O consumo moderado de alimentos ricos em glicose e carboidratos simples.",
            "O aumento da contagem de eritrócitos maduros no sangue periférico materno.",
            "A prática regular de atividade física aeróbica durante o período reprodutivo."
        ],
        "res": "Os ovócitos humanos iniciam a meiose na vida intrauterina e permanecem estacionados em prófase I (dictióteno) por décadas. Com o avançar da idade materna, as proteínas coesinas degradam-se, elevando a taxa de não disjunção meiótica."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — 3 passos cognitivos com Scaffolding
    # =========================================================================
    {
        "enunciado": "Em uma sequência de mRNA, o códon codificante 5'-UGG-3' (Triptofano) é alterado para 5'-UGA-3' por substituição de base. Classifique essa mutação pontual quanto ao seu tipo e impacto:",
        "correta": "Mutação nonsense (transição de purina G para A), que interrompe a tradução precocemente.",
        "distratores": [
            "Mutação silenciosa (transversão), que preserva o mesmo aminoácido triptofano.",
            "Mutação missense (transição), que substitui triptofano por um resíduo de arginina.",
            "Mutação frameshift (inserção), que desloca a leitura de todos os códons futuros.",
            "Mutação neutra (deleção), que retira apenas a terceira base nitrogenada da fita."
        ],
        "res": "- **Etapa 1:** A alteração de $5'-UGG-3'$ para $5'-UGA-3'$ envolve a troca da base $G$ por $A$ na segunda posição. Sendo ambas purinas, trata-se de uma transição.\n- **Etapa 2:** O códon $UGA$ é um sinal universal de parada da tradução (stop codon). Como transformou um códon codificante em parada prematura, classifica-se inequivocamente como mutação nonsense."
    },
    {
        "enunciado": "Em um éxon codificante, ocorre a inserção de exatamente 2 pares de bases nitrogenadas logo após o códon de iniciação AUG. Qual será o impacto biológico sobre a proteína resultante?",
        "correta": "Mutação frameshift severa, alterando todos os aminoácidos subsequentes e gerando proteína anômala não funcional.",
        "distratores": [
            "Adição de dois aminoácidos novos, mantendo a estrutura da proteína perfeitamente funcional.",
            "Mutação silenciosa, compensada pela degenerescência do código genético nos códons seguintes.",
            "Translocação equilibrada, transferindo o gene para outro cromossomo com expressão duplicada.",
            "Aumento na taxa de tradução proteica, pela aproximação dos ribossomos ao sítio catalítico."
        ],
        "res": "- **Etapa 1:** O código genético é decodificado estritamente em trincas sequenciais contíguas (códons de 3 nucleotídeos).\n- **Etapa 2:** A inserção de 2 bases (número não múltiplo de 3) desloca a matriz de leitura (frameshift), modificando toda a sequência de aminoácidos traduzida e frequentemente introduzindo um stop codon precoce."
    },
    {
        "enunciado": "Um homem daltônico (X^d Y) e uma mulher com visão normal homozigota (X^D X^D) tiveram uma filha com Síndrome de Turner (45, X0) que É DALTÔNICA. Aponte em qual genitor ocorreu a não disjunção meiótica:",
        "correta": "Na mãe, que gerou um óvulo sem cromossomo sexual (gameta nulo), sendo o único cromossomo Xd herdado do pai.",
        "distratores": [
            "No pai, que formou um espermatozoide desprovido de cromossomo sexual na anáfase II.",
            "Em ambos os genitores simultaneamente, por inativação aleatória de cromossomos homólogos.",
            "No pai, que transmitiu um cromossomo Y defeituoso que se degradou na fecundação.",
            "Na mãe, que transmitiu o alelo mutante XD mas sofreu mutação reversa no zigoto."
        ],
        "res": "- **Etapa 1:** A filha tem Síndrome de Turner ($45, X0$) e é daltônica ($X^d 0$). Logo, seu único cromossomo X carrega o alelo recessivo $X^d$.\n- **Etapa 2:** A mãe é homozigota normal ($X^D X^D$) e não possui o alelo $X^d$. Quem doou o cromossomo $X^d$ foi obrigatoriamente o pai. Portanto, a mãe sofreu não disjunção e produziu um óvulo anômalo desprovido de cromossomo sexual (gameta nulo)."
    },
    {
        "enunciado": "Um casal de visão normal tem um filho com Síndrome de Klinefelter (47, XXY) que é DALTÔNICO. Sabendo que a mãe é portadora heterozigota (X^D X^d) e o pai é normal (X^D Y), onde ocorreu o erro meiótico?",
        "correta": "Na anáfase II materna, por não disjunção das cromátides irmãs portadoras do alelo Xd.",
        "distratores": [
            "Na anáfase I paterna, por falha na separação dos cromossomos sexuais heterólogos X e Y.",
            "Na anáfase I materna, gerando um ovócito portador simultâneo dos cromossomos XD e Xd.",
            "Na anáfase II paterna, por não disjunção de cromátides irmãs do cromossomo sexual Y.",
            "Na mitose pós-zigótica, por perda mecânica de um cromossomo sexual materno normal."
        ],
        "res": "- **Etapa 1:** O filho é Klinefelter ($47, XXY$) e daltônico, logo seu genótipo sexual é $X^d X^d Y$. O cromossomo $Y$ veio obrigatoriamente do pai normal ($X^D Y$).\n- **Etapa 2:** O paciente herdou DOIS cromossomos $X^d$ idênticos da mãe. Como a mãe é heterozigota ($X^D X^d$), ela só pode gerar um gameta com dois $X^d$ por não disjunção das cromátides irmãs na anáfase II da meiose."
    },
    {
        "enunciado": "Um homem com cariótipo 47, XYY casa-se com mulher normal (46, XX). Durante a meiose masculina, quais gametas normais e equilibrados esse homem produzirá em maior abundância?",
        "correta": "50% de espermatozoides normais portadores de X e 50% de espermatozoides normais portadores de Y.",
        "distratores": [
            "100% de espermatozoides anômalos portadores da combinação duplicada YY.",
            "75% de espermatozoides diploides com cariótipo 46, XY e 25% de espermatozoides nulos.",
            "33% com X, 33% com Y e 34% de espermatozoides totalmente inviáveis sem centrômero.",
            "Exclusivamente espermatozoides com 24 cromossomos portadores da combinação XY."
        ],
        "res": "- **Etapa 1:** Em homens $47, XYY$, o cromossomo Y extra tende a ser perdido ou expelido durante a prófase e metáfase meiótica na linhagem germinativa.\n- **Etapa 2:** A vasta maioria das células completa a gametogênese de modo balanceado, produzindo predominantemente espermatozoides normais $23, X$ (50%) e $23, Y$ (50%), gerando filhos com cariótipo normal."
    },
    {
        "enunciado": "Uma mulher clinicamente saudável possui cariótipo 45, XX, t(14;21) por translocação Robertsoniana equilibrada. Se ela engravidar de homem normal (46, XY), qual a probabilidade de ter filho viável com Síndrome de Down?",
        "correta": "1/3 (aproximadamente 33,3%) dos nascidos vivos viáveis, decorrente da herança do cromossomo t(14;21) e do 21 livre.",
        "distratores": [
            "1/6 (aproximadamente 16,7%), considerando todas as combinações zigóticas teóricas viáveis.",
            "1/2 (50%), pois a translocação segrega obrigatoriamente em proporção de mono-hibridismo.",
            "100%, já que o cromossomo translocado não se separa durante a anáfase I ovular.",
            "0%, pois portadoras de translocação equilibrada são biologicamente inférteis."
        ],
        "res": "- **Etapa 1:** A mãe forma 6 tipos de gametas: 3 viáveis (normal 14 e 21; portador equilibrado $t(14;21)$; e trissomia 21 com $t(14;21) + 21$) e 3 inviáveis por monossomia/trissomia 14 (abortos espontâneos precoces).\n- **Etapa 2:** Entre os 3 conceptos geneticamente viáveis que chegam ao nascimento, exatamente 1 apresentará Síndrome de Down por translocação ($46, t(14;21), +21$), o que representa $1/3$ (cerca de 33,3%)."
    },
    {
        "enunciado": "Um segmento de cromossomo original contendo os locos A B C • D E F G (onde • representa o centrômero) sofreu alteração para A B C • D G F E. Classifique com rigor essa mutação estrutural:",
        "correta": "Inversão paracêntrica, pois ocorreu em um único braço cromossômico sem envolver o centrômero.",
        "distratores": [
            "Inversão pericêntrica, pois englobou a região centromérica e alterou o índice braquial.",
            "Deleção intersticial, com perda irrevogável dos locos gênicos centrais D e E.",
            "Translocação recíproca, com transferência de fragmentos para um cromossomo homólogo.",
            "Duplicação direta em tandem, replicando a sequência de éxons dos genes F e G."
        ],
        "res": "- **Etapa 1:** A sequência original no braço longo era $E-F-G$. Na sequência mutada, essa porção aparece invertida como $G-F-E$, caracterizando uma inversão cromossômica.\n- **Etapa 2:** O centrômero (•) situa-se entre os genes $C$ e $D$, não tendo sido incluído no segmento invertido ($EFG$). Portanto, trata-se estritamente de uma inversão paracêntrica."
    },
    {
        "enunciado": "Em uma paciente com Síndrome de Down por trissomia livre (47, XX, +21), a análise molecular revelou que os dois cromossomos 21 maternos carregavam marcadores genéticos heterozigotos distintos. Onde ocorreu a não disjunção?",
        "correta": "Na anáfase I materna, pois a não separação dos cromossomos homólogos preservou marcadores alélicos distintos.",
        "distratores": [
            "Na anáfase II materna, pois a separação irregular de cromátides irmãs duplica alelos idênticos.",
            "Na anáfase I paterna, indicando que o cromossomo supranumerário foi herdado do espermatozoide.",
            "Na anáfase II paterna, por duplicação do centrômero homólogo durante a espermiogênese.",
            "Na primeira clivagem do zigoto, caracterizando um mosaicismo cromossômico somático tardio."
        ],
        "res": "- **Etapa 1:** Na meiose I, separam-se os cromossomos homólogos materno e paterno que carregam alelos diferentes (heterozigose).\n- **Etapa 2:** Se o gameta recebeu os dois homólogos maternos diferentes, o erro ocorreu obrigatoriamente na anáfase I. Se tivesse ocorrido na anáfase II, as cromátides irmãs seriam idênticas (homozigose para os marcadores)."
    },
    {
        "enunciado": "Células meristemáticas vegetais diploides (2n = 16) foram incubadas com colchicina durante a metáfase mitótica, impedindo a anáfase. Ao completarem o ciclo celular, qual será a ploidia dessas células?",
        "correta": "Células tetraploides (4n = 32 cromossomos), devido à duplicação do DNA sem citocinese e anáfase.",
        "distratores": [
            "Células triploides (3n = 24 cromossomos), por retenção assimétrica de microtúbulos.",
            "Células haploides (n = 8 cromossomos), decorrente de divisão reducional acidental.",
            "Células aneuploides com 17 cromossomos, por não disjunção de apenas um centrômero.",
            "Células anucleadas inviáveis, em razão da lise total da carioteca no período G2."
        ],
        "res": "- **Etapa 1:** A colchicina desorganiza o fuso mitótico, de modo que as cromátides irmãs já duplicadas no período S não conseguem migrar para os polos celulares opostos.\n- **Etapa 2:** O envelope nuclear reconstrói-se englobando todas as 32 cromátides irmãs no mesmo núcleo e a célula não se divide, tornando-se tetraploide ($4n = 32$ cromossomos)."
    },
    {
        "enunciado": "A fusão gênica oncogênica BCR-ABL1 no cromossomo Filadélfia [t(9;22)] desencadeia a leucemia mieloide crônica porque a proteína quimérica sintetizada:",
        "correta": "Atua como uma tirosina-quinase constitutivamente ativa, estimulando a proliferação celular ininterrupta.",
        "distratores": [
            "Bloqueia totalmente a síntese de ATP na cadeia transportadora de elétrons mitocondrial.",
            "Inativa os canais de sódio e potássio na membrana dos macrófagos alveolares.",
            "Degrada diretamente a fita de mRNA que transcreve os receptores de membrana T.",
            "Impede a metilação de telômeros, encurtando o ciclo mitótico das células-tronco."
        ],
        "res": "- **Etapa 1:** O proto-oncogene *ABL1* (cromossomo 9) codifica uma tirosina-quinase cuja atividade é rigidamente regulada na célula normal.\n- **Etapa 2:** Quando fundido ao gene *BCR* (cromossomo 22), o domínio inibitório de ABL1 é perdido, gerando uma proteína de fusão que sinaliza divisão celular de forma ininterrupta, promovendo a leucemia."
    },
    {
        "enunciado": "Um bebê nasce com Síndrome de Edwards (47, XY, +18). O sequenciamento genético comprovou que os dois cromossomos 18 extras eram cópias idênticas da mesma cromátide materna. Em qual momento ocorreu o erro?",
        "correta": "Na anáfase II materna, em que cromátides irmãs duplicadas falharam em segregar para polos opostos.",
        "distratores": [
            "Na anáfase I materna, caracterizada pela não separação de cromossomos homólogos bivalentes.",
            "Na espermatogênese paterna primária, antes do emparelhamento das tétrades na prófase.",
            "Na anáfase I paterna, decorrente da retenção do cromossomo sexual Y supranumerário.",
            "Durante a ovogênese no período fetal, logo na formação das primeiras ovogônias 2n."
        ],
        "res": "- **Etapa 1:** Cromátides irmãs idênticas originam-se na fase S e devem ser separadas exclusivamente na segunda divisão meiótica (anáfase II).\n- **Etapa 2:** Como o concepto recebeu duas cópias cromatídicas maternas rigorosamente idênticas, a não disjunção ocorreu de forma comprovada na anáfase II materna."
    },
    {
        "enunciado": "No Xeroderma Pigmentoso, mutações recessivas inativam o sistema de Reparo por Excisão de Nucleotídeos (NER). A consequência clínica direta observada nos pacientes é:",
        "correta": "Incapacidade de reparar dímeros de timina induzidos por UV, resultando em altíssimo risco de câncer de pele precoce.",
        "distratores": [
            "Incapacidade de digerir lactose pela mucosa intestinal, com dores e diarreia osmótica.",
            "Degradação acelerada da mielina cerebral, manifestando ataxia e convulsões frequentes.",
            "Deficiência severa na coagulação sanguínea por ausência de síntese de protrombina.",
            "Crescimento ósseo descontrolado decorrente de hiperatividade de osteoblastos faciais."
        ],
        "res": "- **Etapa 1:** O complexo enzimático de excisão de nucleotídeos (NER) é o principal mecanismo celular responsável por reconhecer e extirpar dímeros de timina formados pela radiação UV.\n- **Etapa 2:** Sem esse reparo funcional, as lesões no DNA persistem e acumulam mutações a cada replicação celular, elevando em milhares de vezes o risco de carcinomas e melanomas em áreas expostas ao sol."
    },
    {
        "enunciado": "Dada a fita de mRNA original 5'-AUG-UUU-UCU-UAC-UAA-3'. Se ocorrer a deleção da primeira uracila no segundo códon (UUU vira UU), como ficará a sequência peptídica traduzida?",
        "correta": "Metionina - Fenilalanina - Leucina - Leucina, com alteração dos aminoácidos e perda do stop codon original.",
        "distratores": [
            "Metionina - Prolina - Serina - Tirosina, sem alteração de tamanho em relação à original.",
            "Metionina e parada imediata da tradução no segundo códon por formação de stop codon precoce.",
            "Metionina - Fenilalanina - Serina - Tirosina, preservando intacta a proteína de origem.",
            "Inviabilidade total de tradução por degradação imediata de todo o complexo ribossômico."
        ],
        "res": "- **Etapa 1:** A sequência original é $AUG$ (Met) - $UUU$ (Phe) - $UCU$ (Ser) - $UAC$ (Tyr) - $UAA$ (Stop). Deletando a primeira $U$ do segundo códon, as trincas são reagrupadas: $AUG - UUU - CUU - ACU - AA...$\n- **Etapa 2:** A leitura torna-se $AUG$ (Met) - $UUC$ (Phe) - $UUA$ (Leu) - $CUA$ (Leu)... alterando os aminoácidos e desfazendo o códon de parada original ($UAA$), caracterizando uma mutação frameshift típica."
    },
    {
        "enunciado": "Uma melancia diploide (2n = 22) teve seu cariótipo duplicado quimicamente para tetraploide (4n = 44) e foi cruzada com uma diploide normal (2n = 22). Qual a ploidia da semente F1 e por que os frutos serão sem sementes?",
        "correta": "A semente F1 é triploide (3n = 33); a planta adulta terá meiose desbalanceada e não formará sementes viáveis.",
        "distratores": [
            "A semente F1 é tetraploide (4n = 44); formará frutos gigantes com o dobro de sementes férteis.",
            "A semente F1 é diploide (2n = 22); perderá os cromossomos extras por apoptose celular no caule.",
            "A semente F1 é pentaploide (5n = 55); suas flores não produzirão pólen nem gineceu funcional.",
            "A semente F1 é aneuploide (2n + 1 = 23); terá esterilidade ligada a genes do cromossomo sexual."
        ],
        "res": "- **Etapa 1:** O progenitor tetraploide ($4n = 44$) forma gametas diploides ($2n = 22$). O progenitor diploide ($2n = 22$) forma gametas haploides ($n = 11$). A semente híbrida F1 será triploide ($3n = 33$ cromossomos).\n- **Etapa 2:** Quando a planta F1 floresce, os 3 conjuntos de cromossomos não pareiam adequadamente na anáfase I meiótica, gerando gametas inviáveis e produzindo as famosas melancias comerciais sem sementes."
    },
    {
        "enunciado": "Um paciente adulto apresenta exame citogenético com duas linhagens celulares distintas: 60% dos linfócitos exibem 46, XY e 40% exibem 47, XXY. Esse quadro genético é denominado:",
        "correta": "Mosaicismo cromossômico, resultante de uma não disjunção mitótica ocorrida após a fertilização zigótica.",
        "distratores": [
            "Quimerismo congênito, decorrente da fusão de dois blastocistos de genitores diferentes.",
            "Aneuploidia meiótica pura, originada obrigatoriamente durante a espermatogênese primária.",
            "Translocação equilibrada recíproca, com manifestação celular dependente da temperatura.",
            "Inversão pericêntrica estável, que altera o padrão de bandas G nos leucócitos periféricos."
        ],
        "res": "- **Etapa 1:** A presença de duas ou mais populações celulares com cariótipos distintos no mesmo indivíduo derivadas de um único zigoto define o mosaicismo cromossômico.\n- **Etapa 2:** Como o embrião iniciou com cariótipo uniforme e uma fração de suas células adquiriu o cromossomo extra, o erro decorreu de uma não disjunção mitótica pós-zigótica durante as primeiras clivagens."
    },
    {
        "enunciado": "Em uma família, a mãe é portadora equilibrada de translocação t(14;21) e o pai é normal. Dentre todas as gestações viáveis e inviáveis estabelecidas, qual a porcentagem teórica de conceptos que sofrem abortamento espontâneo precoce?",
        "correta": "50% de todas as concepções teóricas (3 em cada 6 combinações zigóticas sofrem letalidade precoce).",
        "distratores": [
            "16,7% das concepções teóricas, correspondente exclusivamente à monossomia do cromossomo 21.",
            "33,3% das concepções teóricas, agrupando as anomalias autossômicas do cromossomo 14.",
            "75% das concepções teóricas, por incompatibilidade imunológica fetal uterina materna.",
            "0%, pois embriões portadores de translocação robertsoniana sobrevivem invariavelmente até o parto."
        ],
        "res": "- **Etapa 1:** A segregação materna produz 6 combinações gaméticas teóricas: normal, portador equilibrado, trissomia 21 (essas 3 viáveis), e trissomia 14, monossomia 14 e monossomia 21.\n- **Etapa 2:** As 3 combinações desbalanceadas (trissomia 14, monossomia 14 e monossomia 21) são rigorosamente letais no início do desenvolvimento embrionário, gerando abortamento espontâneo precoce em $3/6 = 50\\%$ de todas as concepções."
    },
    {
        "enunciado": "Se um espermatozoide portador de não disjunção sexual com constituição 24, XY fecundar um ovócito normal 23, X, qual será o cariótipo e a condição clínica do concepto?",
        "correta": "47, XXY, resultando em um indivíduo do sexo masculino com Síndrome de Klinefelter.",
        "distratores": [
            "47, XYY, resultando em um indivíduo do sexo masculino com Síndrome do Duplo Y.",
            "47, XXX, originando uma fêmea com Síndrome do Triplo X e dois corpúsculos de Barr.",
            "45, X0, caracterizando uma mulher de baixa estatura com Síndrome de Turner.",
            "46, XY, pois o óvulo materno degrada ativamente o cromossomo X supranumerário paterno."
        ],
        "res": "- **Etapa 1:** Somam-se os cromossomos dos dois gametas envolvidos na fertilização: ovócito ($23, X$) + espermatozoide ($24, XY$) = $47, XXY$.\n- **Etapa 2:** A presença do cromossomo Y com o gene *SRY* determina a diferenciação gonadal masculina, e a presença de dois cromossomos X configura a Síndrome de Klinefelter."
    },
    {
        "enunciado": "Uma inversão cromossômica paracêntrica ocorre quando o segmento invertido não contém o centrômero. Se ocorrer crossing-over dentro da alça de inversão na meiose, quais cromátides anômalas surgem?",
        "correta": "Uma cromátide dicêntrica (com dois centrômeros) e uma cromátide acêntrica (sem centrômero).",
        "distratores": [
            "Duas cromátides circulares estáveis com centrômeros fundidos covalentemente.",
            "Quatro cromátides normais idênticas sem qualquer perda ou duplicação gênica.",
            "Duas cromátides monocêntricas normais e duas cromátides poliploides funcionais.",
            "Cromátides com translocação robertsoniana entre os telômeros dos cromossomos sexuais."
        ],
        "res": "- **Etapa 1:** Na meiose de indivíduos heterozigotos para inversão paracêntrica, os cromossomos homólogos formam uma alça para parear os segmentos correspondentes.\n- **Etapa 2:** Uma permuta dentro dessa alça liga segmentos contendo dois centrômeros (formando uma ponte dicêntrica que se quebra na anáfase) e um fragmento sem centrômero (acêntrico, que se perde no citosol), gerando gametas inviáveis."
    },
    {
        "enunciado": "O trigo cultivado moderno (Triticum aestivum) é um alohexaploide com 2n = 6x = 42 cromossomos. Quantos cromossomos compõem o conjunto haploide gamético (n) e o conjunto genômico básico (x)?",
        "correta": "n = 21 cromossomos no gameta e x = 7 cromossomos em cada conjunto genômico básico ancestral.",
        "distratores": [
            "n = 42 cromossomos no gameta e x = 6 cromossomos em cada conjunto genômico ancestral.",
            "n = 14 cromossomos no gameta e x = 7 cromossomos em cada conjunto genômico ancestral.",
            "n = 7 cromossomos no gameta e x = 21 cromossomos em cada conjunto genômico ancestral.",
            "n = 28 cromossomos no gameta e x = 14 cromossomos em cada conjunto genômico ancestral."
        ],
        "res": "- **Etapa 1:** O número cromossômico somático da espécie hexaploide é $2n = 42$. Portanto, o número de cromossomos em seus gametas haploides é $n = 42 / 2 = 21$.\n- **Etapa 2:** Como a espécie é hexaploide ($6x = 42$), o número básico de cromossomos do genoma ancestral de cada uma das três espécies que o constituíram é $x = 42 / 6 = 7$ cromossomos."
    },
    {
        "enunciado": "A teoria dos dois golpes de Knudson na oncogênese postula que o desenvolvimento de tumores em genes supressores tumorais (como o gene RB1 do retinoblastoma) requer:",
        "correta": "A inativação mutacional de ambos os alelos do gene supressor (perda de heterozigose celular).",
        "distratores": [
            "A hiperativação de um único alelo dominante promotor de telomerase citoplasmática.",
            "A duplicação em tandem de ambos os cromossomos homólogos durante a interfase.",
            "A perda irreversível do cromossomo sexual Y em todas as células epiteliais do órgão.",
            "A fusão acêntrica de dois cromossomos metacêntricos induzida por radiação infravermelha."
        ],
        "res": "- **Etapa 1:** Genes supressores de tumor (como *RB1* e *TP53*) atuam como freios celulares e comportam-se de forma recessiva ao nível funcional celular.\n- **Etapa 2:** Pela teoria dos dois golpes de Alfred Knudson, é necessária a inativação de ambas as cópias alélicas (o 'primeiro golpe' pode ser herdado ou somático, e o 'segundo golpe' é somático) para que a célula perca o controle proliferativo e origine o tumor."
    }
]

def validar_regras():
    print(f"[INFO] Total de questões cadastradas: {len(raw_questoes)}")
    assert len(raw_questoes) == 60, f"Erro: esperava 60 questões, obteve {len(raw_questoes)}"
    
    # 1. Checagem de tamanho dos enunciados e alternativas
    for idx, q in enumerate(raw_questoes, 1):
        enun_len = len(q["enunciado"])
        if enun_len > 500:
            print(f"[ALERTA] Q{idx}: Enunciado longo ({enun_len} chars)")
        cor_len = len(q["correta"])
        if cor_len > 250:
            print(f"[ALERTA] Q{idx}: Correta longa ({cor_len} chars): {q['correta'][:60]}")
        for d_i, dist in enumerate(q["distratores"]):
            d_len = len(dist)
            if d_len > 250:
                print(f"[ALERTA] Q{idx}: Distrator {d_i+1} longo ({d_len} chars): {dist[:60]}")
                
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
        print(f"[ERRO CRÍTICO] Similaridade >= 60%! Ajuste os enunciados antes de prosseguir.")
        sys.exit(1)
        
    # 3. Checagem de Scaffolding nas questões 41 a 60
    for idx in range(40, 60):
        res = raw_questoes[idx]["res"]
        if "- **Etapa 1:**" not in res or "- **Etapa 2:**" not in res:
            print(f"[ERRO CRÍTICO] Q{idx+1} não possui Scaffolding obrigatório (Etapa 1 e Etapa 2)!")
            sys.exit(1)
            
    print("[OK] Todas as pré-validações passaram com sucesso!")

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Mutações Gênicas (Pontuais, Frameshift e Mecanismos de Reparo) e Mutações Cromossômicas (Estruturais e Numéricas: Aneuploidias e Euploidias)"')
    linhas.append('ebook_fonte: "em-bio-c47-obj1-mutacoes-genicas-cromossomicas.md"')
    linhas.append('habilidades: "EM13CNT202, EM13CNT301"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: Mutações Gênicas e Mutações Cromossômicas")
    linhas.append("")

    gabarito_contagem = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}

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

        target_letra = letras[i % 5]
        target_idx = i % 5
        gabarito_contagem[target_letra] += 1

        alts_lista = [None] * 5
        alts_lista[target_idx] = q["correta"]

        dist_idx = 0
        for pos in range(5):
            if pos != target_idx:
                alts_lista[pos] = q["distratores"][dist_idx]
                dist_idx += 1

        linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: mutacoes-genicas-cromossomicas -->")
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
    linhas.append("1. AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. *Biologia Moderna*. 1. ed. São Paulo: Moderna, 2016.")
    linhas.append("2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("3. GRIFFITHS, Anthony J. F. et al. *Introdução à Genética*. 11. ed. Rio de Janeiro: Guanabara Koogan, 2016.")
    linhas.append("4. KNUDSON, Alfred G. Mutation and cancer: statistical study of retinoblastoma. *Proceedings of the National Academy of Sciences*, v. 68, n. 4, p. 820-823, 1971.")
    linhas.append("5. NUSSBAUM, Robert L. et al. *Thompson & Thompson: Genética Médica*. 8. ed. Rio de Janeiro: Elsevier, 2016.")
    linhas.append("")

    print(f"[INFO] Distribuição do gabarito: {gabarito_contagem}")
    return "\n".join(linhas)

if __name__ == "__main__":
    validar_regras()
    markdown_content = gerar_markdown()
    
    draft_path = r"C:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_bio_em_c47.md"
    dest_path = r"content/medio/volume-unico/biologia/cap-47-mutacoes-genicas-cromossomicas/ebooks/em-bio-c47-obj1-mutacoes-genicas-cromossomicas-exercicios.md"
    
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(markdown_content)
        
    print(f"[OK] Rascunho temporário gerado em: {draft_path}")
    print("[INFO] Executando validador_educamob.py...")
    
    cmd = [sys.executable, "validador_educamob.py", draft_path, dest_path]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print(res.stderr)
        
    if res.returncode == 0:
        print("[SUCESSO] Capítulo 47 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

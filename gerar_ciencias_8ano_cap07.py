# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Ciências - 8º Ano - Capítulo 07
Habilidade: EF08CI07
Objeto: Mecanismos reprodutivos em plantas e animais
Destino: content/fundamental-2/8-ano/ciencias/cap-07-mecanismos-reprodutivos-plantas-animais/ebooks/ef08ci07-exercicios.md
"""

import os
import subprocess
import re
import random

questoes_basicas = [
    (
        "Como a biologia define o conceito fundamental de 'reprodução assexuada' observada em diversos organismos vivos?",
        [
            "Processo pelo qual um único organismo genitor dá origem a descendentes geneticamente idênticos a si mesmo (clones), por meio de divisões celulares mitóticas, sem fusão de gametas.",
            "Fusão obrigatória de dois gametas haploides com troca de partes de cromossomos homólogos.",
            "Transformação de uma planta adulta em um animal invertebrado por metamorfose espontânea.",
            "Produção exclusiva de descendentes estéreis incapazes de realizar qualquer divisão celular.",
            "Mecanismo em que a prole herda apenas o material genético fornecido pelo meio ambiente mineral."
        ],
        "A",
        "A reprodução assexuada ocorre sem fecundação ou meiose; um único genitor gera cópias clonais de seu patrimônio genético através de mitoses."
    ),
    (
        "Qual modalidade de reprodução assexuada é característica de bactérias e protozoários unicelulares, em que a célula-mãe duplica seu DNA e divide-se em duas células-filhas de mesmo tamanho?",
        [
            "Bipartição, cissiparidade ou fissão binária.",
            "Fecundação cruzada externa.",
            "Partenogênese telítoca.",
            "Polinização anemófila.",
            "Estrobilação de medusas."
        ],
        "A",
        "A bipartição ou cissiparidade é a forma clássica de multiplicação assexuada de seres unicelulares, gerando duas células geneticamente idênticas a partir de uma célula preexistente."
    ),
    (
        "Em organismos como a levedura unicelular e o cnidário de água doce conhecido como hidra, qual mecanismo reprodutivo envolve a formação de uma protuberância na superfície corporal que cresce e pode se desprender?",
        [
            "Brotamento ou gemiparidade.",
            "Fecundação interna com cópula.",
            "Formação de frutos carnosos.",
            "Fragmentação de sementes aladas.",
            "Autofecundação hermafrodita."
        ],
        "A",
        "No brotamento, um broto lateral desenvolve-se por sucessivas mitoses a partir do corpo do genitor, podendo soltar-se para levar vida livre ou permanecer agregado formando colônias."
    ),
    (
        "Quando uma planária de água doce ou uma estrela-do-mar tem seu corpo seccionado acidentalmente em fragmentos e cada pedaço regenera os tecidos faltantes formando um indivíduo completo, o processo é classificado como:",
        [
            "Fragmentação seguida de regeneração.",
            "Dupla fecundação vegetal.",
            "Polinização zoófila.",
            "Desenvolvimento ovovivíparo.",
            "Metagênese com fase de pólipo fixo."
        ],
        "A",
        "A fragmentação aproveita a alta capacidade de diferenciação e mitose de células-tronco totipotentes para recompor um organismo inteiro a partir de um pedaço corporal destacado."
    ),
    (
        "Como é denominado o mecanismo biológico vegetal pelo qual novas plantas completas desenvolvem-se a partir de estruturas somáticas como estolões do morangueiro, tubérculos da batata-inglesa ou rizomas da bananeira?",
        [
            "Propagação vegetativa (multiplicação vegetativa).",
            "Polinização ornitófila por beija-flores.",
            "Fecundação cruzada em flores hermafroditas.",
            "Dispersão de sementes por aves frugívoras.",
            "Metamorfose completa com fase de casulo."
        ],
        "A",
        "A propagação vegetativa é uma modalidade assexuada das plantas em que gemas presentes em caules modificados (tubérculos, estolões, rizomas ou bulbos) enraízam e originam novos indivíduos clonais."
    ),
    (
        "Em certas espécies como os pulgões de plantas e as abelhas (na formação exclusiva de zangões machos a partir de óvulos não fertilizados da rainha), qual fenômeno reprodutivo ocorre?",
        [
            "Partenogênese, o desenvolvimento embrionário a partir de um óvulo sem a participação de espermatozoide.",
            "Fecundação externa em poças de água doce.",
            "Brotamento por gemas caulinares profundas.",
            "Esporulação em cápsulas de musgos.",
            "Clonagem laboratorial induzida por vírus."
        ],
        "A",
        "A partenogênese é o desenvolvimento de um embrião a partir de um gameta feminino virgem (não fecundado); nas abelhas melíferas, óvulos não fecundados originam zangões haploides (arrenótoca)."
    ),
    (
        "Qual é a grande VANTAGEM evolutiva da reprodução assexuada e qual é a sua principal LIMITAÇÃO ou desvantagem ecológica?",
        [
            "Vantagem: rapidez e baixo gasto de energia para colonizar ambientes estáveis; Limitação: ausência de variabilidade genética, tornando toda a população vulnerável a novas doenças ou alterações climáticas.",
            "Vantagem: geração de infinitas combinações gênicas originais; Limitação: necessidade de encontrar um parceiro reprodutivo.",
            "Vantagem: produção de grandes frutos carnosos; Limitação: dependência de abelhas para fecundação.",
            "Vantagem: proteção do embrião no útero; Limitação: produção exclusiva de filhotes machos.",
            "Vantagem: imunidade total contra predadores; Limitação: tempo de gestação superior a dez anos."
        ],
        "A",
        "A reprodução assexuada dispensa parceiro e economiza energia multiplicando genótipos bem-sucedidos rapidamente, mas gera clones uniformes: se surgir um parasita letal, todos morrem juntos."
    ),
    (
        "Qual é a característica nuclear que define a 'reprodução sexuada' em animais e plantas?",
        [
            "A ocorrência de divisão celular por meiose para formar gametas haploides e a subsequente fusão celular (fecundação), originando um zigoto com nova combinação genética.",
            "A divisão mitótica de uma célula em duas células geneticamente clones.",
            "O crescimento de brotos laterais que se destacam da casca de árvores.",
            "A germinação de esporos bacterianos resistentes ao calor do solo.",
            "A absorção direta de moléculas de clorofila da água do mar."
        ],
        "A",
        "A reprodução sexuada conjuga a meiose (que reduz a ploidia pela metade e recombina alelos) com a fecundação (singamia), restaurando a diploidia e criando indivíduos geneticamente únicos."
    ),
    (
        "Quais são os três motores citológicos e genéticos fundamentais responsáveis por gerar contínua 'variabilidade genética' na reprodução sexuada?",
        [
            "A permutação (crossing-over na Prófase I), a segregação independente dos cromossomos homólogos (na Anáfase I) e o encontro aleatório dos gametas na fecundação.",
            "A divisão binária simples, a duplicação mitótica do centrômero e a citocinese.",
            "O resfriamento do citoplasma, a quebra de ribossomos e a perda de mitocôndrias.",
            "A fotossíntese foliar, a transpiração estomática e o transporte de seiva elaborada.",
            "A atração gravitacional, a pressão atmosférica e a umidade relativa do ar."
        ],
        "A",
        "O crossing-over embaralha pedaços de cromossomos homólogos, a segregação na anáfase I separa combinações de cromossomos ao acaso e a fertilização aleatória junta gametas únicos, maximizando a diversidade."
    ),
    (
        "Por que a variabilidade genética gerada pela reprodução sexuada é tão vital para a sobrevivência das espécies a longo prazo na escala evolutiva?",
        [
            "Porque confere plasticidade adaptativa à população, aumentando a probabilidade de que alguns indivíduos possuam características vantajosas para sobreviver e deixar descendentes caso ocorra uma mudança ambiental brusca.",
            "Porque garante que todos os indivíduos de uma espécie nasçam com a mesma altura e peso corporal.",
            "Porque impede que os animais sofram mutações genéticas benéficas ao longo da vida.",
            "Porque transforma todos os organismos em predadores carnívoros no topo da cadeia trófica.",
            "Porque elimina a necessidade de os seres vivos se alimentarem e respirarem oxigênio."
        ],
        "A",
        "A diversidade fenotípica é a matéria-prima sobre a qual atua a seleção natural darwiniana: quanto mais diversa a população, maior a chance de linhagens resistirem a patógenos ou mudanças no clima."
    ),
    (
        "Em animais como a maioria dos peixes ósseos e sapos, qual estratégia de fecundação predomina e qual é sua característica ecológica marcante?",
        [
            "Fecundação externa em meio aquático, na qual macho e fêmea liberam milhares de gametas na água ao mesmo tempo, sofrendo alta perda por predação e dispersão.",
            "Fecundação interna com longo período de gestação intrauterina e amamentação.",
            "Desenvolvimento de ovos com casca calcária dura depositados na areia de dunas secas.",
            "Fecundação aérea através da troca de esporos levados pelo vento quente.",
            "Autofecundação hermafrodita no interior de casulos de seda subterrâneos."
        ],
        "A",
        "A fecundação externa depende da água líquida para o espermatozoide nadar até o óvulo; a taxa de sobrevivência dos gametas é baixa, o que exige a produção de milhares ou milhões de ovos."
    ),
    (
        "Qual adaptação reprodutiva foi absolutamente crucial para que os animais vertebrados (como répteis, aves e mamíferos) pudessem colonizar em definitivo a terra firme sem depender de corpos d'água para acasalar?",
        [
            "A fecundação interna, na qual os espermatozoides são depositados diretamente no trato reprodutor feminino, protegidos contra a dessecação pelo ar.",
            "A perda total dos órgãos genitais e o retorno à reprodução por divisão binária.",
            "A absorção de oxigênio exclusivamente através da pele molhada do corpo.",
            "O voo sincronizado durante as noites de tempestade com relâmpagos.",
            "A substituição de espermatozoides por sementes com casca vegetal lenhosa."
        ],
        "A",
        "A fecundação interna liberta os animais da dependência de poças ou rios para o encontro de gametas, viabilizada por órgãos copuladores e deposição do esperma em ambiente úmido protegido dentro da fêmea."
    ),
    (
        "Como são classificados os animais que botam ovos no meio externo, onde o embrião se desenvolve nutrindo-se exclusivamente das reservas de vitelo da gema até a eclosão (como aves e a maioria dos répteis)?",
        [
            "Animais ovíparos.",
            "Animais vivíparos.",
            "Animais placentários.",
            "Animais ovovivíparos.",
            "Animais marsupiais."
        ],
        "A",
        "Ovíparos depositam ovos fora do corpo; a nutrição embrionária depende integralmente do vitelo acumulado no ovo até o nascimento do filhote."
    ),
    (
        "Em serpentes como a cascavel e em certos tubarões, os ovos possuem casca membranosa e vitelo abundante, mas permanecem retidos dentro do trato reprodutor da mãe até a eclosão, nascendo filhotes já ativos sem placenta. Esse padrão é denominado:",
        [
            "Ovoviviparidade (animais ovovivíparos).",
            "Viviparidade verdadeira.",
            "Oviparidade estrita.",
            "Brotamento interno.",
            "Partenogênese induzida."
        ],
        "A",
        "Em ovovivíparos, o embrião nutre-se do vitelo de seu próprio ovo (não da mãe via placenta), mas o ovo fica protegido dentro do corpo materno até o momento da eclosão."
    ),
    (
        "Nos mamíferos placentários (eutérios, como cães, cavalos e seres humanos), o embrião desenvolve-se no interior do útero materno recebendo nutrientes e oxigênio diretamente do sangue da mãe. Essa estratégia reprodutiva é a:",
        [
            "Viviparidade (animais vivíparos).",
            "Oviparidade de desova rápida.",
            "Gemiparidade colonial.",
            "Esporulação intracelular.",
            "Metagênese com estróbilos."
        ],
        "A",
        "Na viviparidade, o feto desenvolve-se dentro do organismo materno com suporte metabólico ativo (placenta e cordão umbilical), conferindo máxima proteção biológica durante o desenvolvimento inicial."
    ),
    (
        "Na evolução das plantas, qual grande novidade anatômica permitiu às gimnospermas (pinheiros) e angiospermas (plantas com flores) reproduzirem-se no ambiente terrestre seco sem depender de água líquida para o gameta masculino nadar?",
        [
            "O surgimento do grão de pólen (e do tubo polínico), que transporta os gametas masculinos pelo ar ou por polinizadores até a parte feminina da planta.",
            "O desenvolvimento de folhas carnudas com reserva de sal marinho.",
            "A capacidade de realizar mitoses contínuas sem duplicar cromossomos.",
            "O desaparecimento das raízes e a absorção de nutrientes pelas flores.",
            "A transformação de células foliares em esporos de bactérias."
        ],
        "A",
        "Briófitas e pteridófitas exigem gotas de água para o anterozoide flagelado nadar. Gimnospermas e angiospermas inventaram o grão de pólen (gametófito masculino protegido) que viaja seco pelo vento ou insetos."
    ),
    (
        "Em uma flor típica de angiosperma, quais são respectivamente os órgãos reprodutores masculinos e femininos especializados?",
        [
            "O Androceu (composto pelos estames e anteras que produzem o pólen) e o Gineceu ou Pistilo (composto por estigma, estilete e ovário contendo os óvulos).",
            "O Cálice de sépalas verdes e a Corola de pétalas coloridas.",
            "O Pedúnculo de sustentação e o Receptáculo floral basal.",
            "As Raízes axiais profundas e o Caule lenhoso aéreo.",
            "Os Vasos de xilema condutor e os Tubos crivados de floema."
        ],
        "A",
        "O androceu é o verticilo masculino (estames com anteras produtoras de grãos de pólen) e o gineceu é o verticilo feminino (carpelo/pistilo com ovário abrigando os óvulos vegetais)."
    ),
    (
        "Por que a 'polinização' NÃO deve ser confundida com a 'fecundação' na reprodução das plantas com flores?",
        [
            "Porque a polinização é apenas o transporte físico do grão de pólen da antera até o estigma da flor, enquanto a fecundação é a união celular posterior do gameta masculino com a oosfera no interior do ovário.",
            "Porque a polinização ocorre apenas em animais e a fecundação ocorre apenas em fungos.",
            "Porque a polinização destrói as sementes e a fecundação cria novas pétalas na flor.",
            "Porque a fecundação é realizada exclusivamente pelo vento e a polinização por microscópios.",
            "Porque ambos os processos ocorrem em espécies de reinos biológicos completamente diferentes."
        ],
        "A",
        "Polinização é a etapa mecânica de transporte do pólen (por vento ou animais). Fecundação ocorre depois, quando o grão de pólen germina emitindo o tubo polínico que fecunda a oosfera dentro do óvulo."
    ),
    (
        "Como são caracterizadas as flores adaptadas à polinização pelo vento (anemofilia), como as do milho, trigo, arroz e capins?",
        [
            "Flores pequenas e discretas, sem pétalas vistosas, sem perfume e sem néctar, mas com grande produção de grãos de pólen secos, leves e abundantes com estigmas plumosos.",
            "Flores gigantescas de cor vermelho-vivo com néctar açucarado abundante.",
            "Flores que abrem apenas à meia-noite com forte cheiro de carne podre.",
            "Flores que produzem frutos carnosos comestíveis antes da fecundação.",
            "Flores carnívoras que capturam gafanhotos para utilizar suas asas como pás de vento."
        ],
        "A",
        "Plantas anemófilas não gastam energia produzindo pétalas chamativas, néctar ou odores; investem massivamente na produção de pólen microscópico leve que flutua nas correntes de ar até estigmas ramificados."
    ),
    (
        "Após o sucesso da fecundação na flor de uma angiosperma, qual é o destino botânico do óvulo fecundado e da parede do ovário hipertrofiado, respectivamente?",
        [
            "O óvulo fecundado transforma-se na semente (abrigando o embrião vegetal) e o ovário hipertrofia-se originando o fruto.",
            "O óvulo vira a raiz da árvore e o ovário transforma-se em uma nova pétala colorida.",
            "O óvulo evapora em forma de gás e o ovário transforma-se em espinho protetor.",
            "Ambas as estruturas transformam-se em folhas verdes com cloroplastos.",
            "O óvulo transforma-se no caule lenhoso e o ovário desaparece sem deixar vestígios."
        ],
        "A",
        "A semente abriga e protege o embrião com suas reservas nutritivas (endosperma), enquanto o fruto envolve a semente e atua na atração de animais dispersores (zoocoria) ou dispersão mecânica."
    )
]

questoes_intermediarias = [
    (
        "As bananas comerciais do grupo Cavendish (banana-nanica e prata) amplamente consumidas no mundo são variedades triploides estéreis (3n) que não produzem sementes férteis, sendo multiplicadas há décadas exclusivamente por propagação vegetativa (mudas clonais de rizomas). Por que essa homogeneidade genética absoluta transforma os bananais comerciais em um ecossistema de altíssima vulnerabilidade biológica a pragas como o fungo do Mal-do-Panamá (Fusarium)?",
        [
            "Porque por serem todos clones com o mesmo patrimônio genético, se uma cepa virulenta de fungo for capaz de superar as defesas de uma planta, ela conseguirá infectar e devastar todas as demais plantas da plantação com a mesma facilidade.",
            "Porque a reprodução assexuada atrai insetos carnívoros que destroem os caules das árvores vizinhas.",
            "Porque plantas triploides perdem a capacidade de realizar fotossíntese quando chove na lavoura.",
            "Porque as mudas de rizoma absorvem excesso de água salgada do subsolo matando as raízes.",
            "Porque o fungo prefere atacar plantas que produzem frutos com sementes grandes e duras."
        ],
        "A",
        "A ausência de variabilidade genética em lavouras clonais elimina a diversidade imunológica; sem indivíduos portadores de alelos resistentes por recombinação meiótica, epidemias fúngicas podem arrasar lavouras inteiras."
    ),
    (
        "O pavão-macho (Pavo cristatus) ostenta uma cauda de penas coloridas de mais de um metro e meio repleta de ocelos brilhantes e realiza elaboradas danças nupciais para as fêmeas. Sob a ótica da Teoria da Seleção Sexual de Darwin e do Princípio do Handicap de Zahavi, como a evolução favoreceu uma estrutura tão pesada e arriscada frente a predadores?",
        [
            "A cauda atua como um sinal honesto de vigor genético e saúde fisiológica superior: apenas machos com excelente carga genética e livres de parasitas conseguem sustentar essa cauda custosa, sendo ativamente escolhidos pelas fêmeas para garantir genes fortes na prole.",
            "A cauda do pavão serve exclusivamente como paraquedas para amortecer saltos de galhos de árvores altas.",
            "A cauda multicolorida assusta tigres e leopardos simulando os olhos de uma serpente gigante aquática.",
            "As penas do pavão absorvem calor solar durante o dia para aquecer os ovos postos pelo macho no ninho.",
            "A cauda é uma anomalia genética recente que provocará a extinção inevitável da espécie nos próximos anos."
        ],
        "A",
        "A seleção sexual por escolha da fêmea premia ornamentos que demonstram vigor: se o macho sobrevive aos predadores carregando uma cauda tão custosa energeticamente, seus genes imunológicos e metabólicos são de elite."
    ),
    (
        "Organismos como a minhoca de terra e o caracol de jardim são hermafroditas (monoicos), possuindo órgãos reprodutores masculinos e femininos funcionais no mesmo indivíduo. No entanto, durante o acasalamento, eles realizam a chamada 'fecundação cruzada recíproca' em vez de simplesmente se autofecundarem. Qual é a vantagem evolutiva dessa estratégia?",
        [
            "Garantir a recombinação de genes de dois indivíduos diferentes, gerando maior variabilidade genética na descendência do que a autofecundação pura proporcionaria.",
            "Permitir que ambos os indivíduos transformem-se em animais com sexos separados no dia seguinte.",
            "Evitar que os animais precisem se alimentar de matéria orgânica durante o período de reprodução.",
            "Impedir que os filhotes nasçam com pele úmida adaptada à respiração cutânea.",
            "Garantir que apenas um dos parceiros sobreviva após o término da cópula física."
        ],
        "A",
        "A fecundação cruzada recíproca permite que ambos os hermafroditas fecundem e sejam fecundados; isso dobra a prole gerada na população sem abrir mão da riqueza de combinações gênicas entre indivíduos distintos."
    ),
    (
        "Considere uma espécie hipotética de inseto que possui número diploide de cromossomos 2n = 8 (logo, o número haploide é n = 4). Desconsiderando a ocorrência de crossing-over e considerando exclusivamente a segregação independente dos cromossomos homólogos na Anáfase I da meiose (fórmula 2^n), quantos tipos geneticamente diferentes de gametas esse inseto é capaz de produzir?",
        [
            "16 tipos diferentes de gametas (calculado por 2⁴ = 2 × 2 × 2 × 2 = 16).",
            "8 tipos diferentes de gametas.",
            "4 tipos diferentes de gametas.",
            "64 tipos diferentes de gametas.",
            "2 tipos diferentes de gametas."
        ],
        "A",
        "Pela segregação independente, o número de combinações de gametas é dado por 2^n, onde n é o número haploide. Com 2n = 8, temos n = 4; logo, 2⁴ = 16 combinações possíveis de gametas por indivíduo."
    ),
    (
        "Durante a Prófase I da meiose, na subfase do paquíteno, ocorre o pareamento íntimo dos cromossomos homólogos e a formação de quiasmas, onde pedaços de cromátides não irmãs quebram-se e são religados reciprocamente. Esse evento citogenético crucial é denominado:",
        [
            "Permutação ou Crossing-Over.",
            "Citocinese centrípeta.",
            "Duplicação semiconservativa.",
            "Bipartição mitótica de centrômeros.",
            "Desnaturação proteica térmica."
        ],
        "A",
        "O crossing-over quebra a ligação de genes no mesmo cromossomo (linkage), trocando alelos entre cromátides maternas e paternas e gerando novas combinações gênicas inexistentes nos genitores."
    ),
    (
        "A polinização mediada por morcegos (quiropterofilia) é comum em espécies de cactos e árvores do cerrado e da caatinga (como o mandacaru e a paineira). Quais características florais constituem uma 'síndrome de polinização' típica adaptada aos hábitos desses mamíferos voadores?",
        [
            "Flores com antese noturna (abrem ao anoitecer), pétalas de cores claras ou esbranquiçadas, corola resistente em forma de sino, forte odor característico (almiscarado ou fermentado) e farta oferta de néctar viscoso.",
            "Flores minúsculas azuis sem odor que abrem exclusivamente ao meio-dia sob sol pleno.",
            "Flores sem néctar com pétalas espinhosas que capturam morcegos para digestão carnívora.",
            "Flores fechadas hermeticamente que liberam grãos de pólen em explosões de fumaça seca.",
            "Flores avermelhadas finas em forma de agulha sem nenhum tipo de aroma perceptível."
        ],
        "A",
        "Morcegos têm hábitos noturnos e olfato apurado; flores quiropterófilas abrem à noite, destacam-se no escuro com tons claros, emitem odores fortes e oferecem néctar copioso para saciar o apetite do polinizador."
    ),
    (
        "O 'ovo amniótico com casca', surgido nos ancestrais dos répteis e preservado nas aves e mamíferos monotremados, possui quatro membranas ou anexos embrionários especializados: âmnio, córion, alantoide e saco vitelínico. Qual é a função primordial do âmnio preenchido pelo líquido amniótico?",
        [
            "Criar uma bolsa de fluido hidrostático ('aquário particular') que protege o embrião contra choques mecânicos e impede sua dessecação fatal pelo ar seco terrestre.",
            "Absorver gás nitrogênio da atmosfera para produzir proteínas musculares no ovo.",
            "Armazenar todo o cálcio da casca para expulsar os dejetos fecais para fora do ninho.",
            "Aquecer o ovo através de reações nucleares de fissão atômica no vitelo.",
            "Transformar a gema do ovo em mel comestível para os pais alimentarem os filhotes."
        ],
        "A",
        "O âmnio encerra a cavidade amniótica cheia de líquido, permitindo que o embrião vertebrado se desenvolva suspenso em meio aquoso mesmo no topo de uma árvore ou no deserto árido."
    ),
    (
        "No ciclo reprodutivo com alternância de gerações (metagênese) de samambaias e pteridófitas, o que representa a planta verde com frondes recortadas que observamos comumente nos vasos suspensos e o que são os pontinhos escuros (soros) na face inferior de suas folhas?",
        [
            "A planta visível é o Esporófito diploide (2n) dominante, e os soros são agrupamentos de esporângios onde células sofrem meiose para produzir esporos haploides (n).",
            "A planta visível é o Gametófito haploide (n) e os soros são frutos carnudos que guardam sementes.",
            "A planta é uma colônia de bactérias verdes e os soros são ovos de borboletas parasitas.",
            "A planta é um líquen marinho e os soros são estruturas de respiração aeróbica subaquática.",
            "A planta é um fungo filamentoso e os soros são gotas de resina adesiva para capturar pólen."
        ],
        "A",
        "Em pteridófitas, o esporófito (2n) é a fase duradoura e vascular; nos soros, esporângios produzem esporos (n) por meiose; ao caírem em solo úmido, os esporos germinam originando o pequeno prótalo gametofítico."
    ),
    (
        "O aguapé (Eichhornia crassipes) é uma macrófita aquática nativa da América do Sul que coloniza represas e rios lentos. Em ambientes favoráveis com alto teor de nutrientes, ela se multiplica por estolões horizontais emitindo novas rosetas clonais a cada poucos dias (reprodução assexuada rápida); contudo, quando a represa seca ou sofre estiagem severa, as plantas produzem flores azuis vistosas que realizam polinização cruzada e formam sementes dormentes (reprodução sexuada). Essa estratégia mista confere à espécie:",
        [
            "Capacidade de expansão numérica exponencial imediata por clonagem na bonança e garantia de sobrevivência e recombinação genética por sementes resistentes na adversidade.",
            "Impossibilidade definitiva de colonizar novos reservatórios fora de sua bacia de origem.",
            "Perda total de folhas e morte de toda a população a cada ciclo de primavera.",
            "Dependência estrita de pescadores para quebrar suas raízes com remos de madeira.",
            "Transformação de suas raízes em peixes herbívoros durante a estação chuvosa."
        ],
        "A",
        "Muitas plantas e invertebrados utilizam reprodução assexuada para explorar nichos abundantes rapidamente e acionam a reprodução sexuada sob estresse ambiental, gerando sementes com variabilidade genética."
    ),
    (
        "Em certas espécies de répteis, como jacarés e muitas tartarugas marinhas, a determinação do sexo dos embriões no ninho não depende de cromossomos sexuais (como X e Y), mas sim da 'Temperatura de Incubação dos Ovos' (TSD - Temperature-dependent Sex Determination). Qual é a consequência ecológica direta do aquecimento global sobre as populações dessas espécies?",
        [
            "A alteração nas temperaturas médias das praias e ninhos pode distorcer criticamente a razão sexual da população, provocando o nascimento desproporcional de filhotes de um único sexo (como feminilização quase total das ninhadas de tartarugas), ameaçando a reprodução futura da espécie.",
            "Os ovos de tartaruga transformam-se em ovos de serpentes venenosas devido ao calor da areia.",
            "Os embriões passam a desenvolver asas para voar para o oceano assim que quebram a casca.",
            "A temperatura elevada impede a respiração branquial dos répteis recém-nascidos no ninho.",
            "Todas as tartarugas adultas abandonam a reprodução e passam a clonar-se por bipartição celular."
        ],
        "A",
        "Temperaturas mais quentes nos ninhos de tartarugas marinhas produzem fêmeas; o aumento continuado das temperaturas oceânicas e costeiras está gerando praias com até 99% de filhotes fêmeas, colapsando a dinâmica populacional."
    ),
    (
        "As orquídeas do gênero Ophrys realizam uma das estratégias de polinização mais espetaculares da natureza, denominada 'Pseudocópula': suas flores mimetizam com precisão a forma, cores, pilosidade e até o feromônio sexual exalado pelas fêmeas de determinadas espécies de vespas ou abelhas solitárias. O macho, atraído pelo engano:",
        [
            "Tenta copular com a pétala modificada (labelo) e, durante os movimentos repetidos, os grãos de pólen aglutinados (polínias) colam-se no seu corpo, sendo transportados para outra flor quando ele for enganado novamente.",
            "Devora toda a flor obtendo grandes quantidades de proteínas vegetais para o ninho.",
            "Deposita seus próprios ovos dentro do estigma floral para que a planta alimente as larvas.",
            "Constrói seu favo de mel dentro da corola perfumada da orquídea.",
            "Morre envenenado por toxinas paralisantes que a planta utiliza como adubo orgânico."
        ],
        "A",
        "A flor explora o impulso sexual do macho sem fornecer néctar (engano sexual); o macho tenta copular com o labelo mimético e sai carregando as polínias nas costas, promovendo a polinização cruzada com alta especificidade."
    ),
    (
        "Qual é a diferença fundamental entre as estratégias de sobrevivência e investimento parental denominadas 'Estratégia r' e 'Estratégia K' no reino animal?",
        [
            "Espécies estrategistas r produzem centenas ou milhares de descendentes com investimento e cuidado parental quase nulo (como sapos e moscas), enquanto espécies estrategistas K produzem poucos filhotes por vez e investem pesado tempo e cuidado parental na sua sobrevivência (como primatas, elefantes e baleias).",
            "Espécies r realizam reprodução assexuada e espécies K realizam apenas partenogênese em cativeiro.",
            "Espécies r habitam exclusivamente o fundo dos mares e espécies K vivem apenas no topo de vulcões.",
            "Espécies K põem ovos sem gema e espécies r alimentam seus filhotes com leite materno por dez anos.",
            "Espécies r são carnívoras e espécies K são exclusivamente plantas produtoras de pólen."
        ],
        "A",
        "Estrategistas r priorizam taxa de crescimento populacional rápido (alta fecundidade, ovos pequenos, sem cuidado); estrategistas K priorizam capacidade de suporte (poucos filhotes, gestação longa, alto investimento parental)."
    ),
    (
        "Nas plantas angiospermas, o processo de fertilização é duplo e exclusivo no reino vegetal, sendo denominado 'Dupla Fecundação'. O tubo polínico introduz dois núcleos espermáticos (gametas masculinos) no saco embrionário; o primeiro núcleo espermático funde-se com a oosfera originando o zigoto (2n). O que ocorre com o segundo núcleo espermático?",
        [
            "Funde-se com os dois núcleos polares centrais do saco embrionário, originando um tecido triploide nutritivo de reserva chamado 'Endosperma' (ou albúmen, 3n), que nutrirá o embrião durante a germinação da semente.",
            "Funde-se com a parede do ovário para formar a casca dura da fruta seca.",
            "É eliminado para fora da flor em forma de néctar açucarado para as abelhas.",
            "Transforma-se na raiz embrionária com quatro conjuntos completos de cromossomos.",
            "Desintegra-se instantaneamente liberando gás oxigênio puro no estilete."
        ],
        "A",
        "Na dupla fecundação: Núcleo espermático 1 (n) + oosfera (n) -> zigoto (2n); Núcleo espermático 2 (n) + 2 núcleos polares (n+n) -> endosperma secundário (3n), tecido triploide de altíssimo teor nutritivo para a semente."
    ),
    (
        "A dispersão de sementes é uma etapa ecológica crítica para a sobrevivência e colonização vegetal. Como é denominada a dispersão realizada por animais que ingerem frutos carnosos e defecam as sementes intactas longe da planta-mãe (como ocorre entre tucanos, morcegos frugívoros e sementes de figueiras e jabuticabeiras)?",
        [
            "Endozoocoria (uma modalidade de zoocoria).",
            "Anemocoria (dispersão pelo vento).",
            "Hidrocoria (dispersão pelas correntes marítimas).",
            "Autocoria (dispersão por explosão do fruto).",
            "Barocoria (queda livre pura por gravidade)."
        ],
        "A",
        "Na endozoocoria, os frutos atraem vertebrados com polpa nutritiva; as sementes resistem à digestão ácida gástrica e são depositadas com fezes (adubo natural) a grandes distâncias, evitando a competição com a planta-mãe."
    ),
    (
        "Em espécies vegetais como a cana-de-açúcar, a mandioca e a batata-doce, agricultores utilizam há séculos técnicas agronômicas de propagação clonal por pedaços de caules cortados com gemas ativas enterrados no solo fértil. Esse método artificial de propagação assexuada é chamado de:",
        [
            "Estaquia.",
            "Polinização manual cruzada.",
            "Enxertia por borbulha de gema.",
            "Cultura de anteras meióticas.",
            "Hibridização sexuada orientada."
        ],
        "A",
        "A estaquia utiliza estacas caulinares que formam raízes adventícias sob ação de fitormônios (auxinas), produzindo clones adultos com rapidez e garantindo as mesmas qualidades da planta matriz."
    ),
    (
        "O que ocorre quando uma população selvagem de animais com reprodução sexuada (como o mico-leão-dourado ou a ararinha-azul) é reduzida a um número minúsculo de indivíduos isolados em um fragmento de floresta, forçando cruzamentos frequentes entre parentes próximos (Endogamia)?",
        [
            "Ocorre a chamada 'Depressão por Endogamia': alelos recessivos deletérios e mutações prejudiciais manifestam-se em homozigose com alta frequência, provocando anomalias congênitas, redução na fertilidade e enfraquecimento imunológico da população.",
            "A população ganha imunidade instantânea contra todas as doenças da floresta.",
            "Os filhotes nascem com o dobro de cromossomos transformando-se em uma nova espécie gigante.",
            "A espécie perde a dependência de alimento passando a realizar fotossíntese.",
            "Os cruzamentos consanguíneos aumentam a variabilidade genética da espécie em mil por cento."
        ],
        "A",
        "A endogamia aproxima alelos recessivos deletérios raros; sem cruzamentos com linhagens distintas, a homozigose de genes defeituosos dispara, reduzindo a viabilidade dos filhotes (vórtice de extinção)."
    ),
    (
        "Por que as árvores conhecidas como 'Ginkgo biloba' e a araucária ou pinheiro-do-paraná (Araucaria angustifolia) são classificadas botanicamente como plantas 'dioicas'?",
        [
            "Porque os sexos são separados em indivíduos diferentes: existem árvores masculinas (que produzem apenas estruturas reprodutivas masculinas) e árvores femininas (que produzem exclusivamente estruturas femininas com óvulos e sementes).",
            "Porque produzem flores hermafroditas perfeitas com estames e pistilos no mesmo botão floral.",
            "Porque realizam duas fecundações por dia ao amanhecer e ao entardecer.",
            "Porque possuem duas raízes principais que absorvem água de lençóis freáticos opostos.",
            "Porque perdem todas as suas folhas duas vezes por ano durante o verão e o outono."
        ],
        "A",
        "Plantas dioicas possuem indivíduos unissexuados (macho ou fêmea); uma árvore fêmea de araucária só produz pinhões (sementes) se houver um pinheiro-macho nas proximidades liberando pólen no ar."
    ),
    (
        "Em artrópodes como o louva-a-deus e certas aranhas tecedoras de teia, a fêmea frequentemente ataca e devora o macho durante ou logo após a cópula (canibalismo sexual). Sob a perspectiva da ecologia comportamental e do investimento reprodutivo, como esse comportamento pode ser adaptativamente favorável para a própria prole do macho devorado?",
        [
            "A biomassa corporal do macho fornece nutrientes proteicos preciosos para a fêmea produzir ovos maiores, mais numerosos e mais bem nutridos com vitelo abundante, aumentando a sobrevivência dos filhotes que carregam metade dos genes daquele macho.",
            "A morte do macho impede que ele transmita doenças genéticas recessivas para os filhotes no ninho.",
            "O canibalismo é um erro acidental de visão da fêmea que confunde o macho com uma folha seca.",
            "O macho devorado ressuscita dias depois sob a forma de larva aquática predadora.",
            "A fêmea come o macho para absorver suas asas e aprender a voar em altitudes elevadas."
        ],
        "A",
        "O macho fornece seu esperma e seu próprio corpo como aporte nutricional; em ambientes com escassez de presas, essa biomassa investida na mãe assegura a viabilidade da postura que carrega os genes do macho."
    ),
    (
        "Qual é a função adaptativa dos espinhos curvos ou substâncias pegajosas presentes na casca de certos frutos e sementes (como o carrapicho e o picão) que grudam nos pelos de mamíferos e roupas de pedestres?",
        [
            "Promover a dispersão mecânica por animais (epizoocoria), transportando as sementes para longe da planta-mãe aderidas na pelagem de hospedeiros que transitam pela vegetação.",
            "Injetar veneno letal na pele dos mamíferos para adubar o solo com carcaças em decomposição.",
            "Absorver água líquida do suor dos animais para hidratar o embrião dentro do fruto.",
            "Impedir que a planta seja vista por pássaros predadores de sementes no inverno.",
            "Atrair raios de tempestades elétricas para quebrar a casca dura da semente."
        ],
        "A",
        "A epizoocoria utiliza ganchos, pelos ou mucilagens que fixam o fruto no corpo do animal passante; o animal caminha longas distâncias e depois remove ou coça o carrapicho, dispersando a semente com sucesso."
    ),
    (
        "A técnica da 'cultura de tecidos vegetais in vitro' (micropropagação) permite aos laboratórios de biotecnologia produzir milhares de mudas florestais idênticas a partir de um pequeno fragmento de meristema foliar cultivado em tubos de ensaio esterilizados com nutrientes e hormônios. Essa tecnologia moderna é uma aplicação industrial avançada de qual princípio biológico natural?",
        [
            "Da reprodução assexuada vegetal por totipotência celular, na qual células somáticas vegetais retêm a capacidade genética de se desdiferenciar e regenerar um organismo inteiro por sucessivas mitoses.",
            "Da fecundação in vitro de gametas de animais marinhos congelados em nitrogênio líquido.",
            "Da partenogênese induzida por ondas sonoras de alta frequência emitida por lasers.",
            "Da quebra mecânica de sementes fósseis de plantas pré-históricas soterradas em geleiras.",
            "Da atração eletromagnética de pólen disperso na poeira de laboratórios de química."
        ],
        "A",
        "A totipotência celular vegetal permite que células meristemáticas somáticas regulem seus genes e formem tecidos, raízes e caules completos, operando como clonagem assexuada em larga escala."
    )
]

questoes_dificeis = [
    (
        "Em genética de populações evolutiva, o biólogo evolucionista John Maynard Smith formulou o paradoxo conhecido como o 'Custo Duplo do Sexo' (Two-Fold Cost of Sex / Custo do Macho). Considere duas populações hipotéticas de mesma espécie que coexistem em um mesmo hábitat estável com capacidade de suporte de recursos abundante:\n- Linhagem A (Reprodução Assexuada / Partenogenética): todas as fêmeas geram exclusivamente filhotes fêmeas partenogenéticas que produzem ovos férteis (taxa reprodutiva de 2 filhotes fêmeas por mãe a cada geração);\n- Linhagem B (Reprodução Sexuada Clássica com razão sexual de 1:1): cada fêmea gera em média 2 filhotes (1 macho e 1 fêmea).\nSe ambas as linhagens iniciarem com 10 fêmeas reprodutoras na Geração 0 (G0) e mantiverem essas taxas fixas ao longo de 4 gerações (G4), qual será o número de fêmeas reprodutoras em cada linhagem ao final da quarta geração e qual dilema evolutivo esse cálculo impõe sobre a prevalência da reprodução sexuada na natureza?",
        [
            "Ao final de G4, a linhagem assexuada terá 160 fêmeas reprodutoras contra apenas 10 fêmeas na linhagem sexuada (crescimento exponencial com base 2 versus estagnação numérica de fêmeas geradoras); esse 'custo do macho' demonstra que a reprodução sexuada deve fornecer vantagens adaptativas imediatas gigantescas (como a recombinação para vencer parasitas da Rainha Vermelha) para compensar sua severa desvantagem numérica intrínseca.",
            "Ao final de G4, a linhagem sexuada terá 10.000 fêmeas e a assexuada zero fêmeas porque clones não sobrevivem.",
            "Ambas as linhagens apresentarão rigorosamente o mesmo número de 40 fêmeas geradoras.",
            "A linhagem assexuada entra em colapso na segunda geração devido à falta de machos para caçar alimento.",
            "O custo do macho é uma ilusão matemática porque machos em reprodução sexuada também botam ovos férteis."
        ],
        "A",
        "Cálculo da dinâmica populacional de fêmeas geradoras por geração: Linhagem Assexuada (cada fêmea gera 2 fêmeas): G0 = 10; G1 = 20; G2 = 40; G3 = 80; G4 = 160 fêmeas reprodutoras. Linhagem Sexuada (cada fêmea gera 1 fêmea e 1 macho): G0 = 10; G1 = 10 fêmeas (+10 machos); G2 = 10 fêmeas; G3 = 10 fêmeas; G4 = 10 fêmeas reprodutoras.",
        "Fundamentação teórica do Custo Duplo do Sexo: Em termos numéricos brutos, machos não gestam nem produzem ovos diretamente, gerando uma ineficiência de 50% na taxa intrínseca de crescimento populacional feminino. Para que o sexo tenha prevalecido em mais de 99% dos eucariotos multicelulares, a diversidade genética proporcionada pela meiose e fecundação precisa conferir vantagens seletivas massivas na corrida armamentista contra parasitas e patógenos coevolutivos."
    ),
    (
        "A 'Hipótese da Rainha Vermelha' (Red Queen Hypothesis), proposta pelo biólogo evolucionista Leigh Van Valen a partir da clássica personagem de Lewis Carroll em 'Alice Através do Espelho' ('aqui é preciso correr o mais rápido possível apenas para permanecer no mesmo lugar'), é uma das teorias mais aceitas para explicar a persistência da reprodução sexuada na Terra. Sob a ótica dessa hipótese ecológica e evolutiva, assinale a afirmativa que expressa a dinâmica central da interação entre hospedeiros e parasitas patogênicos:",
        [
            "Patógenos e parasitas (vírus, bactérias e vermes) possuem ciclos reprodutivos ultrarrápidos e sofrem mutações constantes para quebrar as defesas do hospedeiro; a reprodução sexuada atua embaralhando continuamente os alelos do sistema imunológico a cada geração, criando combinações genéticas inéditas que impedem os parasitas de adaptarem-se e exterminarem a população hospedeira.",
            "A hipótese afirma que os animais carnívoros desenvolvem pelagem vermelha para se camuflar no fogo das florestas.",
            "A hipótese sustenta que a reprodução sexuada foi inventada por rainhas de formigas para escravizar operárias.",
            "A teoria comprova que parasitas extinguem todas as espécies com reprodução sexuada favorecendo as bactérias.",
            "A hipótese demonstra que os organismos vivos evoluem em direção a um estado estático de mutação zero."
        ],
        "A",
        "Corrida armamentista coevolutiva contínua: Bactérias e parasitas microscópicos reproduzem-se aos milhões em poucas horas, quebrando rapidamente qualquer 'fechadura' bioquímica fixa de uma população clonal uniforme.",
        "O papel do sexo como embaralhador imunológico: Ao recombinar alelos maternos e paternos na meiose e fecundação, a prole sexuada apresenta uma nova 'fechadura molecular' (complexo principal de histocompatibilidade - MHC); os parasitas precisam reiniciar sua adaptação, forçando hospedeiros e patógenos a 'correrem juntos' sem que nenhum lado destrua o outro permanentemente."
    ),
    (
        "Nas abelhas eussociais (como a abelha-do-mel Apis mellifera), a reprodução segue o sistema genético de determinação sexual denominado 'Haplodiploidia':\n- As fêmeas (rainha fértil e milhares de operárias estéreis) desenvolvem-se a partir de óvulos fecundados por espermatozoides, sendo organismos diploides normais (2n);\n- Os machos (zangões) desenvolvem-se por partenogênese a partir de óvulos não fecundados, sendo organismos haploides (n) que produzem espermatozoides exclusivamente por mitose (sem meiose, sendo todos os seus espermatozoides geneticamente idênticos).\nConsiderando uma rainha fecundada por um único zangão, qual é o 'Coeficiente de Parentesco Genético' (r) compartilhado entre duas operárias irmãs filhas desse mesmo casal e como esse valor matemático explica a evolução do altruísmo operário pela Regra de Hamilton (Seleção de Parentesco / Kin Selection)?",
        [
            "O parentesco genético entre irmãs operárias é de r = 0,75 (75%), valor superior ao parentesco que elas teriam com seus próprios filhos (r = 0,50 ou 50%); portanto, do ponto de vista da transmissão de genes, é evolutivamente mais vantajoso para a operária abrir mão de reproduzir diretamente para ajudar a criar suas irmãs na colmeia.",
            "O parentesco genético entre operárias irmãs é de r = 0,10 sendo indiferente para a evolução da colmeia.",
            "O parentesco genético entre operárias e a rainha é de cem por cento porque operárias são clones da mãe.",
            "O parentesco genético é de zero por cento porque machos haploides não possuem DNA cromossômico.",
            "As operárias ajudam a rainha exclusivamente por hipnose hormonal sem nenhuma base matemática genética."
        ],
        "A",
        "Cálculo citogenético do parentesco em haplodiploides: O zangão pai é haploide (n); logo, ele transmite 100% de seus genes idênticos a todas as suas filhas (peso de 0,50 do patrimônio paterno). A rainha mãe (2n) transmite 50% de seus genes (recombinados por meiose) a cada filha (peso de 0,50 × 0,50 = 0,25). Parentesco total entre irmãs: r = 0,50 (do pai) + 0,25 (da mãe) = 0,75 = 75% de genes compartilhados em média.",
        "Aplicação da Teoria da Seleção de Parentesco de W. D. Hamilton: Em espécies diploides comuns, pais e filhos compartilham 50% de genes (r = 0,50) e irmãos compartilham 50% (r = 0,50). Na haplodiploidia das abelhas, as operárias compartilham extraordinários 75% com suas irmãs; cuidar das irmãs propaga mais cópias de seus próprios genes do que ter filhotes próprios (r = 0,50), fornecendo a fundamentação matemática irrefutável para a evolução da eussocialidade e do altruísmo operário estéril."
    ),
    (
        "A excreção nitrogenada e a fisiologia osmótica no desenvolvimento embrionário dos vertebrados terrestres sofreram transformações bioquímicas radicais com o surgimento do ovo amniótico. Enquanto embriões de peixes e anfíbios eliminam amônia diretamente na água envolvente, embriões de répteis e aves desenvolvem-se encerrados hermeticamente dentro de ovos com casca calcária porosa. Como esses embriões lidam com a toxicidade dos dejetos nitrogenados de seu metabolismo celular sem se autoenvenenarem no interior do ovo?",
        [
            "Eles convertem os resíduos de aminoácidos em ácido úrico, um composto insolúvel e de baixíssima toxicidade osmótica, que precipita em cristais inofensivos e é armazenado com segurança no anexo embrionário denominado alantoide até o momento da eclosão.",
            "Eles expelem amônia líquida pelos micropóros da casca do ovo evaporando-a diretamente no ar quente do ninho.",
            "Eles interrompem completamente a síntese de proteínas durante toda a vida embrionária para não produzir resíduos.",
            "Eles transformam o nitrogênio metabólico em gás hélio comprimido que infla a gema do ovo.",
            "O embrião deposita seus dejetos no sangue da mãe através de uma placenta invisível que atravessa a casca."
        ],
        "A",
        "Bioquímica comparada da excreção embrionária: A amônia é altamente solúvel e tóxica, requerendo grande diluição em água líquida aberta (inviável em ovo fechado). A ureia também é solúvel e aumentaria a pressão osmótica interna a níveis letais.",
        "Uricotelismo e papel fisiológico do alantoide: Répteis e aves sintetizam ácido úrico, que precipita em estado sólido sem consumir água livre do embrião; esses cristais de uratos são retidos no interior da vesícula do alantoide (que funciona simultaneamente como pulmão e bexiga de lixo metabólico), viabilizando o desenvolvimento embrionário em ambiente terrestre seco."
    ),
    (
        "Em famílias vegetais como as solanáceas (tomate, berinjela, pimentão e jurubeba), as flores apresentam um mecanismo especializado de apresentação de pólen denominado 'Polinização por Vibração' (Buzz Pollination). As anteras dessas flores são 'poricidas' (abrem-se apenas por pequenos poros apicais, mantendo o pólen hermeticamente fechado). Como determinadas abelhas nativas (como as mamangavas do gênero Bombus e abelhas do gênero Xylocopa) conseguem extrair esse pólen e qual é a vantagem evolutiva dessa especialização para a planta?",
        [
            "As abelhas agarram as anteras com as mandíbulas e desacoplam suas asas, contraindo violentamente os músculos de voo do tórax para produzir uma vibração acústica de cerca de 400 Hz que faz o pólen saltar pelos poros como um jato; a vantagem para a planta é impedir o roubo inútil de pólen por insetos ineficientes (como abelhas-do-mel comuns), garantindo que apenas polinizadores especializados e robustos realizem o transporte efetivo.",
            "As abelhas injetam veneno ácido nas anteras para dissolver a casca de celulose e sugar o pólen líquido.",
            "As flores explodem espontaneamente liberando pólen quando a temperatura da abelha atinge cinquenta graus.",
            "A vibração das abelhas serve para quebrar os estames com marteladas mecânicas das patas traseiras.",
            "O pólen é atraído pelo campo eletromagnético produzido pelos olhos compostos das borboletas noturnas."
        ],
        "A",
        "Mecânica biofísica da polinização por vibração: As anteras poricidas não liberam grãos de pólen por simples toque ou vento; é indispensável uma frequência ressonante de vibração mecânica gerada pela musculatura torácica indireta de voo (Buzzing).",
        "Coevolução e barreira contra pilhagem: A planta economiza pólen evitando que pilhadores sem capacidade vibratória (como Apis mellifera) raspem suas anteras sem fecundar o estigma; apenas abelhas corpulentas (Bombus, Centris, Meliponas) conseguem a ressonância exata, garantindo alta fidelidade e eficiência na polinização cruzada."
    ),
    (
        "Muitas espécies de plantas angiospermas hermafroditas (cujas flores contêm estames e pistilos no mesmo botão) desenvolveram sistemas bioquímicos e moleculares de 'Auto-Incompatibilidade' (SI - Self-Incompatibility) controlados por um complexo gênico multialélico denominado 'Locus S' (com alelos S₁, S₂, S₃, etc.). No sistema de Auto-Incompatibilidade Gametofítica, qual é a resposta celular do pistilo quando um grão de pólen contendo o alelo S₁ cai sobre o estigma de uma flor cujo tecido pistilar diploide possui genótipo S₁S₂?",
        [
            "O estilete reconhece o alelo compartilhado (S₁) e ativa enzimas ribonucleases (S-RNases) que degradam o RNA ribossômico do tubo polínico invasor, paralisando seu crescimento antes que ele alcance o ovário e impedindo terminantemente a autofecundação.",
            "O estigma explode liberando toxinas ácidas que matam a abelha que pousou na flor.",
            "O grão de pólen transforma-se imediatamente em uma semente triploide fertilizada sem precisar do óvulo.",
            "O pistilo fecha suas pétalas e transforma-se em um caule lenhoso estéril permanente.",
            "A planta divide seus cromossomos pela metade e passa a reproduzir-se exclusivamente por partenogênese."
        ],
        "A",
        "Genética molecular da Auto-Incompatibilidade Gametofítica: O fenótipo do grão de pólen é determinado pelo seu próprio genótipo haploide (n). Se o alelo presente no pólen (ex: S₁) for idêntico a qualquer um dos alelos expressos pelas células diploides do estilete da planta receptora (S₁S₂), o pólen é reconhecido como 'próprio' (Self).",
        "Mecanismo de rejeição e promoção do cruzamento: O tecido do estilete secreta ribonucleases específicas que penetram no citoplasma do tubo polínico e clivam seu rRNA, cessando a síntese proteica e abortando o crescimento polínico; isso impede a endogamia e força a planta a aceitar apenas pólen cruzado de indivíduos com genótipos S distintos (ex: S₃ ou S₄), garantindo alta heterozigose na população."
    ),
    (
        "A transição evolutiva do reino vegetal das briófitas primitivas (musgos) para as traqueófitas superiores e finalmente para as espermatófitas e angiospermas é marcada por um padrão filogenético clássico e inequívoco de transformação no ciclo de alternância de gerações (metagênese haplodiplobionte). Assinale a alternativa que descreve com precisão científica a direção evolutiva desse ciclo de vida vegetal:",
        [
            "Redução morfológica e temporal progressiva da fase gametofítica haploide (n) — que era a planta verde dominante e perene nas briófitas — até tornar-se um parasita microscópico de poucas células dependente do esporófito nas angiospermas (o saco embrionário e o grão de pólen), acompanhada pela hipertrofia e dominância absoluta da fase esporofítica diploide (2n) vascularizada e independente da água para fertilização.",
            "Hipertrofia contínua do gametófito que transformou-se no tronco das árvores de florestas modernas.",
            "Desaparecimento total da meiose sendo substituída pela fusão de cloroplastos mitocondriais.",
            "Retorno à dependência de oceanos salgados para a dispersão de sementes carnosas.",
            "Eliminação definitiva dos esporos e substituição direta de gametas por folhas de eucalipto."
        ],
        "A",
        "Tendência macroevolutiva da botânica: Nas briófitas ancestrais, o gametófito (n) é a planta verde fotossintetizante visível e o esporófito (2n) é uma haste efêmera parasita. Em samambaias, o esporófito (2n) assume a dominância vascular, mas o gametófito (prótalo) ainda é livre e vulnerável à seca.",
        "A consagração das angiospermas: Em plantas com sementes, o gametófito masculino reduz-se a apenas 3 células (grão de pólen) e o feminino a 7 células (saco embrionário com 8 núcleos), ambos abrigados e nutridos inteiramente dentro dos tecidos protetores do gigantesco esporófito diploide (a árvore), libertando a reprodução vegetal da dependência de água livre."
    ),
    (
        "Em teleósteos marinhos (peixes ósseos de recifes de corais), o hermafroditismo sequencial é uma estratégia reprodutiva amplamente selecionada. Na espécie Thalassoma bifasciatum (bodião-azul), ocorre 'Protoginia' (o indivíduo inicia a vida reprodutiva como fêmea funcional e, ao atingir tamanho corporal grande e status social dominante, transforma-se em macho territorial). Já no peixe-palhaço (Amphiprion ocellaris), ocorre 'Protandria' (todos nascem machos e apenas o maior indivíduo dominante da anêmona vira a fêmea reprodutora). De acordo com a Teoria do Tamanho Vantajoso (Size-Advantage Model de Michael Ghiselin), o que governa a seleção da protoginia versus protandria?",
        [
            "A protoginia é favorecida quando machos grandes e fortes conseguem monopolizar haréns e territórios disputados (onde um macho grande fecunda centenas de fêmeas superando a fecundidade de fêmeas pequenas); a protandria é favorecida quando a fecundidade da fêmea depende criticamente do volume corporal para produzir milhões de ovos com vitelo, enquanto machos pequenos já produzem esperma suficiente para fertilizar a postura.",
            "A protoginia é causada exclusivamente pela poluição de plástico no fundo dos mares tropicais.",
            "A protandria é um defeito genético letal que elimina todos os machos após a primeira desova.",
            "Ambas as estratégias decorrem da temperatura da água que derrete as gônadas dos peixes no inverno.",
            "O modelo de Ghiselin dita que peixes maiores mudam de sexo para conseguir nadar mais rápido contra a maré."
        ],
        "A",
        "Fundamentos bioenergéticos do modelo de Ghiselin: A produção de espermatozoides é metabolicamente barata (milhões de células microscópicas), enquanto a produção de óvulos com vitelo é extremamente custosa e limitada pelo espaço físico da cavidade celômica da fêmea.",
        "Seleção da trajetória sexual: Na protandria (peixe-palhaço), fêmeas maiores botam muito mais ovos; logo, crescer antes de virar fêmea maximiza a prole do casal. Na protoginia (bodião), machos grandes defendem haréns por combate físico agressivo; ser macho quando pequeno resultaria em zero cópulas contra machos territoriais, compensando ser fêmea enquanto jovem e virar macho alfa somente quando grande e invencível."
    ),
    (
        "No mecanismo de fecundação de animais marinhos e mamíferos, a entrada de mais de um espermatozoide no interior do óvulo (Poliespermia) é geneticamente letal para o embrião, pois gera um zigoto triploide ou aneuploide com múltiplos centrossomos, culminando em clivagens anormais e morte celular precoce. Para impedir essa catástrofe genética, o ovócito ativado aciona dois bloqueios em série temporal sucessiva:\n1. Bloqueio Rápido à Poliespermia (Fast Block);\n2. Bloqueio Lento à Poliespermia (Slow Block ou Reação Cortical).\nAssinale a afirmativa que descreve corretamente a biofísica e bioquímica desses dois mecanismos complementares de proteção celular:",
        [
            "O bloqueio rápido é elétrico (ocorre em menos de 1 segundo através de um influxo maciço de íons de sódio que despolariza a membrana plasmática do óvulo de -70 mV para +20 mV, repelindo outros espermatozoides); o bloqueio lento é bioquímico e estrutural (iniciado por onda de cálcio intracelular que provoca a exocitose dos grânulos corticais, cujas enzimas alteram a zona pelúcida/envelope vitelínico e formam a barreira mecânica permanente da membrana de fecundação).",
            "O bloqueio rápido é uma barreira mecânica de cartilagem e o bloqueio lento é a emissão de ondas de rádio audíveis.",
            "O bloqueio rápido absorve todos os espermatozoides para dentro da mitocôndria e o lento dissolve a casca do ovo.",
            "O bloqueio rápido destrói o núcleo feminino e o bloqueio lento duplica os cromossomos masculinos.",
            "Ambos os bloqueios consistem no congelamento térmico instantâneo da água citoplasmática do zigoto."
        ],
        "A",
        "Eletrofisiologia e biologia celular da fecundação: A fusão do primeiro espermatozoide abre canais de Na+; a despolarização elétrica da membrana (Fast block) impede a fusão eletrostática de outros espermatozoides nos primeiros segundos.",
        "A Reação Cortical permanente (Slow block): Ondas de Ca2+ liberadas pelo retículo endoplasmático fazem vesículas corticais fundirem-se com a membrana; enzimas proteases e mucopolissacarídeos clivam receptores de esperma (como as proteínas ZP3) e atraem água por osmose, expandindo e endurecendo a membrana de fertilização, assegurando rigorosa monospermia e normalidade cariotípica."
    ),
    (
        "A 'Crise Global dos Polinizadores', caracterizada pelo declínio alarmante das populações de abelhas nativas (solitárias e sem ferrão) e abelhas melíferas no mundo inteiro (fenômeno do Colony Collapse Disorder - CCD), representa uma das mais graves ameaças à conservação da biodiversidade planetária e à segurança alimentar da humanidade. Sob o prisma ecológico e agronômico, qual é o impacto direto projetado do colapso desses agentes de polinização zoófila sobre a agricultura e os ecossistemas terrestres?",
        [
            "Queda catastrófica na produção e na qualidade de mais de 75% das culturas agrícolas destinadas à alimentação humana direta (frutas carnosas, castanhas, legumes, café e oleaginosas), somada à quebra das redes tróficas florestais e à interrupção na reprodução cruzada de cerca de 85% das espécies de angiospermas nativas, com perda irreversível de diversidade biológica.",
            "Aumento imediato na produção de milho e trigo porque as gramíneas dependem de picadas de abelhas.",
            "Eliminação total do oxigênio atmosférico porque flores sem abelhas param de realizar fotossíntese.",
            "Transformação de todas as plantas com flores em algas marinhas unicelulares flutuantes.",
            "O declínio das abelhas não tem nenhum impacto na agricultura porque todo alimento humano provém de carne bovina."
        ],
        "A",
        "Interdependência entre polinização e agricultura: Embora grandes gramíneas de grãos básicos (milho, arroz, trigo) sejam anemófilas (vento), a maioria esmagadora de alimentos de alto valor nutricional e vitaminas (frutas, hortaliças, nozes, café) depende da zoofilia.",
        "Colapso dos ecossistemas: Na flora selvagem, a perda de polinizadores impede a fertilização de sementes e a formação de frutos florestais; herbívoros e frugívoros perdem alimento básico, deflagrando cascatas de extinção secundária em florestas tropicais e demonstrando a interdependência sistêmica vital entre fauna e flora."
    ),
    (
        "Em águas-vivas e outros cnidários da classe Scyphozoa (como a espécie Aurelia aurita), o ciclo de vida apresenta uma alternância de fases reprodutivas conhecida como Metagênese. Uma fase séssil e tubular denominada 'Pólipo' (ou cifístoma) fixa-se no substrato marinho e, em determinado momento, sofre uma sequência de fissões transversais horizontais por mitose — processo denominado 'Estrobilação' —, liberando sucessivas larvas microscópicas livres chamadas 'Éfiras'. Essas éfiras crescem e transformam-se em 'Medusas' adultas móveis, com sexos separados (dioicas), que liberam óvulos e espermatozoides na água do mar. O encontro dos gametas gera um zigoto que se desenvolve em uma larva ciliada (Plânula), a qual nada até se fixar e formar um novo pólipo. Assinale a afirmativa que classifica corretamente a natureza reprodutiva das duas etapas desse ciclo:",
        [
            "A estrobilação do pólipo séssil é uma modalidade de reprodução assexuada (clonagem por segmentação mitótica transversal), enquanto a fase de medusa realiza reprodução sexuada (com meiose gamética, fecundação externa aquática e formação de zigoto com variabilidade genética).",
            "Ambas as fases realizam exclusivamente reprodução sexuada através de cópula interna protegida.",
            "A fase de medusa realiza reprodução assexuada por bipartição e o pólipo realiza fecundação cruzada com sementes.",
            "A estrobilação é um tipo de partenogênese induzida por ondas sonoras da maré.",
            "O ciclo de vida dos cnidários não envolve alternância de fases sendo estritamente clonal."
        ],
        "A",
        "Análise da fase de pólipo (Estrobilação assexuada): O cifístoma divide-se assexuadamente em discos transversais superpostos (estróbilo) por mitoses sucessivas, liberando dezenas de clones móveis (éfiras) que maximizam a dispersão geográfica sem custo de cortejo.",
        "Análise da fase de medusa (Reprodução sexuada): As medusas adultas possuem gônadas que realizam meiose para produzir gametas haploides; a singamia na água do mar recombina genes e origina a larva plânula com patrimônio genético inédito, conciliando alta taxa de multiplicação numérica com variabilidade adaptativa."
    ),
    (
        "De acordo com o 'Princípio de Fisher' (formulado pelo biólogo evolucionista Ronald Fisher em 1930), a seleção natural tende a manter a 'Razão Sexual' (proporção numérica entre machos e fêmeas na maturidade) estabilizada em 1:1 na maioria esmagadora das espécies com reprodução sexuada diploide. Sob a ótica da 'Seleção Dependente de Frequência Negativa', qual é o mecanismo evolutivo autoestabilizador que impede que uma população produza permanentemente, por exemplo, 90% de fêmeas e apenas 10% de machos?",
        [
            "Se houver escassez de machos na população (apenas 10%), cada macho individual terá, em média, nove vezes mais chances de acasalar e deixar descendentes do que cada fêmea; pais que tiverem mutações que os predisponham a gerar filhos machos deixarão muito mais netos, fazendo com que os genes produtores de machos se proliferem até que a proporção retorne ao equilíbrio estável de 1:1.",
            "As fêmeas excedentes se autodestroem por apoptose celular espontânea para não competir por alimento.",
            "A escassez de machos faz com que metade das fêmeas transforme-se instantaneamente em machos adultos por partenogênese.",
            "A razão sexual de 1:1 é determinada por uma lei física da gravidade que atua nos cromossomos da atmosfera.",
            "O governo ambiental aplica multas genéticas em espécies que não mantêm paridade exata entre os sexos."
        ],
        "A",
        "Dilema da vantagem reprodutiva do sexo minoritário: Cada indivíduo nascido em reprodução sexuada recebe rigorosamente metade de seus genes de um pai e metade de uma mãe. O total de descendentes deixados por todos os machos somados é matematicamente idêntico ao total deixado por todas as fêmeas.",
        "Equilíbrio estável de Fisher: Se um sexo se torna raro, o valor reprodutivo per capita de um filho daquele sexo dispara; qualquer tendência genética que incline o investimento parental para o sexo em falta é fortemente favorecida pela seleção natural, empurrando a razão sexual inexoravelmente de volta para a proporção estável de 50% de machos e 50% de fêmeas."
    ),
    (
        "A 'Catraca de Muller' (Muller's Ratchet), formulada pelo geneticista Hermann Joseph Muller (Prêmio Nobel de 1946), é um modelo teórico que descreve um processo genético inexorável que atua em linhagens puramente assexuadas. Em uma população assexuada de tamanho finito, mutações deletérias (prejudiciais) surgem aleatoriamente no genoma e, por falta de recombinação meiótica, não podem ser eliminadas, acumulando-se a cada geração como uma catraca que só gira para a frente. Sob a ótica desse modelo, qual é o papel salvador da 'Reprodução Sexuada' para a integridade genômica das espécies multicelulares?",
        [
            "A meiose e a recombinação genética (crossing-over e segregação independente) permitem reunir alelos mutados em determinados gametas (que serão eliminados pela seleção natural) e, simultaneamente, reconstituir genomas inteiramente limpos e livres de mutações deletérias em outros gametas, 'girando a catraca para trás' e salvando a linhagem do colapso genômico por acúmulo de mutações letais.",
            "A reprodução sexuada destrói todas as mutações genéticas benéficas mantendo o genoma estático.",
            "A meiose multiplica o número de mutações deletérias por mil para acelerar a extinção de parasitas.",
            "A reprodução sexuada elimina a necessidade de duplicação do DNA na interfase celular.",
            "A catraca de Muller afeta exclusivamente bactérias que habitam fontes hidrotermais ácidas no fundo do mar."
        ],
        "A",
        "Mecanismo da Catraca de Muller em clones: Em reprodução assexuada pura, a classe de indivíduos com menor número de mutações deletérias (a classe 'mais perfeita') pode ser perdida acidentalmente por deriva genética; uma vez perdida, ela jamais pode ser recriada sem mutação reversa ultra-rara, degradando progressivamente a aptidão biológica (Mutational Meltdown).",
        "O poder de purga da recombinação meiótica: A reprodução sexuada permite cruzar dois indivíduos que carregam mutações deletérias em locais cromossômicos distintos; por recombinação, é possível gerar descendentes que herdaram as versões normais de ambos os loci, purificando o genoma e livrando as espécies sexuadas do colapso mutacional cumulativo."
    ),
    (
        "No tatu-galinha (Dasypus novemcinctus), ocorre um fenômeno reprodutivo fascinante e constante denominado 'Poliembrionia Obrigatória': a fêmea é fecundada por um único espermatozoide gerando um único zigoto diploide (reprodução sexuada com fecundação interna e meiose normal); contudo, durante as clivagens iniciais no útero, a massa celular interna do blastocisto fragmenta-se simetricamente em quatro grupos de células, originando sempre exatamente quatro embriões independentes que nascem no mesmo parto. Em relação a esses quatro filhotes de tatu, assinale a afirmativa que apresenta a análise biológica correta sobre seu patrimônio genético e sexo:",
        [
            "Os quatro filhotes são gêmeos monozigóticos rigorosamente idênticos entre si (clones genéticos naturais perfeitos com 100% de DNA compartilhado) e pertencem obrigatoriamente todos ao mesmo sexo (ou quatro machos ou quatro fêmeas), embora tenham recebido um patrimônio gênico recombinado novo em relação aos seus pais.",
            "Os quatro filhotes são gêmeos dizigóticos com patrimônios genéticos completamente diferentes e sexos aleatórios.",
            "Dois filhotes são machos e dois são fêmeas devido à separação dos cromossomos X e Y na fragmentação.",
            "Os filhotes não possuem material genético paterno porque foram formados por brotamento da bexiga urinária.",
            "A poliembrionia transforma o tatu em um animal hermafrodita capaz de autofecundação aos dois meses de vida."
        ],
        "A",
        "Bases biológicas da poliembrionia do tatu: A fase inicial é puramente sexuada (encontro de 1 óvulo com 1 espermatozoide, gerando um genótipo único original).",
        "Monozigotia múltipla e determinação sexual: Como todos os quatro filhotes originam-se do mesmíssimo zigoto original que se desdobrou por mitoses antes da gastrulação, eles compartilham rigorosamente a mesma combinação de alelos nucleares e cromossomos sexuais (ou quatro machos XY ou quatro fêmeas XX), constituindo um caso espetacular de clonagem assexuada secundária acoplada a uma fecundação sexuada primária."
    ),
    (
        "A 'Apomixia' (ou agamospermia) é um fenômeno botânico observado em espécies de gramíneas forrageiras (como o capim Brachiaria e Poa) e citros (como a laranja), no qual a planta produz sementes férteis completas SEM que ocorra a fecundação da oosfera por núcleos espermáticos do tubo polínico. O embrião desenvolve-se diretamente a partir de células diploides do óvulo (da nucela ou de uma oosfera que não sofreu redução meiótica). Sob o prisma da biotecnologia e da agronomia moderna, por que a compreensão e a transferência genética da apomixia para culturas de grãos híbridos (como o milho híbrido) são consideradas o 'Santo Graal' da agricultura mundial?",
        [
            "Porque a apomixia permitiria clonar plantas de altíssimo rendimento diretamente por sementes, fixando e perpetuando o 'vigor híbrido' (heterose) indefinidamente ao longo das safras sem segregação genética, permitindo aos agricultores replantar as sementes colhidas sem perder produtividade.",
            "Porque plantas apomíticas não necessitam de luz solar e realizam fotossíntese subterrânea no escuro.",
            "Porque a apomixia faz com que as plantas produzam grãos de milho compostos exclusivamente de ouro puro.",
            "Porque a ausência de fecundação impede que as plantas agrícolas sejam atacadas por lagartas e gafanhotos.",
            "Porque sementes apomíticas germinam instantaneamente em menos de dez segundos após caírem no solo seco."
        ],
        "A",
        "O problema agronômico do vigor híbrido convencional (Heterose): No milho comercial, cruzar duas linhagens puras produz híbridos F1 excepcionalmente vigorosos e produtivos; contudo, se o agricultor plantar as sementes F2 geradas por esses híbridos, a segregação mendeliana e recombinação desfazem as combinações favoráveis, provocando queda drástica de até 30% a 50% na produtividade e forçando a compra de novas sementes híbridas a cada ano.",
        "A revolução biotecnológica da Apomixia: Ao formar sementes assexuadas (clones do híbrido vigoroso), a apomixia congela o genótipo heterozigoto de elite; a planta gera sementes que mantêm 100% das características excepcionais da matriz geração após geração, barateando a produção de alimentos no mundo."
    ),
    (
        "Substâncias químicas sintéticas industriais conhecidas como 'Desreguladores Endócrinos' (Endocrine Disrupting Chemicals - EDCs), como o Bisfenol A (BPA de plásticos), pesticidas organoclorados e derivados de estrogênios sintéticos descartados no esgoto doméstico sem tratamento terciário, poluem rios e lagos urbanos. Em peixes machos que habitam esses corpos hídricos contaminados, pesquisadores constatam com frequência anomalias reprodutivas severas, como a indução da síntese hepática da proteína 'Vitelogenina' e o desenvolvimento de 'Ovotéstis' (presença de folículos ovarianos com óvulos dentro dos testículos de machos). Qual é o mecanismo fisiológico e o impacto ecológico dessas anomalias na reprodução da ictiofauna?",
        [
            "As moléculas dos poluentes mimetizam a estrutura do hormônio feminino estrogênio ligando-se aos receptores celulares gonadais dos machos, desregulando a diferenciação sexual e feminilizando seu sistema reprodutor, o que reduz drasticamente a contagem e motilidade dos espermatozoides e compromete a fecundação e sobrevivência da população aquática.",
            "Os poluentes transformam os peixes machos em anfíbios com respiração pulmonar que abandonam o rio.",
            "Os desreguladores endócrinos aumentam a fertilidade dos machos em dez vezes desequilibrando o ecossistema.",
            "O bisfenol A destrói as guelras dos peixes sem interferir no sistema hormonal reprodutor.",
            "A vitelogenina é um veneno letal que dissolve as escamas e ossos dos peixes em menos de uma hora."
        ],
        "A",
        "Mecanismo molecular de disrupção endócrina: A vitelogenina é a proteína precursora da gema do ovo (vitelo), normalmente sintetizada no fígado de fêmeas sob estímulo de estrogênios ovarianos endógenos. Poluentes xenoestrogênicos mimetizam o 17β-estradiol, ativando os mesmos receptores nucleares em machos.",
        "Consequências populacionais na ictiofauna: A exposição crônica provoca a intersexualidade (ovotéstis), atrofia testicular, redução severa na produção de sêmen viável e feminilização de alevinos; com machos funcionalmente estéreis, a taxa de fecundação externa em massa desmorona, levando ao colapso demográfico das espécies nativas de peixes."
    ),
    (
        "Em peixes abissais da ordem Lophiiformes (Ceratioidei), que habitam a zona batipelágica dos oceanos em profundidades superiores a 1.000 metros sob escuridão perpétua, pressão hidrostática esmagadora e baixíssima densidade de indivíduos (onde encontrar um parceiro na imensidão escura é um evento estatisticamente raríssimo), a evolução selecionou uma estratégia reprodutiva extrema conhecida como 'Parasitismo Sexual':",
        [
            "O macho anão (muito menor que a fêmea e dotado de olfato hiperdesenvolvido para detectar feromônios) morde a pele da fêmea e funde permanentemente seus tecidos corporais aos dela, unindo seus vasos sanguíneos ao sistema circulatório feminino e atrofiando todos os seus órgãos vitais com exceção dos testículos, transformando-se em uma fonte perene de espermatozoides para fertilizar os ovos assim que a fêmea desovar.",
            "O macho devora o cérebro da fêmea assumindo o controle mecânico de suas nadadeiras dorsais.",
            "A fêmea expele seus próprios órgãos digestivos para alimentar o macho durante a fecundação externa.",
            "O macho se divide em quatro clones microscópicos que entram pelas brânquias da fêmea.",
            "A reprodução é estritamente assexuada sendo os machos descartados na fase larval."
        ],
        "A",
        "Desafio ecológico do ambiente abissal extremo: Em profundidades onde a luz do sol é zero e o alimento é escasso, a probabilidade de um macho e uma fêmea se encontrarem simultaneamente prontos para reprodução no mesmo dia é próxima de zero.",
        "Fusão tecidual e parasitismo androgênico permanente: O macho localiza a fêmea por quimiorrecepção olfativa e bioluminescência do ilício; ao mordê-la, enzimas dissolvem a pele no ponto de contato, ocorrendo anastomose vascular (fusão dos vasos sanguíneos). O macho nutre-se do sangue da fêmea e atrofia olhos, nadadeiras e trato digestório, atuando como uma gônada externa cativa e permanente que assegura fertilização imediata dos ovos em plena escuridão."
    ),
    (
        "O cruzamento entre um jumento macho (Equus asinus, cujo número diploide de cromossomos é 2n = 62; gameta n = 31) e uma égua (Equus caballus, cujo número diploide é 2n = 64; gameta n = 32) produz um híbrido viável e vigoroso: o burro ou a mula (Equus mulus), que possui 2n = 63 cromossomos somáticos. No entanto, burros e mulas são quase universalmente estéreis. Qual é a causa citogenética e biológica primária que impede a fertilidade desses animais híbridos?",
        [
            "A presença de um número ímpar de cromossomos (2n = 63) e a falta de homologia estrutural precisa entre os cromossomos herdados do jumento e da égua impedem o pareamento correto (sinapse) dos cromossomos homólogos na Prófase I da meiose, bloqueando a espermatogênese e a ovogênese e inviabilizando a formação de gametas balanceados funcionais.",
            "A digestão do feno pelo estômago da mula produz toxinas que destroem os ovários e testículos.",
            "O sangue do jumento é incompatível com o sangue da égua destruindo todas as células vermelhas do híbrido.",
            "A esterilidade é causada pelo peso excessivo das orelhas do burro que pressionam a glândula hipófise.",
            "A mula não produz gametas porque híbridos de mamíferos realizam exclusivamente reprodução por brotamento."
        ],
        "A",
        "Citogenética dos híbridos interespecíficos: A mula recebe 31 cromossomos de E. asinus e 32 cromossomos de E. caballus, totalizando 63 cromossomos em suas células somáticas. As mitoses ocorrem normalmente porque cada cromossomo divide suas próprias cromátides-irmãs de forma independente, permitindo o crescimento do animal com vigor híbrido.",
        "Bloqueio meiótico e isolamento pós-zigótico: Na gametogênese meiótica, os cromossomos homólogos precisam emparelhar-se aos pares gene a gene (sinapse na prófase I). Como os cariótipos das duas espécies diferem em número e rearranjos cromossômicos (inversões e translocações), o pareamento é caótico e um cromossomo fica sem par; a meiose sofre colapso por pontos de checagem do fuso meiótico, gerando gametas inviáveis e consagrando a esterilidade híbrida como barreira pós-zigótica de especiação."
    ),
    (
        "A flor-cadáver (Amorphophallus titanum, nativa das florestas equatoriais de Sumatra) ostenta a maior inflorescência não ramificada do planeta, ultrapassando 2,5 metros de altura. Durante a floração (que ocorre raramente a cada poucos anos e dura apenas 48 horas), a planta executa duas estratégias biológicas sincronizadas: emite um odor nauseabundo que lembra carne putrefata e peixe podre (composto por dimetil trissulfeto e trimetilamina) e realiza intensa 'Termogênese' (aquecimento ativo de seu espádice central, elevando sua temperatura interna a cerca de 37 °C, bem acima do ar ambiente úmido). Qual é a função adaptativa combinada do odor pútrido e do aquecimento térmico na reprodução sexuada dessa angiosperma gigante?",
        [
            "A termogênese volatiliza os compostos sulfurados fétidos dispersando o odor a quilômetros de distância na floresta e simula o calor de um cadáver de mamífero recém-morto, atraindo em massa moscas varejeiras e besouros necrófagos que entram no espádice em busca de carniça para botar ovos, promovendo a polinização cruzada com alta especificidade.",
            "O aquecimento térmico serve para cozinhar as pétalas da flor transformando-as em folhas verdes.",
            "O odor de carniça serve para afastar insetos polinizadores que poderiam devorar os grãos de pólen.",
            "A termogênese queima as bactérias do solo para impedir que as raízes absorvam água com nitrogênio.",
            "A flor se aquece para atrair morcegos carnívoros que arrancam as sementes com as garras."
        ],
        "A",
        "Mimetismo de carniça e polinização sapromiófila: Plantas que imitam cadáveres exploram o comportamento de insetos saprófagos (moscas da família Calliphoridae e besouros Silphidae) sem lhes fornecer alimento real (engano de oviposição).",
        "O papel biofísico da termogênese vegetal: Em florestas tropicais de ar denso e saturado de umidade, odores pesados têm baixa difusão passiva. A oxidação de carboidratos na via respiratória alternativa (AOX nas mitocôndrias) gera calor metabólico que aquece o ar interno do espádice; o ar quente sobe por convecção criando uma 'chaminé térmica' que lança os gases sulfurados acima da copa da floresta, maximizando o raio de atração dos polinizadores na efêmera janela reprodutiva de 48 horas."
    ),
    (
        "Na biologia da conservação e na dinâmica de populações de animais com reprodução sexuada obrigatória, o 'Efeito Allee' (descrito pelo ecólogo Warder Clyde Allee) estabelece que, quando a densidade demográfica de uma população cai abaixo de um limiar crítico, a taxa de crescimento per capita da população diminui em vez de aumentar, deflagrando um ciclo vicioso de declínio que empurra a espécie para o 'Vórtice de Extinção'. Quais são os dois fatores comportamentais e reprodutivos que explicam por que populações de baixa densidade sofrem desse colapso na taxa reprodutiva?",
        [
            "A dificuldade extrema de encontrar parceiros reprodutivos compatíveis no território fragmentado (falha de encontro nupcial) e a quebra de comportamentos sociais cooperativos essenciais para a reprodução e defesa contra predadores (como leks de cortejo de aves, haréns gregários e sinalização química coletiva de feromônios).",
            "A proliferação espontânea de predadores gigantescos que se alimentam exclusivamente de espécies raras.",
            "A transformação de todos os machos em fêmeas por partenogênese letal induzida pelo medo da solidão.",
            "A perda total da capacidade de digestão de alimentos vegetais provocada pelo isolamento geográfico.",
            "A incapacidade celular de realizar mitoses corporais devido à falta de barulho no ambiente florestal."
        ],
        "A",
        "Fundamentos demográficos do Efeito Allee: Modelos logísticos simples preveem que densidades baixas reduzem a competição por comida, aumentando o crescimento populacional. No entanto, para animais com reprodução sexuada complexa, a baixa densidade torna a busca por parceiro um obstáculo quase intransponível (custo de busca elevado, risco de predação na locomoção, encontros raros).",
        "Impacto na conservação de espécies ameaçadas: Espécies sociais ou com rituais de acasalamento em grupo (como baleias azuis dependentes de cantos oceânicos de baixa frequência ou araras com bandos reprodutivos) colapsam se a densidade cair abaixo do limiar de Allee; mesmo protegidas da caça, a fecundidade cai a zero porque os indivíduos não se encontram no espaço, consagrando a importância crítica da integridade populacional mínima para a continuidade da reprodução sexuada."
    )
]

def embaralhar_alternativas(questoes):
    questoes_embaralhadas = []
    letras = ["A", "B", "C", "D", "E"]
    for q in questoes:
        enunciado = q[0]
        alternativas = list(q[1])
        alt_correta = alternativas[0] # a primeira era a A original
        explicacao = q[3]
        etapa2 = q[4] if len(q) > 4 else None
        
        # shuffle alternatives
        random.shuffle(alternativas)
        novo_idx = alternativas.index(alt_correta)
        nova_letra = letras[novo_idx]
        
        if etapa2:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao, etapa2))
        else:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao))
            
    return questoes_embaralhadas

def gerar_lista():
    random.seed(42) # reprodutibilidade
    q_basicas = embaralhar_alternativas(questoes_basicas)
    q_intermediarias = embaralhar_alternativas(questoes_intermediarias)
    q_dificeis = embaralhar_alternativas(questoes_dificeis[:20])

    caminho_final = "content/fundamental-2/8-ano/ciencias/cap-07-mecanismos-reprodutivos-plantas-animais/ebooks/ef08ci07-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "8º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Vida e evolução"')
    linhas.append('objeto_de_conhecimento: "Mecanismos reprodutivos em plantas e animais"')
    linhas.append("habilidades:")
    linhas.append('  - "EF08CI07"')
    linhas.append('ebook_fonte: "content/fundamental-2/8-ano/ciencias/cap-07-mecanismos-reprodutivos-plantas-animais/ebooks/ef08ci07.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "reprodução assexuada"')
    linhas.append('  - "reprodução sexuada"')
    linhas.append('  - "variabilidade genética"')
    linhas.append('  - "fecundação interna e externa"')
    linhas.append('  - "polinização"')
    linhas.append('  - "seleção natural"')
    linhas.append('  - "adaptação biológica"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); Biologia das Populações (Amabis & Martho, 2016); Evolução (Futuyma & Kirkpatrick, 2021); Biologia Vegetal (Raven et al., 2014); Animal Behavior (Reeve & Sherman, 2013)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Mecanismos Reprodutivos em Plantas e Animais (EF08CI07)\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI07 | dificuldade: basico | objeto: Mecanismos reprodutivos em plantas e animais -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI07 | dificuldade: intermediario | objeto: Mecanismos reprodutivos em plantas e animais -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(q_dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI07 | dificuldade: dificil | objeto: Mecanismos reprodutivos em plantas e animais -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        
        etapa1_fmt = re.sub(r'^\*{0,2}Etapa 1:?\*{0,2}\s*', '', etapa1).strip()
        etapa2_fmt = re.sub(r'^\*{0,2}Etapa 2:?\*{0,2}\s*', '', etapa2).strip()
        
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}).\n>\n> - **Etapa 1:** {etapa1_fmt}\n>\n> - **Etapa 2:** {etapa2_fmt}\n")

    linhas.append("## Referências\n")
    linhas.append("- AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. Biologia das Populações. 4. ed. São Paulo: Moderna, 2016.")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- FUTUYMA, Douglas J.; KIRKPATRICK, Mark. Evolução. 4. ed. Porto Alegre: Artmed, 2021.")
    linhas.append("- RAVEN, Peter H.; EVERT, Ray F.; EICHHORN, Susan E. Biologia Vegetal. 8. ed. Rio de Janeiro: Guanabara Koogan, 2014.")
    linhas.append("- REEVE, H. Kern; SHERMAN, Paul W. Animal Behavior: Evolutionary Approaches. Boston: Sinauer Associates, 2013.\n")

    conteudo_final = "\n".join(linhas)

    print(f"Básicas: {len(q_basicas)}, Intermediárias: {len(q_intermediarias)}, Difíceis: {len(q_dificeis)}")

    with open(arquivo_temporario, "w", encoding="utf-8") as f:
        f.write(conteudo_final)

    print(f"Rascunho salvo em {arquivo_temporario}. Total de questões escritas: {len(q_basicas) + len(q_intermediarias) + len(q_dificeis)}")

    cmd = ["python", "validador_educamob.py", arquivo_temporario, caminho_final]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    if res.returncode != 0:
        raise SystemExit(f"Validador falhou com código {res.returncode}")

if __name__ == "__main__":
    gerar_lista()

# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 56: Ecologia Fundamental: Conceitos, Cadeias, Teias, Energia e Pirâmides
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
        "enunciado": "Em ecologia, o conjunto de indivíduos pertencentes à mesma espécie que coabitam uma determinada área geográfica no mesmo intervalo de tempo é denominado:",
        "correta": "População biológica.",
        "distratores": [
            "Comunidade biótica ou biocenose.",
            "Ecossistema integrado.",
            "Bioma continental.",
            "Nicho fundamental estático."
        ],
        "res": "População compreende o conjunto de indivíduos coespecíficos que interagem e reproduzem-se no mesmo espaço temporal e geográfico."
    },
    {
        "enunciado": "A integração funcional entre a comunidade biológica (biocenose) e os fatores físico-químicos inorgânicos do ambiente (biótopo) constitui:",
        "correta": "Um ecossistema.",
        "distratores": [
            "Uma população isolada.",
            "Uma colônia homogênea.",
            "Um hábitat exclusivo.",
            "Um táxon monofilético."
        ],
        "res": "Ecossistema é a unidade funcional formada pela interação dos componentes bióticos (seres vivos) com os fatores abióticos (luz, água, solo, temperatura)."
    },
    {
        "enunciado": "A distinção conceitual clássica entre hábitat e nicho ecológico estabelece que:",
        "correta": "O hábitat é o espaço físico onde a espécie vive, enquanto o nicho é o papel funcional e o conjunto de suas atividades no ecossistema.",
        "distratores": [
            "O hábitat refere-se unicamente a predadores de topo e o nicho a decompositores.",
            "O hábitat depende da reprodução assexuada e o nicho da meiose diploide.",
            "O nicho é a coordenada geográfica precisa e o hábitat a dieta da espécie.",
            "Ambos os termos são sinônimos perfeitos na ecologia de populações modernas."
        ],
        "res": "Didaticamente, o hábitat representa o 'endereço' físico onde a espécie habita, e o nicho ecológico representa sua 'profissão' e relações funcionais no ecossistema."
    },
    {
        "enunciado": "Organismos autotróficos fotossintetizantes, como plantas terrestres e algas microscópicas, ocupam em qualquer cadeia alimentar o:",
        "correta": "Primeiro nível trófico (produtores).",
        "distratores": [
            "Segundo nível trófico (consumidores primários).",
            "Terceiro nível trófico (carnívoros de topo).",
            "Nível exclusivo de decompositores fúngicos.",
            "Último nível trófico de reciclagem mineral."
        ],
        "res": "Os produtores convertem energia solar e compostos inorgânicos em biomassa orgânica, situando-se invariavelmente na base (primeiro nível trófico) das cadeias."
    },
    {
        "enunciado": "Em uma sequência trófica linear (capim -> gafanhoto -> sapo -> serpente), o sapo atua funcionalmente como:",
        "correta": "Consumidor secundário, ocupando o terceiro nível trófico.",
        "distratores": [
            "Consumidor primário, ocupando o segundo nível trófico.",
            "Produtor primário, ocupando o primeiro nível trófico.",
            "Consumidor terciário, ocupando o quarto nível trófico.",
            "Decompositor anaeróbico estrito da serapilheira."
        ],
        "res": "O capim é produtor (1º nível), o gafanhoto é herbívoro/consumidor primário (2º nível) e o sapo é carnívoro/consumidor secundário (3º nível trófico)."
    },
    {
        "enunciado": "Fungos e bactérias desempenham um papel vital nas teias alimentares ao atuarem como:",
        "correta": "Decompositores, transformando matéria orgânica morta em substâncias minerais inorgânicas simples.",
        "distratores": [
            "Consumidores primários exclusivos de glicose atmosférica gasosa.",
            "Produtores secundários que realizam fotossíntese profunda sem luz solar.",
            "Predadores carnívoros que caçam ativamente herbívoros vertebrados.",
            "Organismos que interrompem de forma definitiva a ciclagem de carbono e fósforo."
        ],
        "res": "Os decompositores mineralizam a matéria orgânica de cadáveres e excretas, liberando nutrientes inorgânicos que voltam a ser absorvidos pelos produtores."
    },
    {
        "enunciado": "Ao contrário da matéria química, que é reciclada ciclicamente no ecossistema, a energia apresenta um comportamento:",
        "correta": "Unidirecional e decrescente ao longo dos níveis tróficos da cadeia.",
        "distratores": [
            "Cíclico, retornando integralmente ao sol a partir dos decompositores.",
            "Constante, sem qualquer perda calórica entre produtores e carnívoros.",
            "Crescente, multiplicando-se por dez a cada degrau trófico percorrido.",
            "Estático, acumulando-se indefinidamente nos tecidos de herbívoros."
        ],
        "res": "O fluxo de energia é unidirecional e decrescente: parte da energia é dissipada como calor na respiração a cada nível, não podendo ser reutilizada pelos autótrofos."
    },
    {
        "enunciado": "A quantidade total de biomassa orgânica sintetizada pelos produtores autotróficos por meio da fotossíntese em uma dada área e tempo é denominada:",
        "correta": "Produtividade Primária Bruta (PPB).",
        "distratores": [
            "Produtividade Primária Líquida (PPL).",
            "Produtividade Secundária Líquida (PSL).",
            "Taxa de Decomposição Mineral (TDM).",
            "Capacidade de Carga Populacional (K)."
        ],
        "res": "A Produtividade Primária Bruta (PPB) expressa o total de matéria orgânica gerada pela fotossíntese antes de qualquer desconto da respiração celular vegetal."
    },
    {
        "enunciado": "A fração de matéria orgânica gerada pelos vegetais que sobra após o consumo metabólico de sua própria respiração celular (PPL = PPB - R) é a:",
        "correta": "Produtividade Primária Líquida (PPL), que fica disponível para o nível trófico seguinte.",
        "distratores": [
            "Biomagnificação trófica acumulada em herbívoros.",
            "Energia fóssil inativa do subsolo sedimentar.",
            "Taxa de excreção de nitrogênio amoniacal.",
            "Eficiência ecológica de predadores de topo."
        ],
        "res": "A Produtividade Primária Líquida (PPL) representa a biomassa efetivamente incorporada aos tecidos vegetais que fica disponível para os consumidores primários."
    },
    {
        "enunciado": "A Regra dos 10% formulada pelo ecólogo Raymond Lindeman estabelece que, em média:",
        "correta": "Apenas cerca de 10% da energia de um nível trófico é transferida e incorporada ao nível trófico imediatamente superior.",
        "distratores": [
            "Exatamente 90% da luz solar que incide na Terra é convertida em glicose vegetal.",
            "Apenas 10% das espécies de um ecossistema são capazes de sofrer predação.",
            "Dez por cento de todos os animais de uma mata devem ser carnívoros de ápice.",
            "A taxa de respiração celular consome sempre 10% da água doce do planeta."
        ],
        "res": "Aproximadamente 90% da energia é perdida sob a forma de calor metabólico, excretas e partes não digeridas, passando cerca de 10% para o nível seguinte."
    },
    {
        "enunciado": "Em uma pirâmide ecológica de números, a representação gráfica de uma única grande árvore sustentando milhares de insetos herbívoros apresenta:",
        "correta": "Base estreita (1 árvore) com alargamento no nível seguinte (milhares de insetos), conformando pirâmide invertida na base.",
        "distratores": [
            "Base alargada com milhares de árvores e vértice com apenas um único inseto.",
            "Estrutura perfeitamente cilíndrica com valores idênticos em todas as faixas.",
            "Vértice voltado para o solo com decompositores ocupando a faixa intermediária.",
            "Inversão completa de todos os níveis incluindo consumidores secundários."
        ],
        "res": "Um único indivíduo produtor de grande porte (árvore) sustenta numericamente milhares de parasitas ou herbívoros pequenos, invertendo a base da pirâmide de números."
    },
    {
        "enunciado": "Qual tipo de pirâmide ecológica NUNCA pode apresentar conformação invertida em qualquer ecossistema natural?",
        "correta": "Pirâmide de energia.",
        "distratores": [
            "Pirâmide de números.",
            "Pirâmide de biomassa marinha.",
            "Pirâmide de biomassa florestal.",
            "Pirâmide de densidade populacional."
        ],
        "res": "A pirâmide de energia nunca se inverte porque a quantidade de energia sempre diminui da base para o topo devido à 2ª Lei da Termodinâmica."
    },
    {
        "enunciado": "Em ecossistemas marinhos abertos, a pirâmide de biomassa instantânea pode apresentar-se invertida na base (biomassa de zooplâncton maior que a de fitoplâncton) porque:",
        "correta": "O fitoplâncton possui altíssima taxa de reprodução e renovação rápida (elevado turnover), compensando sua baixa biomassa pontual.",
        "distratores": [
            "O zooplâncton realiza fotossíntese profunda e sintetiza sua própria matéria orgânica.",
            "O fitoplâncton nunca é consumido por herbívoros marinhos em águas oceânicas.",
            "As algas unicelulares absorvem todo o calor solar impedindo a perda de energia.",
            "Os carnívoros marinhos transformam-se em produtores durante as noites sem lua."
        ],
        "res": "Embora a biomassa pontual do fitoplâncton seja pequena em um dado momento, sua altíssima velocidade reprodutiva gera energia suficiente para manter o zooplâncton."
    },
    {
        "enunciado": "O fenômeno ecotoxicológico no qual um poluente persistente e lipossolúvel aumenta sua concentração ao longo dos níveis sucessivos de uma cadeia alimentar denomina-se:",
        "correta": "Biomagnificação trófica (ou magnificação trófica).",
        "distratores": [
            "Eutrofização artificial acelerada.",
            "Inversão térmica estratificada.",
            "Biodegradação microbiana profunda.",
            "Produtividade primária bruta."
        ],
        "res": "A biomagnificação trófica descreve a concentração progressiva de substâncias não biodegradáveis ao longo dos níveis tróficos sucessivos da teia trófica."
    },
    {
        "enunciado": "Em uma cadeia alimentar aquática contaminada por pesticida persistente (como o DDT ou mercúrio), qual nível trófico concentrará a MAIOR dosagem do poluente por grama de tecido?",
        "correta": "Os consumidores de topo (como aves ictiófagas ou grandes peixes carnívoros).",
        "distratores": [
            "Os produtores primários microscópicos (fitoplâncton).",
            "Os consumidores primários filtradores (zooplâncton herbívoro).",
            "Os peixes de pequeno porte que se alimentam de zooplâncton.",
            "Todos os níveis apresentarão exatamente a mesma dosagem do composto."
        ],
        "res": "Como o poluente não é excretado nem metabolizado, ele acumula-se cumulativamente, atingindo concentrações máximas nos carnívoros do ápice da cadeia alimentar."
    },
    {
        "enunciado": "A diferença biológica fundamental entre bioacumulação e biomagnificação trófica é que:",
        "correta": "A bioacumulação ocorre no organismo individual ao longo de sua vida, enquanto a biomagnificação ocorre ao longo dos diferentes níveis da cadeia trófica.",
        "distratores": [
            "A bioacumulação afeta apenas bactérias e a biomagnificação apenas plantas vasculares.",
            "A bioacumulação degrada o poluente e a biomagnificação transforma toxinas em vitaminas.",
            "A biomagnificação reduz o teor tóxico de metais pesados em grandes predadores.",
            "A bioacumulação acontece na atmosfera e a biomagnificação em rochas vulcânicas."
        ],
        "res": "Bioacumulação é a retenção do poluente nos tecidos de um organismo específico; biomagnificação é o aumento de concentração de nível trófico para nível trófico."
    },
    {
        "enunciado": "Em uma teia alimentar complexa de uma floresta, um animal como o gambá que consome frutos, insetos herbívoros e pequenos lagartos carnívoros atua como:",
        "correta": "Onívoro, ocupando múltiplos níveis tróficos simultaneamente na teia alimentar.",
        "distratores": [
            "Produtor autotrófico obrigatório exclusivo de tecidos lenhosos.",
            "Decompositor saprófito estrito que habita apenas solos arenosos.",
            "Consumidor primário puro sem qualquer conexão com carnívoros.",
            "Parasita intracelular de protozoários de água doce estagnada."
        ],
        "res": "Organismos onívoros consomem tanto produtores quanto consumidores, ocupando posições tróficas diferentes dependendo da presa ingerida na teia alimentar."
    },
    {
        "enunciado": "A principal razão física pela qual as cadeias alimentares naturais raramente possuem mais de 4 ou 5 níveis tróficos é:",
        "correta": "A perda contínua e substancial de energia sob a forma de calor em cada nível trófico, restando pouca energia para sustentar níveis adicionais.",
        "distratores": [
            "A escassez absoluta de átomos de carbono e oxigênio na atmosfera terrestre.",
            "A proibição evolutiva de que animais carnívoros cresçam além de 2 metros de comprimento.",
            "A destruição dos núcleos celulares pela ação direta dos raios ultravioleta solares.",
            "A ausência de enzimas gástricas capazes de hidrolisar peptídeos de presas carnívoras."
        ],
        "res": "A dissipação de ~90% de energia a cada transferência reduz a energia utilizável exponencialmente; após 4 ou 5 níveis, a energia residual é insuficiente para manter uma população viável."
    },
    {
        "enunciado": "Em termos termodinâmicos, os ecossistemas terrestres comportam-se formalmente como:",
        "correta": "Sistemas abertos, que recebem fluxo contínuo de energia solar e trocam matéria com o meio envolvente.",
        "distratores": [
            "Sistemas termodinamicamente isolados que não realizam trocas de energia com o universo.",
            "Sistemas fechados que impedem a entrada de fótons luminosos e a saída de calor.",
            "Entidades estáticas nas quais a entropia atinge valor nulo em todos os organismos.",
            "Sistemas que violam a conservação da matéria criando átomos de carbono novos."
        ],
        "res": "Ecossistemas são sistemas abertos: dependem da entrada permanente de radiação solar externa e dissipam calor, mantendo sua ordem biológica interna."
    },
    {
        "enunciado": "Segundo a modelagem multidimensional de Hutchinson, o 'nicho fundamental' de uma espécie de ave compreende:",
        "correta": "O conjunto integral de condições físico-químicas em que a espécie é fisiologicamente capaz de viver na ausência de competidores e predadores.",
        "distratores": [
            "A fração reduzida do território em que a ave vive quando sob forte ataque de gaviões.",
            "O ninho de gravetos construído pelos pais durante a estação chuvosa de acasalamento.",
            "O horário exato em que a ave emite cantos para atrair parceiros sexuais reprodutivos.",
            "A quantidade máxima de parasitas intestinais que um indivíduo adulto consegue tolerar."
        ],
        "res": "O nicho fundamental (potencial) representa a amplitude ecológica total teórica da espécie sem as limitações impostas por competidores ou predadores bióticos."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos e cálculos
    # =========================================================================
    {
        "enunciado": "Em uma pastagem cultivada com capim-braquiária, mediu-se que os produtores acumulam uma Produtividade Primária Bruta (PPB) de 20.000 kcal/m²/ano. A respiração celular das plantas consome 8.000 kcal/m²/ano. Qual é a Produtividade Primária Líquida (PPL) disponível para o gado herbívoro?",
        "correta": "12.000 kcal/m²/ano.",
        "distratores": [
            "28.000 kcal/m²/ano.",
            "8.000 kcal/m²/ano.",
            "2.000 kcal/m²/ano.",
            "16.000 kcal/m²/ano."
        ],
        "res": "Aplicando a relação fundamental de bioenergética ecológica: PPL = PPB - R = 20.000 - 8.000 = 12.000 kcal/m²/ano disponíveis para os herbívoros."
    },
    {
        "enunciado": "Considerando que a PPL de uma savana é de 10.000 kcal/m²/ano e que a taxa média de transferência de energia entre os níveis tróficos adjacentes segue a Regra dos 10%, qual é a energia estimada disponível para os carnívoros secundários (como leões que caçam zebras herbívoras)?",
        "correta": "100 kcal/m²/ano.",
        "distratores": [
            "1.000 kcal/m²/ano.",
            "10 kcal/m²/ano.",
            "100.000 kcal/m²/ano.",
            "500 kcal/m²/ano."
        ],
        "res": "Produtores = 10.000 kcal/m²/ano. Consumidores primários (zebras) recebem 10% = 1.000 kcal/m²/ano. Consumidores secundários (leões) recebem 10% desse valor = 100 kcal/m²/ano."
    },
    {
        "enunciado": "Num fragmento florestal, duas espécies de aves frugívoras do mesmo gênero coexistem consumindo os mesmos frutos silvestres. Observou-se que a espécie 1 forrageia exclusivamente na copa alta das árvores durante as manhãs, enquanto a espécie 2 forrageia nos estratos baixos ao entardecer. Esse fenômeno exemplifica:",
        "correta": "Partição de recursos (ou divisão de nicho), que viabiliza a coexistência ao minimizar a sobreposição de nichos.",
        "distratores": [
            "Exclusão competitiva total com extinção compulsória imediata da espécie 2.",
            "Biomagnificação de nutrientes energéticos nos tecidos musculares das aves.",
            "Isolamento pós-zigótico meiótico induzido por alimentação rica em frutose.",
            "Inversão completa da pirâmide de energia em resposta ao calor diurno."
        ],
        "res": "A partição de recursos (espacial e temporal) reduz a competição interespecífica, permitindo a convivência de espécies afins no mesmo hábitat evitando a competição por sobreposição excessiva de nichos."
    },
    {
        "enunciado": "Em ecologia de comunidades, a fração restrita do nicho fundamental que uma espécie biológica efetivamente consegue ocupar em um ecossistema real na presença de competidores e predadores é denominada:",
        "correta": "Nicho realizado (ou nicho efetivo).",
        "distratores": [
            "Nicho fundamental irrestrito.",
            "Hábitat geográfico macroscópico.",
            "Biótopo mineral inorgânico.",
            "Nível trófico produtor primário."
        ],
        "res": "O nicho realizado (efetivo) compreende o conjunto real de condições e recursos explorados pela espécie sob as restrições impostas por competidores e predadores na comunidade."
    },
    {
        "enunciado": "Em uma lavoura de soja, um agricultor aplicou um inseticida organoclorado persistente no combate a lagartas. A concentração do defensivo medida nas folhas de soja foi de 0,05 ppm. Sabendo que o composto sofre biomagnificação de dez vezes a cada nível trófico, qual será a concentração esperada nas serpentes que comem sapos predadores das lagartas?",
        "correta": "50,0 ppm.",
        "distratores": [
            "0,5 ppm.",
            "5,0 ppm.",
            "0,05 ppm.",
            "500,0 ppm."
        ],
        "res": "Soja (produtor) = 0,05 ppm. Lagartas (herbívoro) = 0,05 * 10 = 0,5 ppm. Sapos (carnívoro 1) = 0,5 * 10 = 5,0 ppm. Serpentes (carnívoro 2) = 5,0 * 10 = 50,0 ppm."
    },
    {
        "enunciado": "Analise a seguinte pirâmide de números: Base = 500 arbustos de amoreira; 2º nível = 10.000 lagartas herbívoras; 3º nível = 200 pássaros insetívoros; Topo = 2 gaviões predadores. A representação geométrica dessa pirâmide exibe:",
        "correta": "Formato intermediário incomum, estreito na base, dilatado no centro (lagartas) e afilado no topo.",
        "distratores": [
            "Formato triangular perfeitamente clássico com base muito mais larga que todos os níveis.",
            "Formato totalmente invertido com apenas 2 arbustos na base e 10.000 gaviões no ápice.",
            "Formato horizontal sem qualquer variação numérica de indivíduos entre os degraus.",
            "Estrutura esférica com os pássaros ocupando o centro geográfico da pastagem."
        ],
        "res": "Por ser pirâmide de números, a grande biomassa de poucos arbustos (500) sustenta muitas lagartas pequenas (10.000), que alimentam menos pássaros (200) e poucos gaviões (2)."
    },
    {
        "enunciado": "Em uma baía estuarina contaminada por mercúrio metálico de garimpo ilegal, foram coletadas amostras de água, fitoplâncton, mexilhões filtradores, tainhas detritívoras e botos-cinza de topo. Em qual desses componentes o laboratório detectará a maior concentração de metilmercúrio por quilo de peso seco?",
        "correta": "No tecido adiposo e muscular dos botos-cinza.",
        "distratores": [
            "Na coluna de água estuarina dissolvida.",
            "Nas células fotossintetizantes do fitoplâncton marinho.",
            "Nas conchas calcárias dos mexilhões filtradores.",
            "Nos peixes herbívoros juvenis de pequeno porte."
        ],
        "res": "O metilmercúrio é bioacumulativo e biomagnifica-se ao longo da cadeia trófica aquática, concentrando-se em teores mais elevados nos predadores de topo (botos-cinza)."
    },
    {
        "enunciado": "Se a produtividade de uma floresta tropical madura (em estado de clímax ecológico) for analisada, observa-se que a sua Produtividade Primária Líquida (PPL) é aproximadamente próxima de zero porque:",
        "correta": "Quase toda a matéria orgânica produzida pela fotossíntese bruta (PPB) é consumida pela intensa respiração celular (R) da própria biomassa florestal acumulada.",
        "distratores": [
            "As árvores maduras perdem a capacidade de realizar fotossíntese por velhice celular.",
            "A quantidade de luz solar que atinge o dossel da floresta torna-se nula no clímax.",
            "Todos os decompositores entram em dormência impedindo a ciclagem de gás oxigênio.",
            "A atmosfera da floresta clímax perde completamente o gás carbônico do ar."
        ],
        "res": "Em comunidades clímax, a biomassa vegetal acumulada é gigantesca e consome praticamente toda a glicose gerada na fotossíntese para manter sua respiração celular: PPB ≈ R, logo PPL ≈ 0."
    },
    {
        "enunciado": "Em relação à estabilidade sistêmica de uma teia trófica complexa em comparação a uma cadeia alimentar linear simples, é correto afirmar que:",
        "correta": "A teia é mais estável e resiliente a perturbações porque oferece vias alternativas de fluxo de energia caso uma espécie de presa decline.",
        "distratores": [
            "A teia é muito mais vulnerável, pois a extinção de uma espécie derruba compulsoriamente todas as outras.",
            "A cadeia simples é mais resistente porque possui apenas um único carnívoro de topo infalível.",
            "A teia bloqueia a ciclagem de nitrogênio e água tornando o ecossistema propenso a secas.",
            "Não existe qualquer diferença na resiliência de cadeias e teias tróficas na natureza."
        ],
        "res": "A multiplicidade de conexões e rotas tróficas em uma teia complexa confere plasticidade adaptativa: predadores trocam de presa quando uma espécie torna-se escassa, estabilizando a biocenose."
    },
    {
        "enunciado": "Um ecólogo monitorou uma lagoa e registrou a seguinte sequência: fitoplâncton -> microcrustáceos -> lambaris -> traíras. Se uma pesca predatória intensiva exterminar quase todas as traíras adultas da lagoa, a resposta em cascata trófica esperada a curto prazo é:",
        "correta": "Aumento na população de lambaris, queda acentuada nos microcrustáceos e proliferação descontrolada do fitoplâncton.",
        "distratores": [
            "Queda na população de lambaris e multiplicação explosiva de microcrustáceos na água.",
            "Extinção imediata de todo o fitoplâncton por falta de predação sobre as traíras.",
            "Conversão das algas unicelulares em decompositores fúngicos da lama do fundo.",
            "Redução geral de todos os níveis tróficos inferiores devido ao luto biológico das espécies."
        ],
        "res": "A retirada do topo (traíras) liberta os lambaris da predação (crescem); mais lambaris consomem mais microcrustáceos (diminuem); menos microcrustáceos herbívoros permitem a proliferação das algas (fitoplâncton)."
    },
    {
        "enunciado": "A eficiência ecológica de um herbívoro mamífero endotérmico (como uma lebre) é significativamente MENOR do que a de um herbívoro pecilotérmico ectotérmico (como um gafanhoto) porque:",
        "correta": "A lebre despende enorme fração da energia assimilada na manutenção de sua temperatura corporal constante através da respiração celular.",
        "distratores": [
            "O gafanhoto realiza digestão celular de celulose utilizando radiação solar direta na cutícula.",
            "A lebre não consegue digerir proteínas vegetais em seu trato gastrointestinal longo.",
            "O gafanhoto possui mitocôndrias modificadas que não consomem moléculas de glicose pura.",
            "Os mamíferos endotérmicos violam a primeira lei da termodinâmica ao dissipar luz visível."
        ],
        "res": "Animais endotérmicos (aves e mamíferos) direcionam até 98% da energia assimilada para termorregulação e metabolismo basal, restando apenas ~2% para converter em biomassa de crescimento."
    },
    {
        "enunciado": "A razão pela qual a decomposição microbiológica em turfeiras e pântanos de águas anóxicas é extremamente lenta reside fundamentalmente em:",
        "correta": "A escassez de oxigênio dissolvido, que impede a respiração aeróbica eficiente de bactérias e fungos decompositores.",
        "distratores": [
            "A ausência completa de matéria orgânica vegetal nesses ecossistemas úmidos.",
            "O calor excessivo da água fervente que desnatura todas as enzimas do solo.",
            "A radiação cósmica que impede a multiplicação meiótica de leveduras saprófitas.",
            "O fato de os musgos dessas regiões serem compostos exclusivamente de rocha calcária."
        ],
        "res": "Ambientes anóxicos limitam a decomposição a vias anaeróbicas fermentativas lentas, levando ao acúmulo de matéria orgânica não mineralizada que forma depósitos de turfa."
    },
    {
        "enunciado": "Em uma pirâmide de biomassa de uma floresta temperada, as grandezas são expressas tradicionalmente em:",
        "correta": "Massa seca de matéria orgânica por unidade de área (ex: g/m² ou kg/m²).",
        "distratores": [
            "Número absoluto de indivíduos contados em microscópio óptico.",
            "Calorias térmicas liberadas sob a forma de radiação infravermelha por segundo.",
            "Volume de gás oxigênio consumido por fêmeas reprodutoras em litros por dia.",
            "Profundidade das raízes subterrâneas expressa em metros lineares de solo."
        ],
        "res": "Pirâmides de biomassa quantificam o peso da matéria orgânica seca (descontando o teor de água dos tecidos) presente em cada nível trófico por unidade de área."
    },
    {
        "enunciado": "Quando um poluente ambiental persistente ingressa no ecossistema, os organismos aquáticos podem absorvê-lo diretamente da água através das brânquias e pele ao longo de meses. Esse acúmulo individual direto a partir do meio abiótico sem envolver alimentação é denominado:",
        "correta": "Bioconcentração.",
        "distratores": [
            "Eutrofização artificial.",
            "Magnificação alimentar.",
            "Produtividade secundária.",
            "Decomposição aeróbica."
        ],
        "res": "A bioconcentração é a absorção direta de uma substância do meio físico pelo organismo (via tegumento ou brânquias), diferindo da biomagnificação que envolve a ingestão trófica."
    },
    {
        "enunciado": "Um inseto herbívoro ingere 500 calorias de biomassa vegetal. Desse total, 200 calorias são eliminadas não digeridas nas fezes e 250 calorias são consumidas na respiração celular. A Produtividade Secundária Líquida (PSL) incorporada aos tecidos do inseto é de:",
        "correta": "50 calorias.",
        "distratores": [
            "300 calorias.",
            "450 calorias.",
            "250 calorias.",
            "100 calorias."
        ],
        "res": "Energia assimilada = Ingestão (500) - Fezes (200) = 300 cal. Produtividade Secundária Líquida = Assimilada (300) - Respiração (250) = 50 cal disponíveis para o nível seguinte."
    },
    {
        "enunciado": "Em um manguezal, a base da teia alimentar não se apoia predominantemente na herbivoria direta de folhas verdes vivas, mas sim no consumo de:",
        "correta": "Detritos orgânicos de folhas caídas colonizadas por bactérias e fungos (cadeia de detritos).",
        "distratores": [
            "Corais pétreos calcificados que crescem nas raízes respiratórias de mangue.",
            "Frutos carnosos de plantas parasitas trazidos por aves migratórias polares.",
            "Água do mar pura sem qualquer partícula microscópica em suspensão biológica.",
            "Plastídios de cloroplastos livres que se multiplicam independentemente no lodo."
        ],
        "res": "Manguezais são ecossistemas alicerçados em cadeias de detritos: a matéria vegetal senescente cai no lodo, é enriquecida por microrganismos e consumida por caranguejos detritívoros."
    },
    {
        "enunciado": "Dois animais carnívoros caçam o mesmo tipo de lebre na mesma savana. O carnívoro X atua como caçador solitário noturno com visão adaptada à escuridão, enquanto o carnívoro Y caça em bandos organizados durante o dia. Esse comportamento demonstra que as duas espécies possuem:",
        "correta": "O mesmo hábitat macroscópico, porém nichos ecológicos temporais e comportamentais distintos.",
        "distratores": [
            "Hábitats totalmente disjuntos localizados em continentes diferentes da Terra.",
            "Nichos ecológicos idênticos com sobreposição total que viola o equilíbrio biológico.",
            "Esterilidade híbrida mútua decorrente de poliploidia dos cromossomos somáticos.",
            "O mesmo nível trófico de decompositores fúngicos da vegetação de savana."
        ],
        "res": "Ambos compartilham o hábitat da savana e caçam a mesma presa, mas segregam o nicho pela divergência de horário de caça e estratégia social, prevenindo competição direta."
    },
    {
        "enunciado": "A remoção de uma 'espécie-chave' (keystone species), como a estrela-do-mar carnívora Pisaster ochraceus em costões rochosos marinhos, provoca no ecossistema:",
        "correta": "Drástica redução na biodiversidade local em decorrência da proliferação descontrolada de mexilhões competidores dominantes.",
        "distratores": [
            "Aumento exponencial no número de todas as espécies de invertebrados do costão.",
            "A interrupção definitiva da ação das marés oceânicas sobre as pedras da praia.",
            "A transformação imediata de mexilhões filtradores em produtores fotossintetizantes.",
            "A fusão cromossômica de todos os filos de invertebrados em um único táxon."
        ],
        "res": "A espécie-chave exerce controle desproporcional sobre a comunidade: sua remoção permite que uma presa dominante (mexilhão) monopolize o espaço rochoso, expulsando outras espécies."
    },
    {
        "enunciado": "A biomagnificação de organoclorados como o DDT em aves marinhas provocou historicamente uma grave crise reprodutiva associada a:",
        "correta": "Afilamento e fragilidade excessiva da casca dos ovos decorrente da inibição da enzima anidrase carbônica, causando quebra precoce durante o choco.",
        "distratores": [
            "Crescimento de dentes pontiagudos nos bicos das aves impedindo a deglutição de peixes.",
            "Perda total das penas das asas impossibilitando o voo durante as tempestades marítimas.",
            "Mutações genéticas que transformaram os ovos em bolsas gelatinosas idênticas a de sapos.",
            "Incapacidade dos espermatozoides de sintetizarem mitocôndrias na fase de maturação."
        ],
        "res": "O DDT interfere no metabolismo do cálcio na glândula da casca das fêmeas, gerando ovos com cascas finas que quebram com o peso corporal dos pais durante a incubação."
    },
    {
        "enunciado": "Em um experimento de ecologia aquática, foram medidos os seguintes parâmetros energéticos em uma comunidade límnica: Produtividade Primária Bruta = 5.000 kcal/m²/ano e Respiração dos autótrofos = 2.000 kcal/m²/ano. A eficiência de conversão da energia bruta em biomassa disponível (PPL/PPB) é de:",
        "correta": "60% (ou 0,60).",
        "distratores": [
            "40% (ou 0,40).",
            "10% (ou 0,10).",
            "25% (ou 0,25).",
            "80% (ou 0,80)."
        ],
        "res": "PPL = PPB - R = 5.000 - 2.000 = 3.000 kcal/m²/ano. A eficiência é PPL / PPB = 3.000 / 5.000 = 0,60 (60%)."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — 3+ passos, resolução em Etapa 1 e Etapa 2
    # =========================================================================
    {
        "enunciado": "Em uma represa hidrelétrica, a concentração média de metilmercúrio dissolvido na água foi quantificada em 0,00002 ppm. Medições ecotoxicológicas constataram que a biomagnificação entre níveis tróficos sucessivos na represa apresenta uma taxa média de multiplicação de 15 vezes a cada degrau alimentar. Considerando a cadeia: Água -> Fitoplâncton -> Zooplâncton -> Peixes carnívoros intermediários -> Tucunarés (topo), qual é a concentração esperada nos tucunarés?",
        "correta": "1,0125 ppm (ultrapassando o limite sanitário padrão de 0,5 ppm).",
        "distratores": [
            "0,0003 ppm.",
            "0,045 ppm.",
            "15,0 ppm.",
            "0,15 ppm."
        ],
        "res": "- **Etapa 1:** Identificar os passos de transferência trófica acumulada: Nível 1 (Fitoplâncton) = 0,00002 * 15 = 0,0003 ppm; Nível 2 (Zooplâncton) = 0,0003 * 15 = 0,0045 ppm.\n- **Etapa 2:** Calcular para os níveis carnívoros: Nível 3 (Peixes intermediários) = 0,0045 * 15 = 0,0675 ppm; Nível 4 (Tucunarés de topo) = 0,0675 * 15 = 1,0125 ppm. A dosagem final excede o limite máximo para consumo humano seguro (0,5 ppm)."
    },
    {
        "enunciado": "Um ecossistema de pradaria temperada recebe 1.000.000 kcal/m²/ano de energia luminosa solar fotossinteticamente ativa. Os vegetais conseguem converter apenas 1% dessa energia em Produtividade Primária Bruta (PPB). Do total de PPB sintetizado, 40% é consumido na respiração dos próprios vegetais. Sabendo que a eficiência de transferência dos consumidores primários (roedores) é de 10%, qual é a energia assimilada por esses herbívoros?",
        "correta": "600 kcal/m²/ano.",
        "distratores": [
            "1.000 kcal/m²/ano.",
            "6.000 kcal/m²/ano.",
            "60 kcal/m²/ano.",
            "400 kcal/m²/ano."
        ],
        "res": "- **Etapa 1:** Calcular a PPB e PPL vegetal: PPB = 1% de 1.000.000 = 10.000 kcal/m²/ano. A respiração consome 40% (4.000 kcal), restando uma PPL de 10.000 - 4.000 = 6.000 kcal/m²/ano incorporadas na biomassa foliar.\n- **Etapa 2:** Calcular a transferência para os herbívoros: com eficiência ecológica de 10% sobre a PPL disponível, os consumidores primários assimilam 10% de 6.000 = 600 kcal/m²/ano."
    },
    {
        "enunciado": "Em um estudo sobre o nicho realizado de duas espécies de cracas marinhas (Chthamalus stellatus e Balanus balanoides) no costão rochoso intermareal escocês, o pesquisador Joseph Connell removeu Balanus da zona inferior do costão e observou que Chthamalus expandiu-se e ocupou toda a rocha até a maré baixa. Todavia, quando Chthamalus foi removido da zona superior seca, Balanus não conseguiu ocupar a faixa alta. Qual conclusão biológica rigorosa deriva desse clássico experimento?",
        "correta": "O limite superior da distribuição de Balanus é definido por estresse abiótico (dessecação), enquanto o limite inferior de Chthamalus é determinado por competição biótica com Balanus.",
        "distratores": [
            "Ambas as espécies têm sua distribuição controlada unicamente por predação marinha de estrelas-do-mar.",
            "Chthamalus é fisiologicamente incapaz de sobreviver submerso na água do mar durante a maré baixa.",
            "Balanus possui nicho fundamental menor do que seu nicho realizado em todas as praias do mundo.",
            "A remoção de Balanus induziu mutações cromossômicas em Chthamalus tornando-o uma nova espécie."
        ],
        "res": "- **Etapa 1:** Analisar o comportamento de *Chthamalus*: seu nicho fundamental inclui todo o costão (alto e baixo), mas seu nicho realizado é restrito ao alto costão por ser expulso pelo competidor superior (*Balanus*) na zona úmida inferior.\n- **Etapa 2:** Analisar o comportamento de *Balanus*: não consegue viver no alto costão porque não tolera o dessecamento do ar (barreira abiótica física); portanto, o limite da zona alta é abiótico (físico) e o da zona baixa é biótico (competição interespecífica)."
    },
    {
        "enunciado": "Uma área florestal preservada de 100 hectares apresenta taxa fotossintética bruta anual de 30.000.000 kcal/hectare/ano. Sabe-se que a respiração dos autótrofos consome 50% dessa energia e que a decomposição microbiana no solo consome 80% de toda a PPL produzida. A quantidade de energia excedente armazenada na biomassa florestal por hectare ao fim de um ano é de:",
        "correta": "3.000.000 kcal/hectare/ano.",
        "distratores": [
            "15.000.000 kcal/hectare/ano.",
            "1.500.000 kcal/hectare/ano.",
            "6.000.000 kcal/hectare/ano.",
            "Zero absoluto, pois toda floresta perde energia para o espaço."
        ],
        "res": "- **Etapa 1:** Calcular a PPL: PPB = 30.000.000 kcal. Como a respiração é de 50%, a PPL é de 15.000.000 kcal/hectare/ano.\n- **Etapa 2:** Descontar o consumo dos decompositores: os decompositores consomem 80% da PPL (0,80 * 15.000.000 = 12.000.000 kcal). A energia líquida acumulada na madeira e tecidos permanentes é de 15.000.000 - 12.000.000 = 3.000.000 kcal/hectare/ano."
    },
    {
        "enunciado": "Em uma comunidade marinha costeira, um surto infeccioso viral provocou a morte súbita de 95% das lontras-marinhas (Enhydra lutris), conhecidas predadoras carnívoras de ouriços-do-mar herbívoros. Duas semanas após o declínio das lontras, registrou-se a destruição quase total dos extensos bosques de algas pardas laminárias (kelp). Qual mecanismo ecológico encadeado explica o colapso dos bosques submarinos?",
        "correta": "Liberação da predação sobre os ouriços-do-mar, cuja superpopulação superpastoreou e devastou as bases de fixação das algas gigantes (efeito top-down).",
        "distratores": [
            "Aumento da acidez da água pela fermentação dos corpos das lontras mortas na areia da praia.",
            "Intoxicação das algas laminárias por excesso de oxigênio liberado na atmosfera pelos peixes.",
            "Mutação patológica das algas kelp decorrente da ausência de fezes de lontras marinhas vivas.",
            "Invasão de tubarões que devoraram diretamente os caules fotossintetizantes das algas pardas."
        ],
        "res": "- **Etapa 1:** Compreender o papel de espécie-chave da lontra: as lontras consomem vorazmente ouriços-do-mar herbívoros, mantendo suas densidades populacionais em níveis baixos e controlados.\n- **Etapa 2:** Analisar a cascata trófica (*top-down*): com o colapso das lontras, a população de ouriços explodiu numericamente; esses invertebrados roem vorazmente os órgãos de fixação (rizoides) das algas pardas, cortando as frondes que se soltam e morrem, convertendo o bosque exuberante em um 'deserto de ouriços'."
    },
    {
        "enunciado": "Considere uma teia alimentar aquática onde o fitoplâncton possui PPL = 8.000 kcal/m²/ano. A eficiência de assimilação do zooplâncton herbívoro é de 20%, e sua taxa de respiração consome 75% da energia que consegue assimilar. Qual é a Produtividade Secundária Líquida (PSL) do zooplâncton que ficará disponível para os peixes carnívoros?",
        "correta": "400 kcal/m²/ano.",
        "distratores": [
            "1.600 kcal/m²/ano.",
            "800 kcal/m²/ano.",
            "1.200 kcal/m²/ano.",
            "200 kcal/m²/ano."
        ],
        "res": "- **Etapa 1:** Calcular a energia assimilada pelo zooplâncton: 20% da PPL vegetal (8.000 kcal) = 0,20 * 8.000 = 1.600 kcal/m²/ano.\n- **Etapa 2:** Subtrair o custo respiratório: o zooplâncton gasta 75% em respiração celular (0,75 * 1.600 = 1.200 kcal). A Produtividade Secundária Líquida incorporada em novos tecidos é 1.600 - 1.200 = 400 kcal/m²/ano."
    },
    {
        "enunciado": "Em uma área de pasto nativo no Pantanal, verificou-se que garças-vaqueiras alimentam-se de gafanhotos e moscas que se desprendem da vegetação quando o gado bovino caminha pelo pasto. Além disso, as garças ocasionalmente ingerem carrapatos aderidos ao couro dos bois. Na teia alimentar local, o gado e as garças-vaqueiras ocupam respectivamente quais papéis funcionais tróficos?",
        "correta": "O gado atua como consumidor primário (2º nível) e a garça como carnívora consumidora secundária (3º nível) ou terciária (4º nível quando consome carrapatos parasitas).",
        "distratores": [
            "O gado atua como produtor autotrófico e a garça como decompositora mineral primária estrita.",
            "Ambas as espécies atuam estritamente como consumidores primários que competem pelo capim.",
            "A garça atua exclusivamente como carnívora de topo de 5º nível em qualquer refeição ingerida.",
            "O gado atua como parasita intracelular da garça-vaqueira e as garças como predadoras de bois."
        ],
        "res": "- **Etapa 1:** Analisar a via da garça alimentando-se de gafanhotos: Capim (1º nível) -> Gafanhoto (2º nível) -> Garça (3º nível, consumidora secundária).\n- **Etapa 2:** Analisar a via ao comer carrapatos: Capim (1º nível) -> Boi (2º nível) -> Carrapato ectoparasita (3º nível) -> Garça (4º nível, consumidora terciária). Esse exemplo demonstra a flexibilidade trófica em teias reais."
    },
    {
        "enunciado": "A queima em grande escala de áreas de floresta tropical para implantação de pastagens reduz drasticamente a complexidade das teias alimentares locais. Sob o ponto de vista termodinâmico e da eficiência energética ecológica, qual é a principal consequência estrutural dessa simplificação?",
        "correta": "Substituição de teias intrincadas com alta ciclagem interna de nutrientes por cadeias curtas e lineares com menor resiliência e grande exportação de biomassa.",
        "distratores": [
            "Aumento da taxa de fixação de carbono fotossintético por hectare em mais de dez vezes.",
            "Eliminação irreversível de toda a radiação solar térmica que atinge o continente.",
            "Proliferação de carnívoros de ápice que passam a se alimentar exclusivamente de ar atmosférico.",
            "Transformação do gado bovino em organismos produtores que realizam fotossíntese foliar."
        ],
        "res": "- **Etapa 1:** Comparar a arquitetura ecológica: a floresta nativa abriga centenas de espécies com circuitos tróficos redundantes e estabilizadores, retendo biomassa e nutrientes no ciclo biogeoquímico.\n- **Etapa 2:** Analisar o impacto da pastagem monocultural: a conversão em gramínea-gado encurta drasticamente a cadeia (capim -> boi), tornando o ecossistema extremamente vulnerável a pragas, secas e dependente de insumos artificiais para evitar erosão."
    },
    {
        "enunciado": "Considere o fenômeno da 'magnificação trófica invertida' que alguns pesquisadores associam teoricamente ao fluxo de energia. Por que a energia útil disponível diminui a cada nível trófico enquanto a concentração de poluentes persistentes aumenta no mesmo sentido ascendente da cadeia alimentar?",
        "correta": "Porque a energia é dissipada continuamente na forma de calor metabólico não reciclável (2ª Lei da Termodinâmica), enquanto os poluentes lipossolúveis persistem e não são degradados nem excretados.",
        "distratores": [
            "Porque os poluentes realizam fotossíntese espontânea multiplicando sua massa dentro das células dos carnívoros.",
            "Porque a energia solar é destruída por enzimas gástricas de decompositores bacterianos da lama.",
            "Porque os carnívoros de ápice ingerem menos alimento total do que os produtores em toda a sua vida.",
            "Porque a 1ª Lei da Termodinâmica proíbe que metais pesados permaneçam em animais terrestres."
        ],
        "res": "- **Etapa 1:** Compreender a física da energia: em cada salto trófico, cerca de 90% da energia útil é perdida como calor entrópico respiratório, resultando em menor biomassa sustentável nos níveis superiores.\n- **Etapa 2:** Compreender a química do poluente: como a substância tóxica não é biodegradável nem solúvel em água (não sai na urina), ela acumula-se no tecido adiposo; para obter sua cota calórica, o carnívoro de topo ingere centenas de presas já contaminadas, concentrando a toxina em um volume menor de biomassa corpórea."
    },
    {
        "enunciado": "Em um lago alpino límpido e oligotrófico, a biomassa de fitoplâncton foi medida em 8 g/m² e a de zooplâncton herbívoro em 12 g/m² durante a primavera. Sabendo que o fitoplâncton tem um tempo de geração de apenas 2 dias e o zooplâncton de 30 dias, como se demonstra que essa aparente inversão de biomassa respeita as leis da bioenergética?",
        "correta": "A produtividade e taxa de turnover do fitoplâncton ao longo de um mês superam largamente a demanda do zooplâncton, mantendo a pirâmide de energia estritamente ereta.",
        "distratores": [
            "O zooplâncton absorve calor geotérmico do fundo do lago transformando minerais em lipídios.",
            "O fitoplâncton alimenta-se dos cadáveres de peixes carnívoros que caem no fundo de pedra.",
            "A água fria alpina suspende as leis da termodinâmica permitindo energia infinita e estática.",
            "O zooplâncton possui número ímpar de cromossomos celulares diploides em suas mitocôndrias."
        ],
        "res": "- **Etapa 1:** Analisar a discrepância temporal entre estoque (biomassa instantânea) e taxa (produtividade): 8 g/m² de fitoplâncton que se renovam a cada 2 dias produzem 120 g/m² de nova biomassa em 30 dias.\n- **Etapa 2:** Comparar com a demanda do consumidor: a biomassa do zooplâncton (12 g/m²) é mantida por esse fluxo contínuo de alta velocidade de geração; logo, na dimensão temporal contínua da energia (kcal/m²/ano), os produtores geram muito mais energia do que os consumidores, preservando a pirâmide de energia estritamente ereta."
    },
    {
        "enunciado": "A acidificação de corpos d'água doces provocada por drenagem ácida de mineração eleva a solubilidade de íons de alumínio livre (Al³⁺). Em uma bacia hidrográfica contaminada, verificou-se que peixes carnívoros de topo apresentavam mortalidade por asfixia branquial. Em termos ecotoxicológicos, o mecanismo direto associado a esse óbito é:",
        "correta": "Precipitação de complexos de alumínio no epitélio branquial com hipersecreção de muco, bloqueando fisicamente as trocas gasosas com a água.",
        "distratores": [
            "Consumo direto de todas as moléculas de oxigênio gasoso da atmosfera pelos íons de ferro.",
            "Transformação dos peixes carnívoros em plantas autotróficas que realizam fotossíntese lítica.",
            "Inibição completa da replicação semiconservativa do DNA dos girinos em fase aquática.",
            "Quebra do forame magno na base do crânio provocada pela ingestão de rochas sedimentares."
        ],
        "res": "- **Etapa 1:** Analisar a geoquímica do alumínio em pH ácido: em águas ácidas (pH < 5,0), o alumínio insolúvel solubiliza-se na forma altamente reativa e tóxica de Al³⁺.\n- **Etapa 2:** Analisar a fisiologia respiratória: ao entrar em contato com o microambiente branquial mais alcalino, o alumínio precipita sobre os filamentos branquiais, estimulando produção massiva de muco protetor que sufoca o animal por impedir a difusão do oxigênio para o sangue."
    },
    {
        "enunciado": "Um ecólogo de campo investigou três espécies de pássaros insetívoros que habitam coníferas na América do Norte (gênero Setophaga). Ele observou que a espécie A forrageia exclusivamente na ponta externa dos galhos superiores, a espécie B na parte média da copa e a espécie C no tronco e base dos ramos. Essa clássica pesquisa de Robert MacArthur (1958) comprovou que:",
        "correta": "A subdivisão fina do micro-habitat permite a coexistência estável de espécies simpátricas congenéricas que possuem dietas semelhantes.",
        "distratores": [
            "A competição interespecífica leva compulsoriamente à extinção de todas as espécies de coníferas da floresta.",
            "Pássaros insetívoros não dependem de alimento para manter sua temperatura corporal endotérmica.",
            "O nicho fundamental de cada espécie é exatamente idêntico ao seu hábitat geográfico macroscópico.",
            "As três espécies formam uma única população mendeliana que realiza cruzamentos ao acaso."
        ],
        "res": "- **Etapa 1:** Identificar o dilema competitivo inicial: aparentemente, as três espécies comiam insetos semelhantes na mesma floresta, o que sugeriria violação do princípio de exclusão competitiva.\n- **Etapa 2:** Concluir pela partição de micro-hábitat: MacArthur mapeou que cada espécie ocupa uma zona geométrica estrita da árvore; essa sutil especialização espacial divide os recursos e reduz a sobreposição de nichos, viabilizando a coexistência de espécies simpátricas."
    },
    {
        "enunciado": "Em uma teia alimentar marinha pelágica, avaliou-se que o nível trófico dos produtores (fitoplâncton) apresenta uma PPL de 50.000 kJ/m²/ano. A cadeia segue: Fitoplâncton -> Krill -> Baleia-azul. Se o krill aproveita 15% da energia do fitoplâncton e a baleia-azul aproveita 10% da energia do krill, qual é a quantidade de energia que atinge a população de baleias-azuis?",
        "correta": "750 kJ/m²/ano.",
        "distratores": [
            "5.000 kJ/m²/ano.",
            "7.500 kJ/m²/ano.",
            "75 kJ/m²/ano.",
            "1.500 kJ/m²/ano."
        ],
        "res": "- **Etapa 1:** Calcular a energia transferida para o krill: 15% de 50.000 kJ = 0,15 * 50.000 = 7.500 kJ/m²/ano.\n- **Etapa 2:** Calcular a energia transferida para as baleias-azuis: 10% de 7.500 kJ = 0,10 * 7.500 = 750 kJ/m²/ano. Cadeias curtas sustentam animais gigantescos porque o encurtamento trófico reduz o número de perdas por dissipação de calor."
    },
    {
        "enunciado": "A bioacumulação de chumbo inorgânico na fauna silvestre associada ao uso de munições de chumbo por caçadores causa saturnismo em aves de rapina (como condores). O principal órgão-alvo onde o chumbo se deposita cumulativamente mimetizando o mineral cálcio ao longo da vida da ave é:",
        "correta": "O tecido ósseo esquelético rígido.",
        "distratores": [
            "As penas primárias de voo das asas.",
            "O humor vítreo da cavidade ocular.",
            "A membrana plasmática dos eritrócitos maduros.",
            "A cutícula de quitina do bico córneo."
        ],
        "res": "- **Etapa 1:** Analisar a química toxicológica do chumbo: o cátion Pb²⁺ possui raio iônico e carga semelhantes aos do cátion Ca²⁺, enganando os transportadores celulares.\n- **Etapa 2:** Compreender a deposição tecidual: o chumbo é incorporado na matriz mineral da hidroxiapatita dos ossos, permanecendo estocado por décadas e sendo liberado lentamente no sangue em períodos de estresse ou postura de ovos, provocando neurotoxicidade crônica."
    },
    {
        "enunciado": "Em uma comunidade ecológica em regeneração secundária após corte raso de mata, qual é a trajetória esperada para a relação Produtividade Bruta / Respiração Total (P/R) e para a biomassa total ao longo da sucessão ecológica em direção ao clímax?",
        "correta": "A relação P/R é inicialmente maior que 1 (P/R > 1) e aproxima-se progressivamente de 1 (P/R = 1) no clímax, enquanto a biomassa total cresce até atingir estabilidade.",
        "distratores": [
            "A relação P/R permanece menor que zero em todos os estágios e a biomassa é totalmente destruída por fungos.",
            "A relação P/R é igual a 10 no clímax e a biomassa cai para níveis inferiores ao da fase inicial.",
            "A respiração celular diminui de intensidade tornando-se nula no estado de floresta madura clímax.",
            "A fotossíntese bruta é compulsoriamente substituída por quimiossíntese microbiana no solo."
        ],
        "res": "- **Etapa 1:** Analisar os estágios pioneiros (ecese e seral): a produção excede a respiração total do sistema (P/R > 1), gerando excedente de biomassa líquida que acumula madeira, folhas e solo.\n- **Etapa 2:** Analisar o estado clímax maduro: a biomassa acumulada atinge o patamar máximo estável, e a respiração total de todos os seres vivos (autótrofos, heterótrofos e decompositores) consome praticamente toda a produção bruta: P/R ≈ 1."
    },
    {
        "enunciado": "O ecólogo Charles Elton observou que carnívoros de ápice são necessariamente escassos em número quando comparados aos herbívoros da mesma savana. Sob a perspectiva da ecologia quantitativa, essa assimetria populacional é consequência mandatória de:",
        "correta": "A degradação entrópica contínua de energia ao longo de cada elo da cadeia alimentar (segunda lei da termodinâmica).",
        "distratores": [
            "Mutações cromossômicas periódicas que esterilizam noventa por cento dos filhotes carnívoros.",
            "A preferência voluntária das fêmeas de predadores por terem no máximo um descendente por década.",
            "A escassez intencional de oxigênio molecular provocada pela respiração dos animais herbívoros.",
            "A destruição dos ribossomos dos predadores por enzimas presentes na água da chuva de verão."
        ],
        "res": "- **Etapa 1:** Compreender a física da transferência de calor: a cada transformação biológica meiótica ou celular de energia, parte da energia dissipa-se em entropia não aproveitável.\n- **Etapa 2:** Aplicar à ecologia trófica: como apenas uma pequena fração (~10%) atinge o degrau seguinte, a base precisa sustentar massas gigantescas de herbívoros para manter uma densidade viável mínima de predadores de topo, conformando a clássica pirâmide de números e de energia."
    },
    {
        "enunciado": "Em um manguezal tropical sujeito a despejo de efluentes industriais ricos em zinco solúvel, verificou-se que caranguejos-uçá alimentavam-se de folhas de mangue caídas e detritos bacterianos. Análises laboratoriais revelaram que os teores de zinco nos caranguejos eram menores do que na água e nos sedimentos do mangue. Essa observação científica é explicada pelo fato de que:",
        "correta": "O zinco é um micronutriente essencial regulado fisiologicamente por excreção ativa e proteínas sequestradoras (metalotioneínas), não sofrendo biomagnificação nesse sistema.",
        "distratores": [
            "Os caranguejos realizam fotossíntese e transmutam átomos de zinco em moléculas de glicose pura.",
            "O zinco é um gás volátil que se evapora instantaneamente do trato gastrointestinal de crustáceos.",
            "Os caranguejos não possuem células eucarióticas, sendo organismos acelulares imunes à toxicidade.",
            "O esqueleto calcário dos crustáceos repele magneticamente todos os metais de transição da água."
        ],
        "res": "- **Etapa 1:** Diferenciar metais essenciais de contaminantes xenobióticos persistentes: ao contrário do mercúrio e do DDT (lipossolúveis e persistentes), o zinco é oligoelemento biológico essencial regulado homeostaticamente.\n- **Etapa 2:** Analisar a fisiologia de excreção: os caranguejos possuem mecanismos celulares eficientes (indução de metalotioneínas e excreção branquial/fecal) que evitam a retenção tóxica cumulativa, impedindo a biomagnificação trófica ascendente."
    },
    {
        "enunciado": "A introdução acidental do mexilhão-dourado (Limnoperna fortunei), uma espécie exótica invasora originária da Ásia, nas bacias hidrográficas brasileiras provocou alterações graves nas teias tróficas aquáticas porque:",
        "correta": "Sua capacidade descomunal de filtração removeu maciçamente o fitoplâncton da coluna d'água, privando peixes nativos e zooplâncton de alimento e alterando a transparência da água.",
        "distratores": [
            "O mexilhão caça ativamente grandes peixes carnívoros utilizando espinhos venenosos na concha.",
            "A espécie consome todo o oxigênio gasoso da atmosfera provocando seca extrema nas lagoas fluviais.",
            "Os mexilhões transformam-se em algas microscópicas que realizam fotossíntese no leito rochoso.",
            "A invasão bloqueou a divisão celular por mitose em todos os anfíbios e quelônios do Pantanal."
        ],
        "res": "- **Etapa 1:** Compreender a ecologia trófica do invasor: o mexilhão-dourado atua como potente filtrador suspensívoro colonial sem competidores e predadores eficientes nas águas nacionais.\n- **Etapa 2:** Analisar o impacto na teia: ao filtrar dezenas de litros de água por dia, remove a base dos produtores primários (fitoplâncton), quebrando as teias alimentares nativas e entupindo tubulações e turbinas de usinas hidrelétricas."
    },
    {
        "enunciado": "Em um campo de cultivo de arroz irrigado por inundação, mediu-se que as bactérias metanogênicas que habitam o lodo anóxico das raízes consomem 15% do carbono orgânico excretado pelas plantas. A atividade dessas bactérias anaeróbicas integra a teia alimentar funcional como:",
        "correta": "Decompositores anaeróbicos estritos que fecham o ciclo do carbono liberando gás metano (CH4) para a atmosfera.",
        "distratores": [
            "Produtores primários fotossintetizantes que liberam grandes volumes de gás oxigênio líquido.",
            "Consumidores secundários carnívoros que predam ativamente larvas de libélulas no espelho d'água.",
            "Parasitas intracelulares obrigatórios que destroem as clorofilas foliares de monocotiledôneas.",
            "Organismos que realizam síntese de nitrogênio inorgânico por fusão nuclear biológica celular."
        ],
        "res": "- **Etapa 1:** Analisar o nicho funcional das arqueias e bactérias metanogênicas: vivem em sedimentos submersos anóxicos onde a respiração aeróbica é impossibilitada pela falta de O2.\n- **Etapa 2:** Integrar à ciclagem trófica: atuam como decompositores terminais anaeróbicos, convertendo ácidos orgânicos simples e hidrogênio em metano gasoso (CH4), conectando o fluxo de energia biótico à dinâmica biogeoquímica atmosférica."
    },
    {
        "enunciado": "Em uma análise de bioenergética trófica comparativa entre dois ecossistemas adjacentes (um lago temperado e uma floresta de coníferas), constatou-se que a razão Consumo de Herbívoros / Produtividade Primária Líquida (CH/PPL) foi de 60% no lago e de apenas 3% na floresta. A principal razão anatômica e celular que explica essa discrepância radical é:",
        "correta": "A presença massiva de tecidos lenhosos ricos em celulose e lignina de difícil digestão nas árvores florestais, contra a biomassa celular do fitoplâncton aquático facilmente digerível.",
        "distratores": [
            "A incapacidade dos herbívoros da floresta de realizarem mastigação por ausência de mandíbulas.",
            "O fato de a água do lago conter enzimas digestivas secretadas por peixes carnívoros nadadores.",
            "A proibição evolutiva de que insetos terrestres consumam folhas verdes durante o outono seco.",
            "A ausência de cloroplastos nas células das árvores coníferas da floresta temperada madura."
        ],
        "res": "- **Etapa 1:** Avaliar a bioquímica das plantas terrestres: grande parte da biomassa de uma floresta é composta por madeira de sustentação (lignina e celulose rígida), tecidos com baixa palatabilidade que desviam a maior parte da PPL para a cadeia de detritos (~97%).\n- **Etapa 2:** Avaliar o fitoplâncton aquático: algas unicelulares quase não têm tecidos de sustentação estrutural, sendo compostas quase que inteiramente por protoplasma e proteínas facilmente assimiláveis por herbívoros, permitindo que a cadeia de herbivoria consuma diretamente até 60% ou mais da PPL."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Conceitos Fundamentais em Ecologia, Hábitat versus Nicho Ecológico, Cadeias e Teias Tróficas, Fluxo Unidirecional de Energia, Pirâmides Ecológicas e Biomagnificação Trófica"')
    linhas.append('ebook_fonte: "em-bio-c56-obj1-ecologia-conceitos-fundamentais-cadeias-teias.md"')
    linhas.append('habilidades: "EM13CNT202, EM13CNT206, EM13CNT301"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Banco de Exercícios — Ecologia Fundamental: Cadeias, Teias, Energia e Pirâmides")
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

        objeto = "Ecologia Fundamental: Cadeias, Teias, Fluxo de Energia, Pirâmides e Biomagnificação"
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
    linhas.append("1. AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. *Biologia Moderna*. 1. ed. São Paulo: Moderna, 2016.")
    linhas.append("2. BEGON, Michael; TOWNSEND, Colin R.; HARPER, John L. *Ecologia: De Indivíduos a Ecossistemas*. 4. ed. Porto Alegre: Artmed, 2007.")
    linhas.append("3. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("4. LOPES, Sônia; ROSSO, Sergio. *Bio: Volume Único*. 3. ed. São Paulo: Saraiva, 2016.")
    linhas.append("5. ODUM, Eugene P.; BARRETT, Gary W. *Fundamentos de Ecologia*. 5. ed. São Paulo: Cengage Learning, 2011.")
    linhas.append("6. RICKLEFS, Robert E. *A Economia da Natureza*. 6. ed. Rio de Janeiro: Guanabara Koogan, 2010.")

    return "\n".join(linhas)

def auditar_qualidade():
    print("[INFO] Executando auditoria prévia de qualidade...")
    assert len(raw_questoes) == 60, f"Total de questões deve ser 60, mas obteve {len(raw_questoes)}"

    # Verificar comprimentos
    for i, q in enumerate(raw_questoes):
        num = i + 1
        if len(q["enunciado"]) > 500:
            print(f"[ALERTA] Enunciado Q{num} tem {len(q['enunciado'])} caracteres (> 500)!")
        if len(q["correta"]) > 250:
            print(f"[ALERTA] Correta Q{num} tem {len(q['correta'])} caracteres (> 250)!")
        for d in q["distratores"]:
            if len(d) > 250:
                print(f"[ALERTA] Distrator Q{num} tem {len(d)} caracteres (> 250)!")

        # Scaffolding em difíceis
        if num >= 41:
            if "- **Etapa 1:**" not in q["res"] or "- **Etapa 2:**" not in q["res"]:
                print(f"[FALHA] Q{num} difícil sem scaffolding de duas etapas!")

    # Verificar similaridade pairwise
    enunciados = [q["enunciado"] for q in raw_questoes]
    max_sim = 0
    par_max = ()
    for i in range(len(enunciados)):
        for j in range(i + 1, len(enunciados)):
            sim = difflib.SequenceMatcher(None, enunciados[i], enunciados[j]).ratio()
            if sim > max_sim:
                max_sim = sim
                par_max = (i + 1, j + 1)
    print(f"[INFO] Maior similaridade entre enunciados: {max_sim*100:.1f}% (Par Q{par_max[0]} vs Q{par_max[1]})")
    if max_sim > 0.60:
        print(f"[ALERTA] Similaridade pairwise de {max_sim*100:.1f}% excede 60%!")

def main():
    auditar_qualidade()

    conteudo_md = gerar_markdown()
    caminho_draft = r"C:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_bio_em_c56.md"
    caminho_final = r"content/medio/volume-unico/biologia/cap-56-ecologia-conceitos-fundamentais-cadeias-teias/ebooks/em-bio-c56-obj1-ecologia-conceitos-fundamentais-cadeias-teias-exercicios.md"

    with open(caminho_draft, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho temporário gerado em: {caminho_draft}")

    cmd = [
        sys.executable,
        r"C:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\validador_educamob.py",
        caminho_draft,
        caminho_final
    ]

    print("[INFO] Executando validador_educamob.py...")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print("[ERRO STDERR]", res.stderr)

    if res.returncode == 0:
        print("[SUCESSO] Capítulo 56 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    main()

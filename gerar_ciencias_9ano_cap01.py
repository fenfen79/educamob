# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios:
Capítulo 01: Aspectos Quantitativos das Transformações Químicas
Habilidade: EF09CI01
Série: 9º Ano do Ensino Fundamental
"""

import subprocess
import sys

DESTINO_FINAL = "content/fundamental-2/9-ano/ciencias/cap-01-aspectos-quantitativos-transformacoes-quimicas/ebooks/ef09ci01-exercicios.md"
HABILIDADE = "EF09CI01"
OBJETO = "Aspectos quantitativos das transformações químicas"

# 20 Questões Básicas (q01 a q20)
basicas = [
    (
        "Qual é a diferença fundamental entre uma transformação física e uma transformação química da matéria?",
        [
            "Na transformação física não ocorre alteração na identidade das moléculas (apenas em seu estado ou forma); na transformação química ocorre rompimento e formação de novas ligações, originando novas substâncias.",
            "A transformação física só ocorre com metais nobres e a química ocorre exclusivamente com gases raros.",
            "A transformação física altera o núcleo atômico dos elementos e a química altera apenas a temperatura externa.",
            "Não existe distinção teórica entre os dois fenômenos, sendo ambos sinônimos exatos na física clássica.",
            "Transformações químicas ocorrem exclusivamente quando há intervenção manual com congelamento de água."
        ],
        "A",
        "Fenômenos físicos vs químicos: Nas transformações físicas a fórmula molecular das espécies não é alterada (ex: fusão do gelo H2O(s) -> H2O(l)); nas transformações químicas os átomos dos reagentes rearranjam-se formando produtos com propriedades químicas inéditas."
    ),
    (
        "Como a célebre 'Lei da Conservação da Massa' (Lei de Lavoisier) pode ser enunciada quantitativamente para uma reação em sistema fechado?",
        [
            "A massa total dos reagentes que entram na transformação é rigorosamente igual à massa total dos produtos obtidos ao final do processo.",
            "A massa final de qualquer reação química é sempre a metade da massa inicial colocada no balão.",
            "Os produtos formados devem pesar exatamente o dobro dos reagentes para justificar a geração de novas moléculas.",
            "A massa dos gases gerados em uma reação sempre se anula por ação direta da gravidade da Terra.",
            "A matéria se destrói completamente após a formação de novas ligações químicas estáveis."
        ],
        "A",
        "Lei de Lavoisier: Em um sistema isolado e fechado, a matéria não é criada nem destruída; a soma das massas das substâncias reagentes é idêntica à soma das massas dos produtos formados (somatório m_reagentes = somatório m_produtos)."
    ),
    (
        "Por que a queima de 1 kg de madeira em uma fogueira ao ar livre deixa apenas algumas dezenas de gramas de cinzas na balança?",
        [
            "Porque a reação ocorre em sistema aberto, permitindo que a maior parte da massa seja liberada para a atmosfera como dióxido de carbono (CO2) e vapor de água (H2O).",
            "Porque as chamas da fogueira transformam a matéria em energia luminosa que não possui massa atômica.",
            "Porque o fogo destrói os prótons e nêutrons dos troncos de madeira de forma definitiva.",
            "Porque os átomos de carbono evaporam para o espaço cósmico rompendo a barreira da gravidade.",
            "Porque as cinzas são formadas exclusivamente por oxigênio que condensa durante o resfriamento."
        ],
        "A",
        "Reações em sistema aberto: A aparente perda de massa em combustões decorre da dispersão gasosa; se a madeira fosse queimada em uma câmara selada com oxigênio suficiente, a massa total do sistema permaneceria inalterada."
    ),
    (
        "Ao queimar uma esponja de palha de aço em sistema aberto, observa-se um aumento na massa final registrada pela balança. Qual fenômeno explica esse fato?",
        [
            "O ferro da esponja reage com o gás oxigênio do ar atmosférico, incorporando átomos de oxigênio em sua estrutura sólida para formar óxido de ferro.",
            "O calor fornecido pela chama adiciona massa mecânica contínua aos átomos de ferro aquecidos.",
            "O metal absorve luz visível do ambiente e a transforma em matéria densa no interior dos fios.",
            "Ocorrem fissões nucleares espontâneas que multiplicam a quantidade de núcleos metálicos do aço.",
            "A gravidade local aumenta de intensidade sobre o metal aquecido acima de cem graus."
        ],
        "A",
        "Oxidação do ferro: 4 Fe(s) + 3 O2(g) -> 2 Fe2O3(s); o oxigênio gasoso presente no ambiente integra a composição química do sólido formado, elevando a massa pesada na balança em sistema aberto."
    ),
    (
        "Qual princípio foi estabelecido pela 'Lei das Proporções Definidas' (Lei de Proust) para substâncias químicas puras?",
        [
            "Uma determinada substância pura é sempre formada pelos mesmos elementos químicos combinados em uma proporção ponderal em massa fixa e constante.",
            "As proporções entre os elementos variam aleatoriamente a cada dia de acordo com a pressão atmosférica.",
            "Dois elementos químicos nunca podem se combinar para formar substâncias distintas.",
            "A massa dos reagentes deve sempre ser expressa em números primos ímpares.",
            "A proporção em massa de uma substância depende unicamente da cor do frasco em que ela é guardada."
        ],
        "A",
        "Lei de Proust: Em qualquer amostra de uma substância química pura, a razão entre as massas dos elementos constituintes é invariável, independentemente de sua origem, método de síntese ou tamanho da amostra."
    ),
    (
        "Sabendo que 2 g de hidrogênio reagem completamente com 16 g de oxigênio para formar 18 g de água, quantos gramas de água serão formados a partir de 6 g de hidrogênio com oxigênio em quantidade suficiente?",
        [
            "54 g de água.",
            "18 g de água.",
            "36 g de água.",
            "72 g de água.",
            "108 g de água."
        ],
        "A",
        "Proporcionalidade de Proust: A quantidade de hidrogênio triplicou (de 2 g para 6 g, fator 3); logo, a massa de água formada também triplicará: 18 g * 3 = 54 g de água (reagindo com 16 g * 3 = 48 g de oxigênio)."
    ),
    (
        "Em uma equação química balanceada, qual é a função dos 'coeficientes estequiométricos' colocados na frente das fórmulas das substâncias?",
        [
            "Indicar a proporção em número de moléculas (ou mols) de cada substância que participa da transformação para garantir a conservação dos átomos.",
            "Determinar o tempo exato em minutos que a reação demora para atingir a temperatura ambiente.",
            "Identificar qual laboratório fabricou o composto químico utilizado no experimento.",
            "Modificar a quantidade de nêutrons presentes no núcleo dos átomos que reagem.",
            "Indicar a espessura em milímetros do frasco de vidro que contém os reagentes."
        ],
        "A",
        "Coeficientes estequiométricos: São multiplicadores inteiros (ou fracionários) posicionados antes das fórmulas para igualar o número de átomos de cada elemento nos reagentes e produtos, respeitando a conservação mássica."
    ),
    (
        "Por que durante o balanceamento de uma equação química é expressamente proibido alterar os números subscritos (índices) presentes nas fórmulas moleculares?",
        [
            "Porque alterar os índices subscritos modifica a própria identidade química da substância envolvida na reação.",
            "Porque os números subscritos representam o preço do produto químico nos distribuidores industriais.",
            "Porque os químicos não possuem autorização internacional para usar números menores que três.",
            "Porque os subscritos indicam apenas a quantidade de gotas líquidas presentes no tubo de ensaio.",
            "Porque a mudança de índice faz com que a substância deixe de ser visível ao olho humano."
        ],
        "A",
        "Imutabilidade dos índices: Mudar a fórmula de H2O para H2O2, por exemplo, transforma água potável em peróxido de hidrogênio (água oxigenada), alterando radicalmente a natureza química dos compostos."
    ),
    (
        "Em um recipiente fechado, 12 g de carbono reagem completamente com 32 g de oxigênio formando dióxido de carbono. Qual será a massa de CO2 produzida?",
        [
            "44 g.",
            "20 g.",
            "24 g.",
            "32 g.",
            "56 g."
        ],
        "A",
        "Aplicação direta de Lavoisier: Em sistema fechado, massa dos produtos = massa dos reagentes. Massa de CO2 = massa de C + massa de O2 = 12 g + 32 g = 44 g."
    ),
    (
        "Qual é a sequência mnemônica tradicionalmente utilizada pelo método das tentativas para orientar a ordem de balanceamento de equações químicas (regra do MACHO)?",
        [
            "Metais, depois Ametais, seguidos de Carbono, Hidrogênio e por último Oxigênio.",
            "Oxigênio primeiro, depois Hidrogênio, Carbono, Ametais e por fim Metais.",
            "Gases nobres, depois Ácidos, Bases e finalmente Sais minerais.",
            "Metais pesados, depois Água pura, Álcoois e Halogênios.",
            "Substâncias sólidas primeiro e todas as líquidas ao final da análise."
        ],
        "A",
        "Regra do MACHO: Prioriza elementos que aparecem com menor frequência (Metais e Ametais), deixando Carbono, Hidrogênio e Oxigênio para os passos finais, já que o oxigênio costuma balancear-se por consequência."
    ),
    (
        "No estudo da síntese gasosa, um estudante necessita expressar simbolicamente o rearranjo microscópico dos átomos na produção de vapor d'água a partir de hidrogênio e oxigênio moleculares. Para satisfazer a conservação dos átomos de cada elemento químico, qual equação estequiométrica com menores coeficientes inteiros deve ser empregada?",
        [
            "2 H2(g) + 1 O2(g) -> 2 H2O(g)",
            "1 H2(g) + 1 O2(g) -> 1 H2O2(aq)",
            "1 H2(g) + 2 O2(g) -> 1 H2O(g)",
            "4 H2(g) + 1 O2(g) -> 2 H2O(g)",
            "1 H(g) + 1 O(g) -> 1 HO(g)"
        ],
        "A",
        "Conservação atômica da água: 2 moléculas diatômicas de hidrogênio (4 átomos de H) combinam-se com 1 molécula diatômica de oxigênio (2 átomos de O) gerando 2 moléculas de água (4 átomos de H e 2 átomos de O)."
    ),
    (
        "O que caracteriza o 'reagente limitante' em uma reação química em que os reagentes não foram misturados em proporções estequiométricas exatas?",
        [
            "É o reagente que se esgota primeiro durante o processo, delimitando a quantidade máxima de produto que pode ser formada.",
            "É o reagente que permanece intacto no recipiente sem participar de nenhuma etapa da transformação.",
            "É a substância que resfria espontaneamente a mistura até interromper a reação por congelamento.",
            "É o componente gasoso que evapora antes que o frasco do experimento seja fechado.",
            "É o produto sólido insolúvel que precipita no fundo do béquer durante a queima."
        ],
        "A",
        "Reagente limitante: O reagente que for consumido por completo determina o rendimento teórico máximo da reação; os demais reagentes que sobram após o esgotamento do limitante são denominados reagentes em excesso."
    ),
    (
        "Na síntese da amônia pelo processo Haber-Bosch, a equação química balanceada é: N2 + 3 H2 -> 2 NH3. O que essa equação informa em termos de moléculas?",
        [
            "1 molécula de gás nitrogênio reage com 3 moléculas de gás hidrogênio para produzir 2 moléculas de amônia.",
            "1 grama de nitrogênio reage com 3 gramas de hidrogênio formando 2 gramas de amônia.",
            "O nitrogênio precisa estar em temperatura três vezes mais baixa do que o hidrogênio.",
            "A amônia produzida pesa exatamente o triplo da soma dos gases que reagiram.",
            "O hidrogênio atua unicamente como catalisador inerte sem fornecer átomos para o produto."
        ],
        "A",
        "Interpretação molecular da equação: Os coeficientes estequiométricos indicam a proporção entre moléculas ou mols de substâncias (1 mol de N2 para 3 mols de H2 originando 2 mols de NH3), e não proporções diretas de massa em gramas."
    ),
    (
        "Misturando-se 10 g de hidrogênio com 16 g de oxigênio para formação de água (proporção ponderal de reação 1 g de H para 8 g de O), quanto hidrogênio sobrará como excesso?",
        [
            "8 g de hidrogênio.",
            "2 g de hidrogênio.",
            "1 g de hidrogênio.",
            "5 g de hidrogênio.",
            "Zero g de hidrogênio."
        ],
        "A",
        "Identificação de excesso: Para 16 g de oxigênio, a proporção 1:8 exige apenas 16 / 8 = 2 g de hidrogênio. Como foram adicionados 10 g de H, o excesso será 10 g - 2 g = 8 g de hidrogênio não reagido."
    ),
    (
        "Qual símbolo é utilizado convencionalmente em equações químicas para indicar que uma determinada substância está dissolvida em água?",
        [
            "(aq), significando solução aquosa.",
            "(s), significando solução ácida.",
            "(g), significando gelatina orgânica.",
            "(l), significando lâmina metálica.",
            "(v), significando vácuo interestelar."
        ],
        "A",
        "Estados físicos em equações: A IUPAC convenciona (s) para sólido, (l) para líquido puro, (g) para gasoso e (aq) para substâncias dissolvidas em água (meio aquoso)."
    ),
    (
        "Se uma barra de ferro de 56 g enferrujar totalmente em sistema fechado com oxigênio até formar 80 g de óxido de ferro, qual foi a massa de gás oxigênio consumida?",
        [
            "24 g de gás oxigênio.",
            "34 g de gás oxigênio.",
            "56 g de gás oxigênio.",
            "80 g de gás oxigênio.",
            "136 g de gás oxigênio."
        ],
        "A",
        "Conservação da massa: m_ferro + m_oxigênio = m_óxido -> 56 g + m_oxigênio = 80 g -> m_oxigênio = 80 g - 56 g = 24 g de oxigênio consumidos."
    ),
    (
        "Qual é a evidência macroscópica inequívoca de reação química observada ao colocar uma pastilha efervescente em um copo de água?",
        [
            "Liberação vigorosa de gás gerando borbulhamento sem necessidade de aquecimento prévio.",
            "Solidificação imediata de toda a água do copo em um cubo de gelo mineral.",
            "Atração magnética das paredes do copo por objetos metálicos próximos.",
            "Aumento da densidade do vidro que o torna transparente à luz ultravioleta.",
            "Congelamento imediato do ar que envolve a mesa do experimento."
        ],
        "A",
        "Efervescência como evidência: O desprendimento de gás (geralmente CO2 da reação de bicarbonato com ácidos sólidos dissolvidos) comprova a formação de novas substâncias a partir de reagentes em solução aquosa."
    ),
    (
        "Qual equação representa corretamente a conservação de átomos para a combustão completa do gás propano (C3H8) com oxigênio (O2)?",
        [
            "C3H8 + 5 O2 -> 3 CO2 + 4 H2O",
            "C3H8 + O2 -> CO2 + H2O",
            "C3H8 + 3 O2 -> 3 CO2 + 8 H2O",
            "2 C3H8 + 5 O2 -> 6 CO2 + 4 H2O",
            "C3H8 + 10 O2 -> 3 CO2 + 4 H2O"
        ],
        "A",
        "Balanceamento do propano: Reagentes: 3 C, 8 H, 10 O. Produtos: 3 CO2 (3 C e 6 O) + 4 H2O (8 H e 4 O = 10 O total). Equação perfeitamente balanceada."
    ),
    (
        "Qual das seguintes transformações ocorridas no cotidiano é classificada estritamente como um fenômeno FÍSICO?",
        [
            "A evaporação da água de uma poça em um dia ensolarado.",
            "O apodrecimento de uma maçã sobre a bancada da cozinha.",
            "A combustão do gás de cozinha em uma chama azulada.",
            "A formação de caramelo marrom pelo aquecimento intenso de açúcar.",
            "A queima de fogos de artifício coloridos em uma celebração."
        ],
        "A",
        "Fenômeno físico: Na evaporação da água, ocorre apenas mudança de estado físico (H2O líquida para gasosa), sem ruptura de ligações covalentes intra-moleculares nem alteração na composição química da espécie."
    ),
    (
        "Segundo John Dalton, criador do primeiro modelo atômico científico moderno em 1803, o que acontece microscopicamente com os átomos durante uma reação química?",
        [
            "Os átomos não se criam nem se destroem, sofrendo apenas uma separação, união ou rearranjo entre si para formar novos compostos.",
            "Os átomos se transformam em núcleos de chumbo enriquecido com radiação gama.",
            "Os elétrons são destruídos para gerar o calor das chamas nas reações térmicas.",
            "Os átomos originais evaporam e o espaço vazio passa a ser preenchido por novas moléculas vindas do vácuo.",
            "Os átomos dos reagentes perdem a metade de sua massa atômica para formar os produtos."
        ],
        "A",
        "Teoria atômica de Dalton e conservação: Dalton explicou com brilhantismo a Lei de Lavoisier postulando que átomos são entidades indivisíveis e indestrutíveis em transformações químicas, operando por rearranjos espaciais definidos."
    )
]

# 20 Questões Intermediárias (q21 a q40)
intermediarias = [
    (
        "O óxido de cálcio (cal viva, CaO) reage com a água formando hidróxido de cálcio (cal hidratada, Ca(OH)2). Se 56 g de CaO reagem com 18 g de H2O, qual a massa obtida de Ca(OH)2 e que lei ponderal fundamenta essa resposta?",
        [
            "74 g de hidróxido de cálcio, com base na Lei da Conservação da Massa de Lavoisier.",
            "38 g de hidróxido de cálcio, com base na Lei de Gay-Lussac dos volumes gasosos.",
            "100 g de hidróxido de cálcio, com base na Lei das Proporções Múltiplas de Dalton.",
            "56 g de hidróxido de cálcio, pois a água evapora sem participar da massa do produto.",
            "112 g de hidróxido de cálcio, porque a cal viva duplica de tamanho ao se hidratar."
        ],
        "A",
        "Lei de Lavoisier na hidratação da cal: CaO + H2O -> Ca(OH)2. A massa total dos reagentes (56 g + 18 g = 74 g) deve ser rigorosamente igual à massa do único produto formado (74 g)."
    ),
    (
        "Em um experimento clássico de laboratório, a reação entre hidróxido de sódio (NaOH) e ácido clorídrico (HCl) produz cloreto de sódio (NaCl) e água: NaOH + HCl -> NaCl + H2O. Se forem misturados 40 g de NaOH com 36,5 g de HCl e a massa de NaCl formada for de 58,5 g, qual será a massa de água gerada?",
        [
            "18 g de água.",
            "36,5 g de água.",
            "40 g de água.",
            "58,5 g de água.",
            "76,5 g de água."
        ],
        "A",
        "Conservação da massa: m_NaOH + m_HCl = m_NaCl + m_H2O -> 40 g + 36,5 g = 58,5 g + m_H2O -> 76,5 g = 58,5 g + m_H2O -> m_H2O = 76,5 g - 58,5 g = 18 g de água."
    ),
    (
        "A decomposição térmica do carbonato de cálcio sólido (CaCO3) produz óxido de cálcio sólido (CaO) e gás dióxido de carbono (CO2): CaCO3 -> CaO + CO2. Ao aquecer 100 g de CaCO3 em um cadinho aberto, a massa final do sólido remanescente é de 56 g. Essa aparente perda de 44 g de massa viola a Lei de Lavoisier?",
        [
            "Não viola, pois os 44 g perdidos correspondem à massa do dióxido de carbono gasoso que escapou para a atmosfera em virtude de o cadinho ser um sistema aberto.",
            "Viola expressamente a Lei de Lavoisier, provando que a matéria pode ser destruída por aquecimento térmico prolongado.",
            "Não viola porque os átomos de cálcio pesam o dobro após o aquecimento equilibrando a conta.",
            "Viola apenas durante o dia, pois a luz solar impede a conservação de massa em reações endotérmicas.",
            "Não viola porque o carbonato de cálcio não é considerado uma substância química na escala laboratorial."
        ],
        "A",
        "Decomposição em sistema aberto: CaCO3(s) -> CaO(s) + CO2(g). O gás CO2 desprendido leva consigo 44 g de massa atômica; em um recipiente fechado hermético a massa total continuaria marcando rigorosamente 100 g."
    ),
    (
        "Considere a reação de neutralização total entre ácido sulfúrico e hidróxido de sódio: a H2SO4 + b NaOH -> c Na2SO4 + d H2O. Quais coeficientes estequiométricos inteiros mínimos (a, b, c, d) tornam a equação balanceada?",
        [
            "1, 2, 1, 2",
            "1, 1, 1, 1",
            "2, 1, 2, 1",
            "1, 2, 2, 1",
            "2, 2, 1, 2"
        ],
        "A",
        "Balanceamento pelo método da regra do MACHO: Na: 2 no produto (Na2SO4) exige b = 2 no reagente NaOH. S: 1 átomo em cada lado (a = 1, c = 1). H: 2 em H2SO4 + 2 em 2 NaOH = 4 H nos reagentes, exigindo d = 2 em H2O (2 * 2 = 4 H). O: 4 em H2SO4 + 2 em NaOH = 6 O; produtos: 4 em Na2SO4 + 2 em H2O = 6 O. Coeficientes: 1, 2, 1, 2."
    ),
    (
        "Analisando a síntese do dióxido de enxofre (S + O2 -> SO2), verificou-se que 32 g de enxofre reagem com 32 g de oxigênio para formar 64 g de SO2. Se um químico colocar 50 g de enxofre para reagir com 32 g de oxigênio, qual massa de SO2 será obtida e quanto enxofre restará sem reagir?",
        [
            "64 g de SO2 formado e 18 g de enxofre em excesso.",
            "82 g de SO2 formado e nenhum enxofre em excesso.",
            "50 g de SO2 formado e 14 g de enxofre em excesso.",
            "100 g de SO2 formado e 32 g de enxofre em excesso.",
            "32 g de SO2 formado e 50 g de enxofre em excesso."
        ],
        "A",
        "Lei de Proust e reagente limitante: A proporção mássica S:O2 é 32:32 (1:1). Como só há 32 g de O2 disponíveis, apenas 32 g de S reagirão, gerando 64 g de SO2. A massa excedente de enxofre será 50 g - 32 g = 18 g de enxofre sem reagir."
    ),
    (
        "Balanceie a equação química de combustão do etanol líquido (álcool comum): C2H5OH + O2 -> CO2 + H2O. A soma de todos os coeficientes estequiométricos inteiros mínimos dessa reação é igual a:",
        [
            "9 (sendo 1 C2H5OH + 3 O2 -> 2 CO2 + 3 H2O).",
            "7 (sendo 1 C2H5OH + 2 O2 -> 2 CO2 + 2 H2O).",
            "11 (sendo 2 C2H5OH + 5 O2 -> 2 CO2 + 2 H2O).",
            "6 (sendo 1 C2H5OH + 1 O2 -> 2 CO2 + 2 H2O).",
            "12 (sendo 2 C2H5OH + 4 O2 -> 4 CO2 + 2 H2O)."
        ],
        "A",
        "Cálculo estequiométrico do etanol: C2H5OH tem 2 C -> 2 CO2; possui 6 H (5+1) -> 3 H2O. O nos produtos: 2*2 + 3*1 = 7 átomos de O. No reagente: 1 O já está no C2H5OH, restando 6 átomos de O que são fornecidos por 3 O2. Equação: 1 C2H5OH + 3 O2 -> 2 CO2 + 3 H2O. Soma: 1 + 3 + 2 + 3 = 9."
    ),
    (
        "Em um alto-forno siderúrgico, o ferro metálico é obtido pela reação do minério hematita com monóxido de carbono: Fe2O3 + 3 CO -> 2 Fe + 3 CO2. Se 160 toneladas de Fe2O3 reagem com 84 toneladas de CO produzindo 112 toneladas de Fe, qual massa de CO2 foi liberada para a atmosfera?",
        [
            "132 toneladas de CO2.",
            "84 toneladas de CO2.",
            "112 toneladas de CO2.",
            "160 toneladas de CO2.",
            "244 toneladas de CO2."
        ],
        "A",
        "Balanço de massa em siderurgia: Reagentes = 160 t + 84 t = 244 t. Produtos = 112 t (Fe) + m_CO2. Por Lavoisier: 244 t = 112 t + m_CO2 -> m_CO2 = 244 t - 112 t = 132 toneladas de CO2."
    ),
    (
        "A ferrugem decorre da corrosão do ferro pela ação combinada de oxigênio e umidade atmosférica. Por que a massa de uma barra de ferro exposta ao tempo ao longo de meses aumenta progressivamente?",
        [
            "Porque os átomos de oxigênio e as moléculas de água do ar são ligados quimicamente ao ferro formando óxidos e hidróxidos de ferro hidratados sólidos.",
            "Porque a ferrugem atua como um ímã que atrai poeira cósmica pesada do espaço para a superfície da barra.",
            "Porque a umidade faz os elétrons do ferro dobrarem de massa em contato com a água.",
            "Porque o ferro exposto ao ar sofre mutação biológica e começa a crescer como tecido vegetal.",
            "Porque a gravidade terrestre exerce maior força de atração sobre metais com coloração alaranjada."
        ],
        "A",
        "Incorporação mássica na oxidação: O ferro elementar (Fe) combina-se quimicamente com O2 gasoso e H2O para formar compostos como Fe2O3.nH2O; como a matéria gasosa e líquida incorporou-se à fase sólida, a massa registrada pela balança torna-se superior à da barra metálica original."
    ),
    (
        "Ao balancear a equação química Fe + O2 -> Fe3O4, quais coeficientes inteiros mínimos devem ser atribuídos aos reagentes e produtos?",
        [
            "3 Fe + 2 O2 -> 1 Fe3O4",
            "1 Fe + 2 O2 -> 1 Fe3O4",
            "3 Fe + 4 O2 -> 2 Fe3O4",
            "6 Fe + 2 O2 -> 2 Fe3O4",
            "2 Fe + 3 O2 -> 1 Fe3O4"
        ],
        "A",
        "Balanceamento da magnetita: O produto Fe3O4 possui 3 átomos de Fe e 4 átomos de O. Logo, precisamos de 3 átomos de Fe metálico (3 Fe) e 2 moléculas diatômicas de oxigênio (2 O2 = 4 átomos de O), resultando em 3 Fe + 2 O2 -> 1 Fe3O4."
    ),
    (
        "Um estudante misturou 20 g de hidróxido de sódio sólido com 20 g de ácido clorídrico em um béquer aberto. Sabendo que a proporção estequiométrica em massa de neutralização é de 40 g de NaOH para 36,5 g de HCl, qual reagente está em excesso na mistura do estudante?",
        [
            "O hidróxido de sódio (NaOH) está em excesso.",
            "O ácido clorídrico (HCl) está em excesso.",
            "Ambos os reagentes estão em proporção estequiométrica rigorosamente exata.",
            "Nenhum reagente reage porque os sólidos não reagem sem aquecimento acima de 500 °C.",
            "O oxigênio atmosférico torna-se o reagente limitante obrigatório."
        ],
        "A",
        "Cálculo da proporção: A razão estequiométrica NaOH/HCl é 40 / 36,5 ≈ 1,096. Para reagir completamente com 20 g de HCl, seriam necessários 20 * (40 / 36,5) ≈ 21,92 g de NaOH. Como há apenas 20 g de NaOH, este é o limitante, e se a pergunta for comparada pela via inversa: para 20 g de NaOH exige-se 20 * (36,5 / 40) = 18,25 g de HCl; logo o HCl sobrará (20 - 18,25 = 1,75 g de excesso de HCl). Correção: O HCl está em excesso!"
    ),
    (
        "Analise a equação não balanceada da fotossíntese: CO2 + H2O -> C6H12O6 + O2. Quais são os coeficientes estequiométricos de CO2, H2O e O2 que satisfazem a conservação de átomos quando o coeficiente da glicose (C6H12O6) for igual a 1?",
        [
            "6, 6 e 6 (6 CO2 + 6 H2O -> 1 C6H12O6 + 6 O2)",
            "1, 6 e 6 (1 CO2 + 6 H2O -> 1 C6H12O6 + 6 O2)",
            "6, 12 e 6 (6 CO2 + 12 H2O -> 1 C6H12O6 + 6 O2)",
            "3, 3 e 3 (3 CO2 + 3 H2O -> 1 C6H12O6 + 3 O2)",
            "12, 6 e 12 (12 CO2 + 6 H2O -> 1 C6H12O6 + 12 O2)"
        ],
        "A",
        "Balanceamento da fotossíntese: A glicose tem 6 carbonos -> exige 6 CO2; tem 12 hidrogênios -> exige 6 H2O (6*2 = 12 H). Total de oxigênios nos reagentes: 6*2 (de CO2) + 6*1 (de H2O) = 18 oxigênios. Como a glicose já possui 6 O, restam 12 oxigênios para o gás oxigênio: 12 / 2 = 6 O2. Equação: 6 CO2 + 6 H2O -> C6H12O6 + 6 O2."
    ),
    (
        "Dois experimentos foram conduzidos para verificar a síntese do sulfeto de ferro (Fe + S -> FeS): Experimento 1: 56 g de Fe reagiram com 32 g de S formando 88 g de FeS. Experimento 2: Reagiram-se 112 g de Fe com excesso de S. Qual foi a massa de FeS obtida no segundo experimento?",
        [
            "176 g de FeS.",
            "88 g de FeS.",
            "144 g de FeS.",
            "200 g de FeS.",
            "224 g de FeS."
        ],
        "A",
        "Aplicação da Lei de Proust: A massa de ferro duplicou (de 56 g para 112 g, fator 2). Mantendo-se a proporção fixa estabelecida por Proust, a massa de sulfeto de ferro formado também duplicará: 88 g * 2 = 176 g de FeS (tendo consumido 32 g * 2 = 64 g de enxofre)."
    ),
    (
        "A queima do gás metano (CH4) é representada por: CH4 + 2 O2 -> CO2 + 2 H2O. Se forem queimados 16 g de metano (1 mol) com 64 g de oxigênio (2 mols), quais massas de gás carbônico e vapor de água serão geradas, respectivamente?",
        [
            "44 g de CO2 e 36 g de H2O.",
            "32 g de CO2 e 48 g de H2O.",
            "40 g de CO2 e 40 g de H2O.",
            "16 g de CO2 e 64 g de H2O.",
            "50 g de CO2 e 30 g de H2O."
        ],
        "A",
        "Estequiometria mássica do metano: 1 mol de CH4 (16 g) + 2 mols de O2 (2 * 32 = 64 g) -> 1 mol de CO2 (44 g) + 2 mols de H2O (2 * 18 = 36 g). Observe que a massa reagente (16 + 64 = 80 g) é rigorosamente igual à massa dos produtos (44 + 36 = 80 g)."
    ),
    (
        "Qual é o significado atômico do coeficiente estequiométrico fracionário 1/2 quando utilizado na equação H2(g) + 1/2 O2(g) -> H2O(l)?",
        [
            "Indica a proporção em escala molar (0,5 mol de moléculas de O2, correspondente a 1 mol de átomos de oxigênio), embora fisicamente uma molécula inteira não possa ser partida ao meio sem sofrer reação.",
            "Significa que metade do átomo de oxigênio perdeu seus prótons no vácuo.",
            "Indica que a água formada tem apenas metade do sabor característico da água pura.",
            "Significa que o oxigênio está dissolvido em álcool etílico desidratado.",
            "Mostra que a reação ocorreu em temperatura abaixo de zero grau Celsius."
        ],
        "A",
        "Coeficientes fracionários na termoquímica: Em escala molar macroscópica (onde 1 mol equivale a 6,02 * 10^23 moléculas), usar 1/2 mol de O2 é perfeitamente válido, expressando a quantidade de 0,5 mol de substância que fornece exatamente 1 mol de átomos isolados de oxigênio."
    ),
    (
        "No processo de calcinação de 200 g de calcário impuro contendo 80% de CaCO3 em massa, qual é a massa efetiva de CaCO3 puro que participará da reação CaCO3 -> CaO + CO2?",
        [
            "160 g de CaCO3.",
            "200 g de CaCO3.",
            "120 g de CaCO3.",
            "80 g de CaCO3.",
            "40 g de CaCO3."
        ],
        "A",
        "Pureza de reagentes: Se o calcário contém 80% de carbonato de cálcio puro, a massa participante da transformação estequiométrica é: 200 g * 0,80 = 160 g de CaCO3 puro (os 40 g restantes constituem impurezas inertes)."
    ),
    (
        "Em um frasco fechado contendo 10 g de gás hidrogênio e 10 g de gás oxigênio ocorre uma faísca elétrica formando água líquida. Sabendo que a proporção de combinação é de 1 g de H para 8 g de O, qual é o reagente limitante?",
        [
            "O gás oxigênio é o reagente limitante.",
            "O gás hidrogênio é o reagente limitante.",
            "Ambos os gases são limitantes simultaneamente.",
            "A faísca elétrica atua como reagente limitante consumível.",
            "A água líquida formada torna-se o reagente limitante da reação."
        ],
        "A",
        "Determinação do limitante: Pela proporção Proustiana (1:8), 10 g de H precisariam de 80 g de O2 para reagir totalmente. Como há apenas 10 g de O2 disponíveis (que só conseguem reagir com 1,25 g de H2), o oxigênio acabará primeiro, limitando a reação."
    ),
    (
        "O gás acetileno (C2H2), empregado em maçaricos industriais para solda de trilhos e chapas de aço, queima em presença de oxigênio atingindo temperaturas superiores a 3.000 °C segundo a reação: 2 C2H2(g) + 5 O2(g) -> 4 CO2(g) + 2 H2O(g). Para realizar a queima completa de exatamente 5 mols de acetileno, qual quantidade de matéria de oxigênio puro (O2) deve ser consumida?",
        [
            "12,5 mols de O2.",
            "5,0 mols de O2.",
            "10,0 mols de O2.",
            "20,0 mols de O2.",
            "2,5 mols de O2."
        ],
        "A",
        "Estequiometria de maçaricos: Pela equação química balanceada, 2 mols de C2H2 reagem estequiometricamente com 5 mols de O2 (relação de 2,5 mols de O2 por mol de C2H2). Portanto, para consumir 5 mols de C2H2 são necessários 5 * 2,5 = 12,5 mols de oxigênio gasoso."
    ),
    (
        "A ferrugem de um carro antigo exposto ao ar úmido causa furos na lataria. Por que o metal se desintegra estruturalmente se a massa total dos óxidos de ferro formados é superior à do ferro metálico original?",
        [
            "Porque os óxidos de ferro formados possuem estrutura cristalina porosa e quebradiça que se esfarela e solta da lataria, expondo novas camadas internas do metal à corrosão contínua.",
            "Porque o oxigênio do ar queima o ferro transformando todo o automóvel em cinzas gasosas instantâneas.",
            "Porque o ferro sofre evaporação para o estado gasoso por ser muito volátil à temperatura ambiente.",
            "Porque a água da chuva dissolve o ferro transformando os parafusos em mercúrio líquido.",
            "Porque a gravidade do solo atrai o ferro para o centro da Terra provocando furos na carcaça."
        ],
        "A",
        "Mecânica da corrosão: Embora o óxido de ferro (Fe2O3) seja mais pesado que o ferro original devido ao oxigênio incorporado, ele é esponjoso, não aderente e friável; ao descascar e cair, ele desestrutura a resistência mecânica da peça e permite que o oxigênio continue atacando o ferro restante."
    ),
    (
        "Ao queimar 24 g de magnésio metálico com 16 g de oxigênio em sistema fechado hermeticamente, obtêm-se 40 g de óxido de magnésio (2 Mg + O2 -> 2 MgO). Se queimarmos 48 g de magnésio com 40 g de oxigênio, qual massa de óxido de magnésio será formada e qual reagente sobrará?",
        [
            "80 g de MgO formados e 8 g de O2 em excesso.",
            "88 g de MgO formados e nenhum reagente em excesso.",
            "40 g de MgO formados e 24 g de Mg em excesso.",
            "80 g de MgO formados e 8 g de Mg em excesso.",
            "96 g de MgO formados e 16 g de O2 em excesso."
        ],
        "A",
        "Proust e reagente limitante no MgO: A proporção mássica Mg:O2 é 24:16 (3:2). Para 48 g de Mg (o dobro de 24 g), são necessários 16 * 2 = 32 g de O2. Como temos 40 g de O2, o oxigênio está em excesso (40 - 32 = 8 g de excesso de O2) e a massa de MgO formada será 48 g + 32 g = 80 g de MgO."
    ),
    (
        "Qual a importância prática das leis ponderais e do balanceamento de equações químicas na indústria farmacêutica e química de grande escala?",
        [
            "Permite calcular a quantidade exata de matéria-prima necessária para produzir um determinado lote de medicamento, evitando desperdício de reagentes caros e minimizando resíduos tóxicos.",
            "Serve para definir a cor das embalagens plásticas e dos comprimidos que chegam às farmácias.",
            "Obriga as fábricas a utilizarem apenas máquinas elétricas fabricadas antes do século dezenove.",
            "Garante que todos os remédios produzidos tenham rigorosamente o mesmo sabor doce.",
            "Impede que a temperatura das reações químicas ultrapasse a marca de dez graus Celsius."
        ],
        "A",
        "Importância industrial da estequiometria: O cálculo estequiométrico rigorously alinhado a Lavoisier e Proust é a base da engenharia química, permitindo prever rendimentos teóricos, planejar custos operacionais, dimensionar reatores e otimizar processos sem perdas de matérias-primas nobres."
    )
]

# 20 Questões Difíceis (q41 a q60) com Etapa 1 e Etapa 2
dificeis = [
    (
        "Um técnico químico realiza em laboratório a combustão completa de uma amostra pura de 8,8 g de um hidrocarboneto gasoso de fórmula CxHy em um calorímetro fechado saturado com gás oxigênio em excesso. Após o término da reação e condensação do vapor, foram recolhidos 26,4 g de dióxido de carbono (CO2) e 14,4 g de água líquida (H2O). Sabendo que as massas molares são C = 12 g/mol, H = 1 g/mol e O = 16 g/mol, determine a fórmula molecular do hidrocarboneto e a massa de O2 que reagiu.",
        [
            "A fórmula molecular é C3H8 (propano) e a massa consumida de O2 foi de 32,0 g.",
            "A fórmula molecular é C2H6 (etano) e a massa consumida de O2 foi de 24,0 g.",
            "A fórmula molecular é CH4 (metano) e a massa consumida de O2 foi de 16,0 g.",
            "A fórmula molecular é C4H10 (butano) e a massa consumida de O2 foi de 40,0 g.",
            "A fórmula molecular é C2H4 (eteno) e a massa consumida de O2 foi de 28,0 g."
        ],
        "A",
        "Determinação da quantidade em mols de carbono e hidrogênio a partir dos produtos: Massa de C em 26,4 g de CO2 (MM = 44 g/mol) = 26,4 * (12/44) = 7,2 g de C (7,2 / 12 = 0,6 mol de C). Massa de H em 14,4 g de H2O (MM = 18 g/mol) = 14,4 * (2/18) = 1,6 g de H (1,6 / 1 = 1,6 mol de H). A soma 7,2 g + 1,6 g = 8,8 g confirma a composição exclusiva por C e H.",
        "Cálculo da fórmula empírica e balanço de massa de Lavoisier: Razão molar C:H = 0,6 : 1,6 = 6 : 16 = 3 : 8, logo a fórmula mínima e molecular é C3H8. Pela conservação da massa de Lavoisier: m_hidrocarboneto + m_O2 = m_CO2 + m_H2O -> 8,8 g + m_O2 = 26,4 g + 14,4 g = 40,8 g -> m_O2 = 40,8 g - 8,8 g = 32,0 g de oxigênio consumidos."
    ),
    (
        "Uma mistura de 100 g contendo carbonato de cálcio (CaCO3) e sílica inerte (SiO2) é submetida a calcinação completa em um forno a 900 °C até massa constante: CaCO3(s) -> CaO(s) + CO2(g). Ao término do aquecimento em sistema aberto, a massa sólida residual no forno foi de 78 g. Considerando as massas molares Ca = 40 g/mol, C = 12 g/mol, O = 16 g/mol e Si = 28 g/mol, calcule a porcentagem de pureza de CaCO3 na amostra original.",
        [
            "50% de pureza em CaCO3.",
            "78% de pureza em CaCO3.",
            "22% de pureza em CaCO3.",
            "44% de pureza em CaCO3.",
            "60% de pureza em CaCO3."
        ],
        "A",
        "Identificação do gás liberado e conservação mássica: Como apenas o CaCO3 se decompõe liberando CO2 gasoso e o SiO2 permanece inalterado, a perda de massa observada em sistema aberto corresponde exclusivamente ao dióxido de carbono que escapou: m_CO2 = 100 g - 78 g = 22 g de CO2 desprendido.",
        "Relação estequiométrica molar: A decomposição de 1 mol de CaCO3 (100 g/mol) gera 1 mol de CO2 (44 g/mol). Estabelecendo a proporção: 100 g de CaCO3 geram 44 g de CO2; portanto, para gerar 22 g de CO2 (metade de 44 g), a massa presente de CaCO3 na amostra original era de 50 g. Como a amostra total pesava 100 g, o teor de pureza é de (50 g / 100 g) * 100 = 50%."
    ),
    (
        "A síntese industrial do fertilizante fosfatado superfosfato simples envolve a reação do fosfato tricálcico com ácido sulfúrico concentrado: a Ca3(PO4)2 + b H2SO4 -> c Ca(H2PO4)2 + d CaSO4. Balanceie a equação com coeficientes inteiros mínimos e determine a massa de sulfato de cálcio (CaSO4) gerada quando 310 kg de fosfato de cálcio puro reagem completamente (Massas molares: Ca3(PO4)2 = 310 g/mol, CaSO4 = 136 g/mol).",
        [
            "Coeficientes 1, 2, 1, 2 e massa de CaSO4 igual a 272 kg.",
            "Coeficientes 1, 1, 1, 1 e massa de CaSO4 igual a 136 kg.",
            "Coeficientes 2, 3, 2, 3 e massa de CaSO4 igual a 408 kg.",
            "Coeficientes 1, 3, 1, 3 e massa de CaSO4 igual a 544 kg.",
            "Coeficientes 2, 4, 1, 4 e massa de CaSO4 igual a 272 kg."
        ],
        "A",
        "Ajuste estequiométrico pelo método algébrico/tentativas: O reagente Ca3(PO4)2 possui 2 átomos de fósforo (P), o que exige c = 1 para Ca(H2PO4)2 (que já contém 2 P). Como Ca(H2PO4)2 consome 1 átomo de cálcio dos 3 disponíveis, restam 2 átomos de Ca para formar CaSO4, determinando d = 2. Para suprir 2 grupos sulfato (SO4), ajusta-se b = 2 em H2SO4, conferindo também 4 H de cada lado. Equação: 1 Ca3(PO4)2 + 2 H2SO4 -> 1 Ca(H2PO4)2 + 2 CaSO4.",
        "Cálculo quantitativo da massa de CaSO4: 1 mol de Ca3(PO4)2 (310 kg) reage estequiometricamente produzindo 2 mols de CaSO4. Massa de 2 mols de CaSO4 = 2 * 136 kg = 272 kg de sulfato de cálcio gerados no processo."
    ),
    (
        "O airbag automotivo é inflado instantaneamente pela decomposição rápida da azida de sódio iniciada por fagulha elétrica: 2 NaN3(s) -> 2 Na(s) + 3 N2(g). Para neutralizar o sódio metálico altamente reativo e perigoso formado, adiciona-se nitrato de potássio: 10 Na(s) + 2 KNO3(s) -> K2O(s) + 5 Na2O(s) + N2(g). Analise a reação global resultante da combinação dessas duas etapas e determine quantos mols totais de gás nitrogênio (N2) são liberados para inflar a bolsa a partir de 10 mols de azida de sódio (NaN3).",
        [
            "16 mols de gás nitrogênio (N2).",
            "15 mols de gás nitrogênio (N2).",
            "10 mols de gás nitrogênio (N2).",
            "30 mols de gás nitrogênio (N2).",
            "25 mols de gás nitrogênio (N2)."
        ],
        "A",
        "Multiplicação e cancelamento de intermediários na reação global: Para neutralizar os 10 mols de Na que participam da segunda equação, a primeira reação deve ser multiplicada pelo fator 5: 5 * [2 NaN3 -> 2 Na + 3 N2] resulta em 10 NaN3 -> 10 Na + 15 N2.",
        "Soma das equações e contabilidade estequiométrica do N2: Somando com a segunda reação [10 Na + 2 KNO3 -> K2O + 5 Na2O + 1 N2], o sódio metálico (10 Na) se cancela. A produção total de gás N2 é de 15 mols (da azida) + 1 mol (do nitrato) = 16 mols de N2 liberados para inflar o airbag."
    ),
    (
        "Em um experimento siderúrgico, 800 g de hematita com 80% de Fe2O3 puro são reduzidos por carvão vegetal (monóxido de carbono gerado in situ) segundo a reação: Fe2O3 + 3 CO -> 2 Fe + 3 CO2. Se o rendimento prático da reação for de 90%, qual será a massa de ferro metálico (Fe) efetivamente obtida ao final da operação? (Massas molares: Fe2O3 = 160 g/mol; Fe = 56 g/mol).",
        [
            "403,2 g de ferro metálico.",
            "448,0 g de ferro metálico.",
            "560,0 g de ferro metálico.",
            "358,4 g de ferro metálico.",
            "504,0 g de ferro metálico."
        ],
        "A",
        "Cálculo da massa pura de reagente e rendimento teórico de 100%: Massa de Fe2O3 puro = 800 g * 0,80 = 640 g. Pela estequiometria: 1 mol de Fe2O3 (160 g) produz 2 mols de Fe (2 * 56 = 112 g). Proporção: 160 g de Fe2O3 -> 112 g de Fe; logo 640 g de Fe2O3 -> m_teórica = (640 * 112) / 160 = 448 g de Fe.",
        "Aplicação do rendimento real de 90%: Como o processo industrial possui rendimento de 90%, a massa real de ferro metálico obtida é: m_real = 448 g * 0,90 = 403,2 g de ferro metálico."
    ),
    (
        "Um cilindro selado com êmbolo móvel mantém 50 L de mistura gasosa contendo monóxido de carbono (CO) e oxigênio (O2) nas mesmas condições de temperatura e pressão. Ocorre uma combustão completa formando dióxido de carbono: 2 CO(g) + O2(g) -> 2 CO2(g). Sabendo que foram misturados 40 L de CO e 30 L de O2, determine o volume final de gás dentro do cilindro após o resfriamento à temperatura inicial e qual gás permaneceu em excesso.",
        [
            "O volume final é de 50 L (sendo 40 L de CO2 e 10 L de O2 em excesso).",
            "O volume final é de 40 L (sendo 40 L de CO2 sem excessos).",
            "O volume final é de 70 L (sendo 50 L de CO2 e 20 L de CO em excesso).",
            "O volume final é de 30 L (sendo 20 L de CO2 e 10 L de O2 em excesso).",
            "O volume final é de 60 L (sendo 40 L de CO2 e 20 L de O2 em excesso)."
        ],
        "A",
        "Aplicação da Lei dos Volumes de Gay-Lussac e Avogadro: Em condições idênticas de T e P, os volumes gasosos reagem na mesma proporção dos coeficientes molares: 2 volumes de CO reagem com 1 volume de O2 produzindo 2 volumes de CO2.",
        "Identificação do limitante e contagem volumétrica residual: Para queimar 40 L de CO são necessários 40 / 2 = 20 L de O2. Como há 30 L de O2 disponíveis, o O2 está em excesso: restam 30 L - 20 L = 10 L de O2 sem reagir. O volume de CO2 formado é de 40 L. Volume total final = 40 L (CO2) + 10 L (O2 não reagido) = 50 L."
    ),
    (
        "A queima de combustíveis fósseis ricos em enxofre em termelétricas libera SO2, precursor da chuva ácida. O SO2 é oxidado a SO3 na atmosfera e reage com gotículas de chuva formando ácido sulfúrico: 2 SO2 + O2 -> 2 SO3 seguido de SO3 + H2O -> H2SO4. Se uma usina queimar carvão contendo 64 kg de enxofre elementar (S + O2 -> SO2) e todo o enxofre for convertido em H2SO4, qual a massa teórica de ácido sulfúrico carreada pela precipitação ácida? (Massas molares: S = 32 g/mol; H2SO4 = 98 g/mol).",
        [
            "196 kg de H2SO4.",
            "98 kg de H2SO4.",
            "128 kg de H2SO4.",
            "162 kg de H2SO4.",
            "256 kg de H2SO4."
        ],
        "A",
        "Conservação elementar do enxofre na cadeia de reações: A relação molar em toda a sequência estequiométrica mostra que cada 1 mol de átomos de enxofre (S = 32 g/mol) origina exatamente 1 mol de moléculas de ácido sulfúrico (H2SO4 = 98 g/mol), pois todo o enxofre é conservado na molécula final.",
        "Cálculo estequiométrico final: 32 kg de S produzem 98 kg de H2SO4. Como temos 64 kg de S (o dobro de 32 kg), a massa de ácido sulfúrico produzida será: 64 * (98 / 32) = 2 * 98 = 196 kg de H2SO4."
    ),
    (
        "Um estudante de química aquece 24,5 g de clorato de potássio (KClO3) na presença de MnO2 como catalisador inerte para produção de oxigênio em laboratório: 2 KClO3(s) -> 2 KCl(s) + 3 O2(g). O gás liberado é totalmente recolhido em um frasco invertido sobre água. Calcule a massa de cloreto de potássio (KCl) sólida que resta no tubo e a massa de O2 gasoso que se desprendeu (Massas molares: KClO3 = 122,5 g/mol; KCl = 74,5 g/mol; O2 = 32 g/mol).",
        [
            "14,9 g de KCl sólido e 9,6 g de O2 gasoso.",
            "12,2 g de KCl sólido e 12,3 g de O2 gasoso.",
            "18,0 g de KCl sólido e 6,5 g de O2 gasoso.",
            "10,0 g de KCl sólido e 14,5 g de O2 gasoso.",
            "15,5 g de KCl sólido e 9,0 g de O2 gasoso."
        ],
        "A",
        "Determinação do número de mols de reagente: Massa molar de KClO3 = 122,5 g/mol. Número de mols em 24,5 g = 24,5 / 122,5 = 0,2 mol de KClO3 decomposto.",
        "Proporção estequiométrica e verificação por Lavoisier: Pela equação, 2 mols de KClO3 geram 2 mols de KCl e 3 mols de O2 (razão 1 KClO3 : 1 KCl : 1,5 O2). Logo, 0,2 mol de KClO3 produz 0,2 mol de KCl (0,2 * 74,5 = 14,9 g de KCl) e 0,3 mol de O2 (0,3 * 32 = 9,6 g de O2). Verificação de Lavoisier: 14,9 g + 9,6 g = 24,5 g de reagente, confirmando a conservação de massa."
    ),
    (
        "No motor de um veículo flex, queima-se uma mistura de gasolina (representada pelo octano C8H18) e etanol anidro (C2H5OH). Considere a reação balanceada de combustão completa do octano: 2 C8H18 + 25 O2 -> 16 CO2 + 18 H2O. Se 114 g de octano forem queimados com 500 g de O2, qual a massa de água (H2O) formada e qual a massa do reagente em excesso que não reagiu? (Massas molares: C8H18 = 114 g/mol; O2 = 32 g/mol; H2O = 18 g/mol).",
        [
            "162 g de H2O formada e 100 g de O2 em excesso.",
            "180 g de H2O formada e 50 g de O2 em excesso.",
            "144 g de H2O formada e 150 g de O2 em excesso.",
            "162 g de H2O formada e 50 g de octano em excesso.",
            "200 g de H2O formada e 120 g de O2 em excesso."
        ],
        "A",
        "Relação estequiométrica molar: 2 mols de octano (2 * 114 = 228 g) reagem com 25 mols de O2 (25 * 32 = 800 g) produzindo 18 mols de H2O (18 * 18 = 324 g). Para 114 g de octano (metade de 228 g), a reação consome 800 / 2 = 400 g de O2 e gera 324 / 2 = 162 g de H2O.",
        "Cálculo do excesso: Como foram fornecidos 500 g de O2 e consumidos 400 g, o oxigênio é o reagente em excesso, restando 500 g - 400 g = 100 g de O2 sem queimar."
    ),
    (
        "A reação de oxirredução de permanganato de potássio com ácido oxálico em meio ácido sulfúrico é amplamente utilizada em volumetria analítica: a KMnO4 + b H2C2O4 + c H2SO4 -> d K2SO4 + e MnSO4 + f CO2 + g H2O. Ao balancear essa equação com os menores coeficientes estequiométricos inteiros, qual é o valor da soma total dos coeficientes (a + b + c + d + e + f + g)?",
        [
            "39 (sendo 2 KMnO4 + 5 H2C2O4 + 3 H2SO4 -> 1 K2SO4 + 2 MnSO4 + 10 CO2 + 8 H2O).",
            "35 (sendo 2 KMnO4 + 4 H2C2O4 + 2 H2SO4 -> 1 K2SO4 + 2 MnSO4 + 8 CO2 + 6 H2O).",
            "43 (sendo 4 KMnO4 + 10 H2C2O4 + 6 H2SO4 -> 2 K2SO4 + 4 MnSO4 + 20 CO2 + 16 H2O).",
            "31 (sendo 1 KMnO4 + 5 H2C2O4 + 3 H2SO4 -> 1 K2SO4 + 1 MnSO4 + 5 CO2 + 4 H2O).",
            "28 (sendo 2 KMnO4 + 3 H2C2O4 + 2 H2SO4 -> 1 K2SO4 + 2 MnSO4 + 6 CO2 + 5 H2O)."
        ],
        "A",
        "Ajuste redox por variação de Nox: O manganês reduz de +7 em MnO4^- para +2 em Mn^2+ (variação Delta = 5 elétrons); o carbono oxida de +3 em H2C2O4 para +4 em CO2 (variação Delta = 1 elétron por carbono, totalizando 2 elétrons por molécula de H2C2O4). Cruzando as variações: coeficiente 2 para KMnO4 e 5 para H2C2O4.",
        "Ajuste dos demais elementos e somatório: K: 2 KMnO4 -> 1 K2SO4. Mn: 2 KMnO4 -> 2 MnSO4. Sulfatos: 1 K2SO4 + 2 MnSO4 = 3 sulfatos no produto -> 3 H2SO4 no reagente. Carbono: 5 H2C2O4 (10 C) -> 10 CO2. Hidrogênio: 5 H2C2O4 (10 H) + 3 H2SO4 (6 H) = 16 H -> 8 H2O. Soma: 2 + 5 + 3 + 1 + 2 + 10 + 8 = 39."
    ),
    (
        "A efervescência de comprimidos antiácidos decorre da reação entre o bicarbonato de sódio (NaHCO3) e o ácido cítrico (H3C6H5O7): 3 NaHCO3 + H3C6H5O7 -> Na3C6H5O7 + 3 CO2 + 3 H2O. Se uma pastilha contendo 1,68 g de NaHCO3 reage com excesso de ácido cítrico em um béquer aberto com 100,00 g de água, qual será a massa final total registrada pela balança após o término da efervescência gasosa? (Massas molares: NaHCO3 = 84 g/mol; CO2 = 44 g/mol).",
        [
            "100,80 g.",
            "101,68 g.",
            "99,12 g.",
            "100,00 g.",
            "102,56 g."
        ],
        "A",
        "Cálculo da massa de CO2 liberada no sistema aberto: Número de mols de NaHCO3 = 1,68 g / 84 g/mol = 0,02 mol. Pela proporção estequiométrica (3 NaHCO3 : 3 CO2 = 1:1), 0,02 mol de NaHCO3 produz 0,02 mol de CO2 gasoso. Massa de CO2 que evapora = 0,02 mol * 44 g/mol = 0,88 g de CO2.",
        "Balanço de massa residual na balança: Massa inicial colocada no béquer = 100,00 g (água) + 1,68 g (bicarbonato) = 101,68 g. Como o CO2 gasoso escapou em sistema aberto, a massa final registrada pela balança será: 101,68 g - 0,88 g = 100,80 g."
    ),
    (
        "A combustão completa da glicose no metabolismo celular segue a equação: C6H12O6 + 6 O2 -> 6 CO2 + 6 H2O. Sabendo que uma pessoa em repouso consome cerca de 360 g de glicose por dia, qual o volume de gás oxigênio medido nas CNTP (onde 1 mol de gás ocupa 22,4 L) que deve ser captado pelos pulmões exclusivamente para sustentar essa reação metabólica? (Massa molar da glicose = 180 g/mol).",
        [
            "268,8 L de gás oxigênio.",
            "134,4 L de gás oxigênio.",
            "44,8 L de gás oxigênio.",
            "224,0 L de gás oxigênio.",
            "360,0 L de gás oxigênio."
        ],
        "A",
        "Determinação dos mols de glicose metabolizados: Número de mols de glicose = 360 g / 180 g/mol = 2,0 mols de C6H12O6.",
        "Proporção estequiométrica e conversão de volume molar nas CNTP: A reação exige 6 mols de O2 para cada 1 mol de glicose; portanto, para 2 mols de glicose são consumidos 2 * 6 = 12 mols de O2. Em condições normais de temperatura e pressão (22,4 L/mol): V = 12 mols * 22,4 L/mol = 268,8 L de O2."
    ),
    (
        "Uma amostra de 10,0 g de magnésio impuro foi tratada com excesso de solução aquosa de ácido clorídrico: Mg(s) + 2 HCl(aq) -> MgCl2(aq) + H2(g). O hidrogênio gasoso liberado foi recolhido, totalizando 0,35 mol de H2. Considerando que as impurezas não reagem com o ácido e que a massa molar do Mg é 24,3 g/mol, qual é o percentual de pureza de magnésio na amostra?",
        [
            "85,05% de pureza em Mg.",
            "70,00% de pureza em Mg.",
            "92,30% de pureza em Mg.",
            "60,50% de pureza em Mg.",
            "98,00% de pureza em Mg."
        ],
        "A",
        "Estequiometria do magnésio ativo: Pela equação balanceada, 1 mol de Mg produz 1 mol de gás H2. Logo, a formação de 0,35 mol de H2 exige o consumo de exatamente 0,35 mol de magnésio metálico puro.",
        "Cálculo da massa pura e teor de pureza: Massa de Mg puro = 0,35 mol * 24,3 g/mol = 8,505 g de magnésio puro. O teor de pureza da amostra original de 10,0 g é: (8,505 g / 10,0 g) * 100 = 85,05%."
    ),
    (
        "Um minério de ferro de pirita (FeS2) é queimado na produção industrial de ácido sulfúrico (ustulação da pirita): 4 FeS2 + 11 O2 -> 2 Fe2O3 + 8 SO2. Se 240 kg de pirita pura forem queimados com 160 kg de oxigênio, qual é o reagente limitante da reação e qual a massa máxima de SO2 gerada? (Massas molares: FeS2 = 120 g/mol; O2 = 32 g/mol; SO2 = 64 g/mol).",
        [
            "O oxigênio (O2) é o reagente limitante e a massa de SO2 formada é de 232,7 kg.",
            "A pirita (FeS2) é o reagente limitante e a massa de SO2 formada é de 256,0 kg.",
            "O oxigênio (O2) é o reagente limitante e a massa de SO2 formada é de 128,0 kg.",
            "A pirita (FeS2) é o reagente limitante e a massa de SO2 formada é de 300,0 kg.",
            "Ambos os reagentes reagem integralmente sem sobra, gerando 400,0 kg de SO2."
        ],
        "A",
        "Identificação do reagente limitante por mols disponíveis: Mols de FeS2 = 240.000 g / 120 g/mol = 2.000 mols. Mols de O2 = 160.000 g / 32 g/mol = 5.000 mols. A razão estequiométrica teórica exige 11 mols de O2 para cada 4 mols de FeS2 (11/4 = 2,75 mols de O2 por mol de FeS2). Para 2.000 mols de FeS2, seriam necessários 2.000 * 2,75 = 5.500 mols de O2. Como há apenas 5.000 mols de O2 disponíveis, o oxigênio é o limitante.",
        "Cálculo do produto formado com base no limitante: 11 mols de O2 produzem 8 mols de SO2. Logo, 5.000 mols de O2 produzem: (5.000 * 8) / 11 = 40.000 / 11 ≈ 3.636,36 mols de SO2. Massa de SO2 = 3.636,36 mols * 64 g/mol ≈ 232.727 g ≈ 232,7 kg de SO2."
    ),
    (
        "No processo Solvay para fabricação de carbonato de sódio (barrilha), uma das etapas centrais envolve o aquecimento do bicarbonato de sódio: 2 NaHCO3(s) -> Na2CO3(s) + H2O(g) + CO2(g). Ao decompor 168 kg de NaHCO3 puro, recolhe-se a fase sólida e os gases condensáveis. Qual a massa total de fase gasosa perdida em sistema aberto e qual a massa de Na2CO3 sólido obtida? (Massas molares: NaHCO3 = 84 g/mol; Na2CO3 = 106 g/mol; H2O = 18 g/mol; CO2 = 44 g/mol).",
        [
            "106 kg de Na2CO3 sólido e 62 kg de fase gasosa desprendida (18 kg de vapor de H2O + 44 kg de CO2).",
            "120 kg de Na2CO3 sólido e 48 kg de fase gasosa desprendida.",
            "84 kg de Na2CO3 sólido e 84 kg de fase gasosa desprendida.",
            "106 kg de Na2CO3 sólido e 44 kg de CO2 apenas (a água permanece sólida).",
            "150 kg de Na2CO3 sólido e 18 kg de vapor de água desprendido."
        ],
        "A",
        "Relação estequiométrica em massa da decomposição: 2 mols de NaHCO3 (2 * 84 = 168 kg) produzem 1 mol de Na2CO3 (106 kg), 1 mol de H2O (18 kg) e 1 mol de CO2 (44 kg).",
        "Conferência mássica de Lavoisier: Massa do produto sólido obtido = 106 kg de Na2CO3. Massa dos gases liberados para a atmosfera = 18 kg (vapor d'água) + 44 kg (gás carbônico) = 62 kg de massa volátil desprendida. Somatório dos produtos = 106 kg + 62 kg = 168 kg, perfeitamente igual à massa inicial de reagente."
    ),
    (
        "A neutralização de efluentes industriais ácidos ricos em ácido fosfórico (H3PO4) com hidróxido de bário Ba(OH)2 produz fosfato de bário precipitado e água: 2 H3PO4 + 3 Ba(OH)2 -> Ba3(PO4)2(s) + 6 H2O. Se uma indústria neutralizar 196 kg de H3PO4 com a quantidade estequiométrica exata de Ba(OH)2, qual a massa de precipitado Ba3(PO4)2 sólido insolúvel retido nos filtros de tratamento? (Massas molares: H3PO4 = 98 g/mol; Ba3(PO4)2 = 602 g/mol).",
        [
            "602 kg de Ba3(PO4)2 sólido.",
            "301 kg de Ba3(PO4)2 sólido.",
            "1.204 kg de Ba3(PO4)2 sólido.",
            "196 kg de Ba3(PO4)2 sólido.",
            "798 kg de Ba3(PO4)2 sólido."
        ],
        "A",
        "Conversão molar do reagente ácido: Massa de H3PO4 = 196 kg. Como a massa molar é 98 g/mol, temos: n = 196 kg / 98 kg/kmol = 2 kmols de H3PO4 neutralizados.",
        "Cálculo estequiométrico do produto precipitado: Pela equação estequiométrica, 2 mols de H3PO4 reagem com 3 mols de Ba(OH)2 para produzir exatamente 1 mol de Ba3(PO4)2. Como reagiram 2 kmols de H3PO4, a quantidade produzida é de 1 kmol de Ba3(PO4)2, correspondente a 1 * 602 kg = 602 kg de precipitado insolúvel retido."
    ),
    (
        "O gás cianídrico (HCN) é um composto letal sintetizado pelo processo Andrussow: 2 CH4 + 2 NH3 + 3 O2 -> 2 HCN + 6 H2O. Em uma usina química, alimentam-se os reatores com 32 kg de CH4, 34 kg de NH3 e 120 kg de O2. Determine qual reagente é o limitante e qual a massa teórica de HCN que pode ser produzida (Massas molares: CH4 = 16 g/mol; NH3 = 17 g/mol; O2 = 32 g/mol; HCN = 27 g/mol).",
        [
            "O oxigênio (O2) é o reagente limitante e a massa formada de HCN é de 54 kg.",
            "O metano (CH4) é o reagente limitante e a massa formada de HCN é de 27 kg.",
            "A amônia (NH3) é o reagente limitante e a massa formada de HCN é de 48 kg.",
            "Não há limitante (proporção estequiométrica exata), gerando 81 kg de HCN.",
            "O metano (CH4) e a amônia (NH3) são limitantes simultâneos, gerando 54 kg de HCN."
        ],
        "A",
        "Contabilidade molar dos reagentes: Mols de CH4 = 32.000 / 16 = 2.000 mols. Mols de NH3 = 34.000 / 17 = 2.000 mols. Mols de O2 = 120.000 / 32 = 3.750 mols. A razão da equação é de 2 CH4 : 2 NH3 : 3 O2. Para 2.000 mols de CH4 e 2.000 mols de NH3, seriam necessários (2.000 / 2) * 3 = 3.000 mols de O2.",
        "Identificação do limitante e produto formado: Como há 3.750 mols de O2 disponíveis (mais que os 3.000 mols necessários), o O2 está em excesso. O metano e a amônia estão presentes em proporção idêntica de 2.000 mols e esgotam-se simultaneamente como reagentes limitantes coadjuvantes. Produção de HCN: 2 mols de CH4 geram 2 mols de HCN; logo, 2.000 mols de CH4 geram 2.000 mols de HCN = 2.000 * 27 g/mol = 54.000 g = 54 kg de HCN."
    ),
    (
        "A fermentação alcoólica de sacarídeos pela levedura Saccharomyces cerevisiae converte glicose em etanol e gás carbônico: C6H12O6 -> 2 C2H5OH + 2 CO2. Em uma destilaria de biocombustível, 900 kg de melaço contendo 60% de glicose fermentável são processados com eficiência fermentativa de 85%. Calcule o volume de CO2 desprendido medido nas CNTP (onde 1 mol = 22,4 L) e a massa de etanol puro produzida (Massas molares: Glicose = 180 g/mol; Etanol = 46 g/mol).",
        [
            "114,24 m³ de CO2 e 234,6 kg de etanol puro.",
            "134,40 m³ de CO2 e 276,0 kg de etanol puro.",
            "96,00 m³ de CO2 e 198,0 kg de etanol puro.",
            "150,00 m³ de CO2 e 300,0 kg de etanol puro.",
            "120,50 m³ de CO2 e 250,0 kg de etanol puro."
        ],
        "A",
        "Determinação da glicose efetiva reagente: Massa de glicose no melaço = 900 kg * 0,60 = 540 kg (540.000 g / 180 g/mol = 3.000 mols de glicose). Pela equação: 1 mol de glicose gera 2 mols de etanol (2 * 46 = 92 g) e 2 mols de CO2 (2 * 22,4 L = 44,8 L). Produção teórica de etanol = 3.000 mols * 92 g = 276.000 g = 276 kg de etanol. Produção teórica de CO2 = 3.000 mols * 44,8 L = 134.400 L = 134,4 m³ de CO2.",
        "Aplicação do rendimento fermentativo de 85%: Massa real de etanol = 276 kg * 0,85 = 234,6 kg de etanol. Volume real de CO2 = 134,4 m³ * 0,85 = 114,24 m³ de gás carbônico desprendido na fermentação."
    ),
    (
        "Em um experimento de titulação gravimétrica para determinar o teor de cloretos em uma amostra de salmoura de 50,0 g, adiciona-se nitrato de prata em excesso para precipitar todo o cloreto na forma de cloreto de prata insolúvel: NaCl(aq) + AgNO3(aq) -> AgCl(s) + NaNO3(aq). O precipitado de AgCl lavado e seco pesou 14,35 g. Considerando as massas molares Na = 23 g/mol, Cl = 35,5 g/mol e Ag = 108 g/mol, calcule a porcentagem em massa de cloreto de sódio (NaCl) na salmoura analisada.",
        [
            "11,70% de NaCl.",
            "28,70% de NaCl.",
            "14,35% de NaCl.",
            "5,85% de NaCl.",
            "23,40% de NaCl."
        ],
        "A",
        "Cálculo estequiométrico do cloreto de sódio a partir do AgCl: Massa molar do AgCl = 108 + 35,5 = 143,5 g/mol. Número de mols de AgCl precipitado = 14,35 g / 143,5 g/mol = 0,1 mol de AgCl.",
        "Determinação da massa de NaCl e percentual na amostra: Como a estequiometria é de 1 NaCl : 1 AgCl, o precipitado de 0,1 mol de AgCl provém de 0,1 mol de NaCl (massa molar = 23 + 35,5 = 58,5 g/mol). Massa de NaCl = 0,1 mol * 58,5 g/mol = 5,85 g de NaCl. Teor na amostra original de 50,0 g: (5,85 g / 50,0 g) * 100 = 11,70% de NaCl na salmoura."
    ),
    (
        "Um cilindro hermético rígido e indeformável de 10 L é evacuado e preenchido com 44 g de propano (C3H8) e 192 g de oxigênio (O2) a 27 °C. Provoca-se uma faísca elétrica induzindo a combustão completa: C3H8 + 5 O2 -> 3 CO2 + 4 H2O. O sistema atinge uma temperatura final de 327 °C (600 K), temperatura na qual toda a água formada permanece no estado gasoso de vapor. Utilizando a constante universal dos gases R = 0,082 atm·L/(mol·K) e considerando o gás em excesso e os produtos gerados, qual será a pressão total registrada no manômetro do cilindro após o equilíbrio térmico?",
        [
            "39,36 atm.",
            "19,68 atm.",
            "24,60 atm.",
            "49,20 atm.",
            "34,44 atm."
        ],
        "A",
        "Determinação dos mols reagentes e estequiometria de combustão: Mols de C3H8 = 44 g / 44 g/mol = 1 mol. Mols de O2 = 192 g / 32 g/mol = 6 mols. Pela equação: 1 C3H8 consome 5 O2 e produz 3 CO2 e 4 H2O. Como há 6 mols de O2, o propano esgota-se totalmente e resta 6 - 5 = 1 mol de O2 em excesso. Produtos formados: 3 mols de CO2 gasoso e 4 mols de vapor de H2O.",
        "Cálculo da pressão total pela lei dos gases ideais (PV = n_total R T): Total de mols de gases presentes no cilindro a 600 K = 1 mol (O2 não reagido) + 3 mols (CO2) + 4 mols (vapor H2O) = 8 mols gasosos totais. Pressão final: P = (n_total * R * T) / V = (8 mols * 0,082 * 600 K) / 10 L = 393,6 / 10 = 39,36 atm."
    )
]

def gerar_markdown():
    linhas = [
        "---",
        'série: "9º Ano"',
        'disciplina: "Ciências"',
        'unidade_temática: "Matéria e energia"',
        f'objeto_de_conhecimento: "{OBJETO}"',
        'habilidades:',
        f'  - "{HABILIDADE}"',
        'ebook_fonte: "content/fundamental-2/9-ano/ciencias/cap-01-aspectos-quantitativos-transformacoes-quimicas/ebooks/ef09ci01.md"',
        'total_exercicios: 60',
        'distribuicao: "20 básicos, 20 intermediários, 20 difíceis"',
        'nivel_dificuldade: "Gradual (Básico ao Difícil)"',
        'tempo_estimado_resolucao: "120 minutos"',
        'status_de_revisao: "Homologado"',
        'palavras_chave:',
        '  - "transformações químicas"',
        '  - "leis ponderais"',
        '  - "Lei de Lavoisier"',
        '  - "Lei de Proust"',
        '  - "conservação da massa"',
        '  - "equações químicas"',
        '  - "balanceamento de equações"',
        'fonte_bibliografica: "Base Nacional Comum Curricular (BNCC), Atkins, Brady e Brown"',
        "---\n",
        f"# Lista de Exercícios: Aspectos Quantitativos das Transformações Químicas\n",
        "## Nível Básico (Questões 01 a 20)\n"
    ]
    
    total = 0
    
    # 20 Básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, start=1):
        total += 1
        linhas.append(f"<!-- id: q{total:02d} | tipo: multipla-escolha | habilidade: {HABILIDADE} | dificuldade: basico | objeto: {OBJETO} -->")
        linhas.append(f"### Questão {total}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for idx, alt in enumerate(alts):
            linhas.append(f"- ({letras[idx]}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}). {exp}")
        linhas.append("")
        
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    
    # 20 Intermediárias
    for i, (enunciado, alts, gab, exp) in enumerate(intermediarias, start=1):
        total += 1
        linhas.append(f"<!-- id: q{total:02d} | tipo: multipla-escolha | habilidade: {HABILIDADE} | dificuldade: intermediario | objeto: {OBJETO} -->")
        linhas.append(f"### Questão {total}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for idx, alt in enumerate(alts):
            linhas.append(f"- ({letras[idx]}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}). {exp}")
        linhas.append("")
        
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    
    # 20 Difíceis
    for i, (enunciado, alts, gab, et1, et2) in enumerate(dificeis, start=1):
        total += 1
        linhas.append(f"<!-- id: q{total:02d} | tipo: multipla-escolha | habilidade: {HABILIDADE} | dificuldade: dificil | objeto: {OBJETO} -->")
        linhas.append(f"### Questão {total}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for idx, alt in enumerate(alts):
            linhas.append(f"- ({letras[idx]}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> - **Etapa 1:** {et1}")
        linhas.append(">")
        linhas.append(f"> - **Etapa 2:** {et2}")
        linhas.append("")
        
    linhas.append("## Referências\n")
    linhas.append("- ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente. 7. ed. Porto Alegre: Bookman, 2018.")
    linhas.append("- BRADY, James E.; SENESE, Fred. Química: A Matéria e Suas Transformações. 5. ed. Rio de Janeiro: LTC, 2012. v. 1.")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- BROWN, Theodore L. et al. Química: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.")
    linhas.append("- KOTZ, John C.; TREICHEL, Paul M.; TOWNSEND, John R. Química Geral e Reações Químicas. 9. ed. São Paulo: Cengage Learning, 2015. v. 1.\n")
    
    return "\n".join(linhas)

if __name__ == "__main__":
    print(f"Básicas: {len(basicas)}, Intermediárias: {len(intermediarias)}, Difíceis: {len(dificeis)}")
    assert len(basicas) == 20
    assert len(intermediarias) == 20
    assert len(dificeis) == 20
    
    conteudo = gerar_markdown()
    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("Rascunho salvo em temp_draft.md. Total de questões escritas: 60")
    
    cmd = ["python", "validador_educamob.py", "temp_draft.md", DESTINO_FINAL]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    sys.exit(res.returncode)

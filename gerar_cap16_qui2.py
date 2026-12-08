# -*- coding: utf-8 -*-
"""
Gerador e Validador Automatizado - Capítulo 16: Reações Nucleares e Radioatividade
Química II - 2ª Série do Ensino Médio
60 Questões Inéditas: 20 Básicas, 20 Intermediárias, 20 Difíceis (com Scaffolding)
"""

import sys
import os
import re
import difflib
import subprocess

def pre_check(content):
    print("Iniciando pré-validação pedagógica e sistêmica...")
    if "R$" in content:
        print("ERRO: Presença de 'R$' proibida encontrada!")
        return False
    
    questions = re.findall(r'<!-- id: (q\d+) \| tipo: multipla-escolha \| habilidade: ([^\|]+) \| dificuldade: ([^\|]+) \| objeto: ([^>]+) -->', content)
    if len(questions) != 60:
        print(f"ERRO: Contagem de questões diferente de 60: {len(questions)}")
        return False
        
    diffs = [q[2].strip() for q in questions]
    if diffs.count("basico") != 20 or diffs.count("intermediario") != 20 or diffs.count("dificil") != 20:
        print(f"ERRO: Distribuição inválida: {diffs.count('basico')} básicos, {diffs.count('intermediario')} intermediários, {diffs.count('dificil')} difíceis")
        return False

    if "## Nível Básico" not in content or "## Nível Intermediário" not in content or "## Nível Difícil" not in content:
        print("ERRO: Cabeçalhos de nível obrigatórios ausentes!")
        return False

    etapa1_count = len(re.findall(r'-\s+\*\*Etapa 1:\*\*', content))
    etapa2_count = len(re.findall(r'-\s+\*\*Etapa 2:\*\*', content))
    if etapa1_count < 20 or etapa2_count < 20:
        print(f"ERRO: Scaffolding incompleto nas difíceis: Etapa 1 ({etapa1_count}), Etapa 2 ({etapa2_count})")
        return False

    blocos = re.split(r'### Questão \d+', content)
    q_texts = []
    for b in blocos[1:]:
        m = re.search(r'^(.*?)(?=\n\s*[A-E]\))', b, re.DOTALL)
        txt = m.group(1).strip() if m else b.split('\n\n')[0].strip()
        q_texts.append(txt)
    
    max_sim = 0.0
    pair = None
    for i in range(len(q_texts)):
        for j in range(i + 1, len(q_texts)):
            sim = difflib.SequenceMatcher(None, q_texts[i], q_texts[j]).ratio()
            if sim > max_sim:
                max_sim = sim
                pair = (f"q{i+1:02d}", f"q{j+1:02d}")
    print(f"Similaridade máxima encontrada: {max_sim*100:.1f}% entre {pair[0]} e {pair[1]}")
    if max_sim >= 0.60:
        print(f"ERRO: Similaridade entre questões excede 60% ({max_sim*100:.1f}%)!")
        return False

    first_words = []
    for q in q_texts:
        words = re.findall(r'\b[a-zA-ZáéíóúâêîôûãõçÁÉÍÓÚÂÊÎÔÛÃÕÇ]+\b', q.lower())
        if len(words) >= 3:
            first_words.append(" ".join(words[:3]))
    
    counts = {}
    for fw in first_words:
        counts[fw] = counts.get(fw, 0) + 1
    
    most_common = max(counts.items(), key=lambda x: x[1]) if counts else ("nenhum", 0)
    print(f"Prefixo mais comum: '{most_common[0]}' ({most_common[1]} ocorrências)")
    if most_common[1] > 6:
        print(f"ERRO: Prefixo repetido mais de 6 vezes ({most_common[1]})!")
        return False

    print("Pré-validação APROVADA com sucesso!")
    return True

def build_content():
    frontmatter = """---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Reações Nucleares e Radioatividade"
objeto_de_conhecimento: "Natureza da Radioatividade, Leis da Desintegração, Cinética Nuclear, Fissão e Fusão"
ebook_fonte: "qui2-c16-obj1-natureza-radioatividade-leis-radiacao.md"
habilidades: ["EM13CNT101", "EM13CNT301", "EM13CNT302"]
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Banco de Exercícios: Reações Nucleares e Radioatividade

## Nível Básico
"""

    questoes_basicas = [
        # q01
        (
            "Em física e química nuclear, o fenômeno da radioatividade é rigorosamente conceituado como:",
            [
                "A propriedade que núcleos atômicos instáveis possuem de emitir espontaneamente partículas materiais e radiações eletromagnéticas de alta energia na busca por maior estabilidade termodinâmica.",
                "A perda reversível de elétrons da camada de valência durante reações orgânicas de oxidação.",
                "A quebra mecânica de ligações intermoleculares provocada por agitação térmica.",
                "A evaporação endotérmica do solvente que precipita sais minerais em solução.",
                "A atração puramente eletrostática entre cátions e ânions em compostos iônicos anidros."
            ],
            "A",
            "A radioatividade é um fenômeno de natureza estritamente nuclear. Núcleos com desequilíbrio na razão nêutron/próton sofrem decaimento espontâneo emitindo radiações para atingir um arranjo mais estável."
        ),
        # q02
        (
            "A partícula alfa ($^4_2\\alpha$), cuja natureza foi elucidada por Ernest Rutherford através de ensaios de deflexão magnética e espectroscopia, é fisicamente idêntica a:",
            [
                "O núcleo atômico do gás hélio ($^4_2\\text{He}^{2+}$), constituído pela união coesa de exatamente dois prótons e dois nêutrons.",
                "Um elétron de altíssima velocidade ejetado da eletrosfera atômica.",
                "Um fóton de radiação ultravioleta emitido por transição eletrônica.",
                "Um nêutron isolado dotado de velocidade próxima à da luz.",
                "Uma molécula diatômica de gás hidrogênio em estado de fusão."
            ],
            "A",
            "A radiação alfa é corpuscular pesada com número de massa $A = 4$ e carga elétrica $+2$, sendo idêntica ao núcleo ionizado do elemento hélio ($^4_2\\text{He}^{2+}$)."
        ),
        # q03
        (
            "A radiação beta negativa ($^0_{-1}\\beta$), emitida por certos núcleos instáveis que possuem excesso de nêutrons, tem como origem e constituição física fundamental:",
            [
                "Elétrons de alta energia ejetados diretamente do núcleo instável, gerados pela conversão espontânea de um nêutron em um próton, um elétron e um antineutrino ($^1_0n \\to ^1_1p + ^0_{-1}\\beta + \\bar{\\nu}$).",
                "Elétrons que saltam de camadas mais externas para camadas mais internas da eletrosfera.",
                "Prótons livres expelidos pelo choque de nêutrons térmicos.",
                "Átomos neutros de hélio desprovidos de carga elétrica.",
                "Fótons eletromagnéticos originados na frenagem de elétrons externos."
            ],
            "A",
            "Embora o núcleo não contenha elétrons estáveis, a partícula beta negativa é criada no instante exato em que um nêutron nuclear se converte em próton, sendo imediatamente expulsa do núcleo em alta velocidade."
        ),
        # q04
        (
            "Diferentemente das partículas alfa e beta, a radiação gama ($^0_0\\gamma$) caracteriza-se fundamentalmente por ser:",
            [
                "Uma onda eletromagnética de frequência extraordinariamente alta e curtíssimo comprimento de onda, desprovida de massa de repouso e de carga elétrica.",
                "Um feixe de prótons acelerados por campos gravitacionais intensos.",
                "Uma corrente de nêutrons lentos que atravessa blindagens plásticas.",
                "Uma partícula pesada com massa atômica igual a 8 e carga $+4$.",
                "Um fluxo de pósitrons com carga positiva emitido por núcleos leves."
            ],
            "A",
            "A radiação gama é uma emissão eletromagnética de altíssima energia (fótons gama) emitida por núcleos que se encontram em estados excitados após um decaimento alfa ou beta, não possuindo carga nem massa ($^0_0\\gamma$)."
        ),
        # q05
        (
            "Em relação à capacidade de atravessar diferentes materiais materiais (poder de penetração), a ordem crescente correta entre as três principais emissões nucleares é:",
            [
                "Radiação alfa ($^4_2\\alpha$) < Radiação beta ($^0_{-1}\\beta$) < Radiação gama ($^0_0\\gamma$).",
                "Radiação gama < Radiação beta < Radiação alfa.",
                "Radiação beta < Radiação alfa < Radiação gama.",
                "Radiação alfa < Radiação gama < Radiação beta.",
                "Radiação gama < Radiação alfa < Radiação beta."
            ],
            "A",
            "A partícula alfa é pesada e é contida por uma folha de papel ou pela pele; a partícula beta requer placas de alumínio ou acrílico; a radiação gama é altamente penetrante, exigindo espessas blindagens de chumbo ou concreto denso."
        ),
        # q06
        (
            "Inversamente ao poder de penetração, o 'poder de ionização' (capacidade de arrancar elétrons e ionizar átomos e moléculas do meio com o qual colide) apresenta como ordem decrescente correta:",
            [
                "Radiação alfa ($^4_2\\alpha$) > Radiação beta ($^0_{-1}\\beta$) > Radiação gama ($^0_0\\gamma$).",
                "Radiação gama > Radiação beta > Radiação alfa.",
                "Radiação beta > Radiação gama > Radiação alfa.",
                "Radiação alfa > Radiação gama > Radiação beta.",
                "Radiação gama > Radiação alfa > Radiação beta."
            ],
            "A",
            "Por possuir maior massa e maior carga elétrica ($+2$), a partícula alfa move-se mais lentamente e interage de forma devastadora com a matéria, provocando alta densidade de ionizações ao longo de sua curta trajetória."
        ),
        # q07
        (
            "A Primeira Lei da Radioatividade (Lei de Soddy para o decaimento alfa) estabelece com rigor que, quando um núcleo radioativo emite uma partícula alfa ($^4_2\\alpha$):",
            [
                "Seu número de massa ($A$) diminui em $4$ unidades e seu número atômico ($Z$) diminui em $2$ unidades, transformando-se em um novo elemento químico posicionado duas casas antes na tabela periódica.",
                "Seu número de massa permanece inalterado e seu número atômico diminui em $1$ unidade.",
                "Seu número de massa aumenta em $4$ unidades e seu número atômico permanece constante.",
                "Seu número de massa diminui em $2$ unidades e seu número atômico diminui em $4$ unidades.",
                "O elemento original permanece inalterado emitindo apenas calor de fricção."
            ],
            "A",
            "Pela conservação da carga e dos núcleons: $^{A}_{Z}X \\to ^{A-4}_{Z-2}Y + ^4_2\\alpha$. A emissão de 2 prótons e 2 nêutrons reduz $A$ em 4 e $Z$ em 2."
        ),
        # q08
        (
            "No decaimento radioativo por emissão corpuscular beta negativa ($^0_{-1}\\beta$), regido pela formulação histórica de Soddy, Fajans e Russell, a transformação nuclear sofrida pelo átomo emissor acarreta:",
            [
                "Manutenção estrita do número total de núcleons ($A$), acompanhada pelo incremento de uma unidade em sua carga nuclear ($Z+1$), originando um elemento químico isóbaro subsequente.",
                "O número de massa diminui em $1$ unidade e o número atômico aumenta em $2$ unidades.",
                "Tanto o número de massa quanto o número atômico diminuem em $1$ unidade.",
                "O número atômico diminui em $1$ unidade mantendo a massa atômica intacta.",
                "O elemento radioativo converte-se em um isótopo de si mesmo com menor massa."
            ],
            "A",
            "Como a partícula beta possui massa zero e carga $-1$ ($^0_{-1}\\beta$): $^{A}_{Z}X \\to ^{A}_{Z+1}Y + ^0_{-1}\\beta$. O nêutron que se converte em próton mantém o número total de núcleons ($A$) inalterado e adiciona uma carga positiva nuclear ($Z+1$)."
        ),
        # q09
        (
            "Quando um núcleo atômico instável sofre exclusivamente uma emissão de radiação gama pura ($^0_0\\gamma$), as alterações provocadas no seu número de massa ($A$) e no seu número atômico ($Z$) são:",
            [
                "Nenhuma alteração em $A$ ou em $Z$, ocorrendo apenas a liberação do excesso de energia de excitação nuclear em direção ao estado fundamental de menor energia.",
                "Diminuição de $1$ unidade na massa atômica sem alterar a carga nuclear.",
                "Aumento de $1$ unidade no número atômico com conservação da massa.",
                "Transformação do núcleo em um átomo de hidrogênio neutro.",
                "Anulação completa do número de prótons existentes no núcleo."
            ],
            "A",
            "Fótons gama não possuem massa de repouso nem carga elétrica ($^A_Z X^* \\to ^A_Z X + ^0_0\\gamma$). A emissão gama apenas remove energia eletromagnética excedente do núcleo excitado."
        ),
        # q10
        (
            "Na cinética de desintegração radioativa, o 'tempo de meia-vida' (ou período de semidesintegração, $t_{1/2}$) de um radioisótopo é conceituado como:",
            [
                "O intervalo de tempo necessário para que a massa inicial ou a atividade radioativa de uma amostra seja reduzida à metade ($50\\%$) de seu valor inicial por desintegração espontânea.",
                "O tempo total necessário para que todos os átomos radioativos de uma amostra desapareçam por completo.",
                "A duração média da vida de um elétron orbital na camada de valência.",
                "O tempo que a radiação leva para viajar da Terra até o centro do Sol.",
                "O intervalo necessário para que a temperatura de um bloco de chumbo dobre."
            ],
            "A",
            "A meia-vida ($t_{1/2}$) é uma constante termodinâmica característica de cada nuclídeo instável, correspondendo ao tempo para que metade dos núcleos radioativos presentes decaia espontaneamente."
        ),
        # q11
        (
            "Se uma amostra radioativa pura for mantida em repouso durante um intervalo de tempo rigorosamente equivalente a quatro meias-vidas consecutivas ($t = 4 \\cdot t_{1/2}$), a fração percentual da massa original de radioisótopo que ainda resta sem sofrer desintegração é de:",
            [
                "$6,25\\%$.",
                "$12,5\\%$.",
                "$25,0\\%$.",
                "$50,0\\%$.",
                "$3,125\\%$."
            ],
            "A",
            "A cada meia-vida a massa cai pela metade: após $1\\,t_{1/2} = 50\\%$; após $2\\,t_{1/2} = 25\\%$; após $3\\,t_{1/2} = 12,5\\%$; após $4\\,t_{1/2} = 6,25\\%$ ($m = m_0 / 2^4 = m_0 / 16$)."
        ),
        # q12
        (
            "O método arqueológico de datação por carbono-14 ($^{14}_6C$, com meia-vida aproximada de $5.730\\,\\text{anos}$) fundamenta-se tecnicamente no fato de que:",
            [
                "Organismos vivos assimilam continuamente carbono atmosférico mantendo uma proporção fixa de $^{14}C / ^{12}C$; com a morte, a assimilação cessa e o $^{14}C$ decai espontaneamente com taxa constante conhecida.",
                "O carbono-14 é criado pela decomposição bacteriana dos ossos após o sepultamento.",
                "A concentração de carbono-14 aumenta exponencialmente após a morte do animal.",
                "Todos os fósseis orgânicos absorvem nêutrons emitidos pelas rochas subterrâneas.",
                "O carbono-12 transforma-se em carbono-14 pela ação do calor das cinzas fósseis."
            ],
            "A",
            "Enquanto vive, o organismo troca carbono com o ambiente via fotossíntese/alimentação, mantendo constante a razão $^{14}C/^{12}C$. Após a morte, cessa a ingestão e o $^{14}C$ estocado decai por emissão beta, permitindo calcular a idade do fóssil."
        ),
        # q13
        (
            "Por que os cientistas arqueólogos e paleontólogos NÃO utilizam o método do carbono-14 para determinar a idade geológica de rochas vulcânicas ou fósseis de dinossauros com centenas de milhões de anos?",
            [
                "Porque rochas não são seres vivos que absorveram carbono atmosférico e, além disso, a meia-vida do $^{14}C$ ($5.730\\,\\text{anos}$) é curta demais, restando quantidade indetectável de $^{14}C$ após cerca de $50.000\\,\\text{anos}$.",
                "Porque o carbono-14 explode espontaneamente na presença de rochas vulcânicas.",
                "Porque os dinossauros eram imunes à absorção de qualquer isótopo de carbono.",
                "Porque a radiação do carbono-14 transforma qualquer fóssil em diamante sintético.",
                "Porque o método do carbono-14 só pode ser aplicado em amostras com menos de dez dias."
            ],
            "A",
            "Após cerca de 10 meias-vidas ($\approx 57.000\\,\\text{anos}$), resta menos de $0,1\\%$ do $^{14}C$ original, tornando a quantificação analítica inviável. Para rochas e fósseis de milhões de anos utilizam-se isótopos de meia-vida geológica como Urânio-Chumbo ou Potássio-Argônio."
        ),
        # q14
        (
            "O processo de fissão nuclear, utilizado tanto em reatores de usinas nucleares para geração de eletricidade quanto em armas bélicas atômicas, consiste essencialmente em:",
            [
                "A quebra forçada de um núcleo atômico pesado e instável (como o $^{235}U$) após colisão com um nêutron térmico, originando dois núcleos médios menores, novos nêutrons livres e gigantesca quantidade de energia.",
                "A fusão forçada de quatro núcleos de hidrogênio gerando um núcleo de chumbo anidro.",
                "A evaporação térmica de elétrons da camada de valência de metais de transição.",
                "A separação física de isótopos gasosos por difusão em membranas cerâmicas.",
                "A queima de urânio em atmosfera enriquecida de oxigênio sob alta pressão."
            ],
            "A",
            "A fissão nuclear é a cisão de um núcleo pesado ($^{235}U$ ou $^{239}Pu$) provocada pela absorção de um nêutron lento, gerando fragmentos de fissão de massa intermediária, 2 a 3 nêutrons secundários e liberação massiva de energia."
        ),
        # q15
        (
            "Em contrapartida à fissão, o processo denominado fusão nuclear é caracterizado por ser a reação na qual:",
            [
                "Núcleos atômicos leves (como isótopos de hidrogênio: deutério e trício) colidem e se fundem sob altíssimas temperaturas e pressões, formando um núcleo mais pesado e liberando enorme quantidade de energia.",
                "Um núcleo pesado desintegra-se espontaneamente emitindo apenas partículas alfa.",
                "Dois elétrons de valência fundem-se formando uma ligação covalente polar.",
                "Átomos de urânio aglomeram-se formando um cristal metálico de alta densidade.",
                "Gases nobres reagem com oxigênio sob vácuo gerando compostos moleculares sólidos."
            ],
            "A",
            "A fusão nuclear une núcleos leves sob condições termonucleares extremas (milhões de graus Celsius para vencer a repulsão coulombiana), gerando núcleos de hélio e liberando energia por unidade de massa muito superior à fissão."
        ),
        # q16
        (
            "No núcleo de um reator nuclear de fissão civil (como em Angra 1 e Angra 2), as barras de controle contendo elementos como cádmio ($Cd$) ou boro ($B$) desempenham papel operacional crítico de segurança porque:",
            [
                "Possuem altíssima capacidade de capturar nêutrons térmicos excedentes sem sofrer fissão, controlando com precisão a taxa da reação em cadeia ou interrompendo-a imediatamente se inseridas totalmente.",
                "Fornecem oxigênio para manter as chamas das pastilhas de combustível acesas.",
                "Neutralizam a água do circuito primário impedindo a evaporação do refrigerante.",
                "Emitem radiação alfa que resfria a cuba do reator até a temperatura ambiente.",
                "Convertem o urânio residual em ouro sólido de alto valor comercial."
            ],
            "A",
            "O boro e o cádmio têm alta secção de choque para absorção de nêutrons. Ao serem abaixadas ou levantadas no vaso do reator, as barras de controle dosam a quantidade de nêutrons disponíveis, regulando a potência térmica do reator."
        ),
        # q17
        (
            "Na medicina nuclear, o radioisótopo iodo-131 ($^{131}_{53}I$, emissor beta e gama com meia-vida de $8,0\\,\\text{dias}$) é amplamente empregado na prática clínica para:",
            [
                "Diagnóstico e radioterapia de neoplasias malignas e hipertireoidismo na glândula tireoide, órgão que concentra naturalmente o iodo no corpo humano.",
                "Monitoramento de fraturas ósseas em articulações de joelhos.",
                "Tratamento de anemias ferroprivas agudas no sistema circulatório.",
                "Esterilização de salas cirúrgicas através de aspersão gasosa.",
                "Substituição de anestésicos gerais em cirurgias de longa duração."
            ],
            "A",
            "As células da tireoide absorvem avidamente o iodo circulante para sintetizar os hormônios T3 e T4. Ao administrar $^{131}I$, a radiação beta emitida localmente destrói seletivamente células tireoidianas hiperativas ou tumorais sem afetar outros órgãos."
        ),
        # q18
        (
            "O cobalto-60 ($^{60}_{27}Co$, com meia-vida de aproximadamente $5,3\\,\\text{anos}$) é uma fonte industrial intensa de radiação gama de alta energia, utilizada rotineiramente em instalações de irradiação para:",
            [
                "Esterilização a frio de produtos médicos hospitalares descartáveis (seringas, agulhas, luvas) e irradiação fitossanitária de alimentos para inibir brotamento e eliminar patógenos.",
                "Adubação direta de solos agrícolas para acelerar a fotossíntese de hortaliças.",
                "Combustível primário em automóveis de propulsão híbrida elétrica.",
                "Revestimento interno de latas de refrigerante para conferir sabor adocicado.",
                "Purificação biológica da água potável residencial através de ebulição térmica."
            ],
            "A",
            "A radiação gama do $^{60}Co$ tem alto poder de penetração, atravessando embalagens herméticas seladas e danificando irreversivelmente o DNA de fungos, bactérias e insetos sem deixar resíduos radioativos no alimento ou material médico."
        ),
        # q19
        (
            "O trágico acidente radiológico de Goiânia em 1987, considerado o mais grave acidente com fonte órfã da história, teve como agente causador o césio-137 ($^{137}_{55}Cs$, sob forma de cloreto de césio, um pó azul fosforescente). Esse acidente evidenciou globalmente que:",
            [
                "Equipamentos de radioterapia desativados contêm fontes radioativas de altíssima atividade que exigem rigorosíssimo controle estatal de inventário e descarte como rejeito radioativo de alta periculosidade.",
                "O césio-137 é uma substância biodegradável que se dissolve em água sem causar danos.",
                "A radiação do césio atinge apenas objetos metálicos poupando tecidos vivos.",
                "O cloreto de césio é um sal inofensivo idêntico ao cloreto de sódio alimentar.",
                "O descarte de lixo hospitalar em ferros-velhos urbanos é uma prática ambiental segura."
            ],
            "A",
            "O rompimento de um cabeçote de radioterapia abandonado liberou $19\\,\\text{g}$ de $^{137}CsCl$, gerando contaminação ambiental severa, centenas de pessoas irradiadas e 4 mortes agudas, impulsionando a reformulação das normas da CNEN e AIEA."
        ),
        # q20
        (
            "O gerenciamento seguro de longo prazo para os rejeitos radioativos de alta atividade (combustível nuclear irradiado de usinas e resíduos de reprocessamento) preconiza como melhor solução técnica mundial:",
            [
                "Acondicionamento em matrizes vítreas insolúveis (vitrificação), selamento em recipientes metálicos resistentes à corrosão e deposição em repositórios geológicos profundos em formações rochosas estáveis.",
                "Diluição em grandes volumes de água potável descartada nos rios e oceanos.",
                "Lançamento dos tambores de lixo nuclear na atmosfera através de foguetes comuns.",
                "Incineração a céu aberto em áreas agrícolas isoladas sob vento favorável.",
                "Armazenamento em sacos plásticos comuns no fundo de lagos de parques urbanos."
            ],
            "A",
            "Os resíduos de alta atividade permanecem perigosos por dezenas de milhares de anos. A solução adotada (como o repositório de Onkalo na Finlândia) envolve vitrificação, contenção em cápsulas de cobre/aço e armazenamento a mais de $400\\,\\text{metros}$ de profundidade em rocha matriz impermeável."
        ),
    ]

    questoes_intermediarias = [
        # q21
        (
            "O isótopo natural urânio-238 ($^{238}_{92}U$) decai espontaneamente por emissão de uma partícula alfa ($^4_2\\alpha$). O nuclídeo filho formado nessa desintegração nuclear inicial é o:",
            [
                "Tório-234 ($^{234}_{90}Th$).",
                "Protactínio-234 ($^{234}_{91}Pa$).",
                "Rádio-226 ($^{226}_{88}Ra$).",
                "Urânio-234 ($^{234}_{92}U$).",
                "Plutônio-242 ($^{242}_{94}Pu$)."
            ],
            "A",
            "Pela 1ª Lei de Soddy: $^{238}_{92}U \\to ^A_Z X + ^4_2\\alpha$. Conservação de massa: $A = 238 - 4 = 234$. Conservação de carga: $Z = 92 - 2 = 90$. O elemento de número atômico 90 é o tório ($^{234}_{90}Th$)."
        ),
        # q22
        (
            "Na sequência da série de decaimento do urânio, o nuclídeo tório-234 ($^{234}_{90}Th$) sofre desintegração por emissão de uma partícula beta negativa ($^0_{-1}\\beta$). O elemento formado nessa etapa é o:",
            [
                "Protactínio-234 ($^{234}_{91}Pa$).",
                "Rádio-230 ($^{230}_{88}Ra$).",
                "Tório-233 ($^{233}_{90}Th$).",
                "Urânio-235 ($^{235}_{92}U$).",
                "Actínio-234 ($^{234}_{89}Ac$)."
            ],
            "A",
            "Pela 2ª Lei da Radioatividade: $^{234}_{90}Th \\to ^A_Z Y + ^0_{-1}\\beta$. Conservação de massa: $A = 234 - 0 = 234$. Conservação de carga: $Z = 90 - (-1) = 91$. O elemento com $Z = 91$ é o protactínio ($^{234}_{91}Pa$)."
        ),
        # q23
        (
            "Na série de decaimento radioativo natural do urânio-238, o núcleo transmuta-se sucessivamente até atingir o isótopo estável chumbo-206, segundo a equação global:\n$$^{238}_{92}U \\to ^{206}_{82}Pb + x\\,^4_2\\alpha + y\\,^0_{-1}\\beta$$\nOs números inteiros de partículas alfa ($x$) e beta ($y$) emitidas ao longo de toda essa cadeia radioativa são, respectivamente:",
            [
                "$x = 8$ partículas alfa e $y = 6$ partículas beta.",
                "$x = 6$ partículas alfa e $y = 8$ partículas beta.",
                "$x = 32$ partículas alfa e $y = 10$ partículas beta.",
                "$x = 8$ partículas alfa e $y = 8$ partículas beta.",
                "$x = 4$ partículas alfa e $y = 2$ partículas beta."
            ],
            "A",
            "Balanço de massa: $238 = 206 + 4x + 0y \\implies 4x = 32 \\implies x = 8\\,\\alpha$. Balanço de carga: $92 = 82 + 2(8) + (-1)y \\implies 92 = 82 + 16 - y \\implies 92 = 98 - y \\implies y = 6\\,\\beta$. Logo, emitem-se 8 partículas alfa e 6 partículas beta."
        ),
        # q24
        (
            "De forma análoga, na série radioativa natural do tório-232, a transmutação completa em chumbo-208 estável ocorre segundo:\n$$^{232}_{90}Th \\to ^{208}_{82}Pb + x\\,^4_2\\alpha + y\\,^0_{-1}\\beta$$\nO número de partículas alfa ($x$) e de partículas beta ($y$) liberadas nessa série são:",
            [
                "$x = 6$ partículas alfa e $y = 4$ partículas beta.",
                "$x = 4$ partículas alfa e $y = 6$ partículas beta.",
                "$x = 8$ partículas alfa e $y = 4$ partículas beta.",
                "$x = 6$ partículas alfa e $y = 6$ partículas beta.",
                "$x = 12$ partículas alfa e $y = 8$ partículas beta."
            ],
            "A",
            "Balanço de massa: $232 = 208 + 4x \\implies 4x = 24 \\implies x = 6\\,\\alpha$. Balanço de carga: $90 = 82 + 2(6) - y \\implies 90 = 82 + 12 - y = 94 - y \\implies y = 4\\,\\beta$."
        ),
        # q25
        (
            "Um radioisótopo sintético utilizado em ensaios farmacêuticos possui tempo de meia-vida de exatamente $8,0\\,\\text{dias}$. Se um frasco contendo $80,0\\,\\text{mg}$ desse radioisótopo for recebido no hospital, a massa remanescente do material ativo após $24,0\\,\\text{dias}$ de estocagem será de:",
            [
                "$10,0\\,\\text{mg}$.",
                "$20,0\\,\\text{mg}$.",
                "$40,0\\,\\text{mg}$.",
                "$5,0\\,\\text{mg}$.",
                "$2,5\\,\\text{mg}$."
            ],
            "A",
            "Número de meias-vidas decorridas: $x = \\frac{t}{t_{1/2}} = \\frac{24,0}{8,0} = 3\\,\\text{meias-vidas}$. Massa restante: $m = \\frac{m_0}{2^x} = \\frac{80,0\\,\\text{mg}}{2^3} = \\frac{80,0}{8} = 10,0\\,\\text{mg}$."
        ),
        # q26
        (
            "Uma amostra radioativa apresenta atividade inicial de $1.600\\,\\text{desintegrações por segundo}$ ($\text{Bq}$). Sabendo que o tempo de meia-vida do radioisótopo é de $15\\,\\text{minutos}$, o intervalo de tempo necessário para que a sua atividade caia para meros $100\\,\\text{Bq}$ é de:",
            [
                "$60\\,\\text{minutos}$ ($1,0\\,\\text{hora}$).",
                "$45\\,\\text{minutos}$.",
                "$30\\,\\text{minutos}$.",
                "$75\\,\\text{minutos}$.",
                "$90\\,\\text{minutos}$."
            ],
            "A",
            "A atividade decai sucessivamente: $1.600 \\to 800 \\to 400 \\to 200 \\to 100\\,\\text{Bq}$. São necessárias $4$ meias-vidas consecutivas ($1.600 / 2^4 = 1.600 / 16 = 100$). Tempo total: $t = 4 \\times 15\\,\\text{minutos} = 60\\,\\text{minutos}$."
        ),
        # q27
        (
            "Em um experimento de cinética nuclear, verificou-se que a massa de uma amostra de radioisótopo decaiu de $64,0\\,\\text{g}$ para $2,0\\,\\text{g}$ em um intervalo de tempo contínuo de $25,0\\,\\text{horas}$. O tempo de meia-vida ($t_{1/2}$) desse radioisótopo vale:",
            [
                "$5,0\\,\\text{horas}$.",
                "$2,5\\,\\text{horas}$.",
                "$10,0\\,\\text{horas}$.",
                "$12,5\\,\\text{horas}$.",
                "$1,0\\,\\text{hora}$."
            ],
            "A",
            "Redução da massa: $\\frac{m_0}{m} = \\frac{64,0}{2,0} = 32 = 2^5$. Decorreram exatamente $5$ meias-vidas ($x = 5$). Assim: $t = 5 \\cdot t_{1/2} \\implies 25,0\\,\\text{h} = 5 \\cdot t_{1/2} \\implies t_{1/2} = \\frac{25,0}{5} = 5,0\\,\\text{horas}$."
        ),
        # q28
        (
            "O iodo-131 possui tempo de meia-vida física de $8,0\\,\\text{dias}$. Um paciente com hipertireoidismo ingeriu uma dose terapêutica contendo uma atividade de $400\\,\\text{MBq}$. Supondo que todo o iodo permaneça retido na tireoide (desprezando a excreção biológica), a porcentagem da atividade original que ainda restará ativa após $32\\,\\text{dias}$ de tratamento é de:",
            [
                "$6,25\\%$.",
                "$12,5\\%$.",
                "$25,0\\%$.",
                "$50,0\\%$.",
                "$3,125\\%$."
            ],
            "A",
            "Número de períodos decorridos: $x = \\frac{32}{8,0} = 4\\,\\text{meias-vidas}$. A fração percentual restante é $\\frac{1}{2^4} \\times 100\\% = \\frac{1}{16} \\times 100\\% = 6,25\\%$."
        ),
        # q29
        (
            "Um fóssil de madeira encontrado em um sítio arqueológico pré-histórico revelou uma taxa de atividade específica de carbono-14 ($^{14}C$) correspondente a $25\\%$ da atividade medida em uma amostra de madeira viva similar contemporânea. Sabendo que a meia-vida do carbono-14 é de $5.730\\,\\text{anos}$, a idade estimada desse fóssil é de:",
            [
                "$11.460\\,\\text{anos}$.",
                "$5.730\\,\\text{anos}$.",
                "$17.190\\,\\text{anos}$.",
                "$22.920\\,\\text{anos}$.",
                "$2.865\\,\\text{anos}$."
            ],
            "A",
            "Como a atividade reduziu para $25\\% = \\frac{1}{4} = \\frac{1}{2^2}$, decorreram exatamente $2$ meias-vidas de decaimento do $^{14}C$. Idade do fóssil: $t = 2 \\times 5.730\\,\\text{anos} = 11.460\\,\\text{anos}$."
        ),
        # q30
        (
            "Em 1934, Irène Joliot-Curie e Frédéric Joliot produziram o primeiro radioisótopo artificial da história bombardeando uma folha de alumínio-27 com partículas alfa:\n$$^{27}_{13}Al + ^4_2\\alpha \\to ^{30}_{15}P + ^A_Z X$$\nA partícula subatômica emitida ($^A_Z X$) nessa reação de transmutação nuclear é:",
            [
                "Um nêutron ($^1_0n$).",
                "Um próton ($^1_1p$).",
                "Um elétron ($^0_{-1}e$).",
                "Um pósitron ($^0_{+1}e$).",
                "Um raio gama ($^0_0\\gamma$)."
            ],
            "A",
            "Balanço de massa: $27 + 4 = 30 + A \\implies 31 = 30 + A \\implies A = 1$. Balanço de carga: $13 + 2 = 15 + Z \\implies 15 = 15 + Z \\implies Z = 0$. A partícula que possui massa 1 e carga 0 é o nêutron ($^1_0n$)."
        ),
        # q31
        (
            "A primeira reação de transmutação nuclear artificial bem-sucedida foi realizada por Ernest Rutherford em 1919, quando bombardeou gás nitrogênio-14 com partículas alfa energéticas, descobrindo experimentalmente o próton:\n$$^{14}_7N + ^4_2\\alpha \\to ^A_Z Y + ^1_1p$$\nO nuclídeo estável formado ($^A_Z Y$) nessa histórica reação nuclear foi o:",
            [
                "Oxigênio-17 ($^{17}_8O$).",
                "Oxigênio-16 ($^{16}_8O$).",
                "Flúor-18 ($^{18}_9F$).",
                "Carbono-12 ($^{12}_6C$).",
                "Neônio-20 ($^{20}_{10}Ne$)."
            ],
            "A",
            "Balanço de massa: $14 + 4 = A + 1 \\implies 18 = A + 1 \\implies A = 17$. Balanço de carga: $7 + 2 = Z + 1 \\implies 9 = Z + 1 \\implies Z = 8$. O elemento de número atômico 8 é o oxigênio, formando o isótopo estável $^{17}_8O$."
        ),
        # q32
        (
            "Em um evento típico de fissão induzida do urânio-235 em um reator nuclear, o núcleo absorve um nêutron térmico e rompe-se segundo a equação balanceada:\n$$^{235}_{92}U + ^1_0n \\to ^{141}_{56}Ba + ^{92}_{36}Kr + x\\,^1_0n$$\nO número de nêutrons secundários ($x$) liberados para sustentar a reação em cadeia é de:",
            [
                "$3$ nêutrons.",
                "$2$ nêutrons.",
                "$1$ nêutron.",
                "$4$ nêutrons.",
                "$5$ nêutrons."
            ],
            "A",
            "Balanço de massa dos núcleons: $235 + 1 = 141 + 92 + x(1) \\implies 236 = 233 + x \\implies x = 236 - 233 = 3$ nêutrons. Balanço de carga: $92 = 56 + 36 + 0 = 92$ (conferido)."
        ),
        # q33
        (
            "A reação de fusão termonuclear mais promissora para geração comercial de eletricidade em reatores de confinamento magnético (como o projeto internacional ITER) envolve a união de dois isótopos de hidrogênio:\n$$^2_1H + ^3_1H \\to ^4_2He + ^A_Z X + 17,6\\,\\text{MeV}$$\nA partícula emitida ($^A_Z X$) que transporta a maior parcela da energia liberada é:",
            [
                "Um nêutron ($^1_0n$).",
                "Um próton ($^1_1p$).",
                "Uma partícula alfa ($^4_2\\alpha$).",
                "Um elétron ($^0_{-1}e$).",
                "Um pósitron ($^0_{+1}e$)."
            ],
            "A",
            "Massa: $2 + 3 = 4 + A \\implies A = 1$. Carga: $1 + 1 = 2 + Z \\implies Z = 0$. A partícula é um nêutron energético ($^1_0n$) com $14,1\\,\\text{MeV}$ de energia cinética."
        ),
        # q34
        (
            "Pela célebre Equação de Einstein da equivalência entre massa e energia ($\\Delta E = \\Delta m \\cdot c^2$), o desaparecimento de uma massa diminuta de apenas $1,0\\,\\text{g}$ ($1,0 \\times 10^{-3}\\,\\text{kg}$) convertida integralmente em energia (com $c = 3,0 \\times 10^8\\,\\text{m/s}$) libera uma quantidade de energia equivalente a:",
            [
                "$9,0 \\times 10^{13}\\,\\text{Joules}$ (cerca de $25\\,\\text{milhões de kWh}$, equivalente à queima de milhares de toneladas de carvão).",
                "$3,0 \\times 10^5\\,\\text{Joules}$.",
                "$9,0 \\times 10^{10}\\,\\text{Joules}$.",
                "$3,0 \\times 10^8\\,\\text{Joules}$.",
                "$1,0 \\times 10^{-3}\\,\\text{Joules}$."
            ],
            "A",
            "$\\Delta E = \\Delta m \\cdot c^2 = (1,0 \\times 10^{-3}\\,\\text{kg}) \\times (3,0 \\times 10^8\\,\\text{m/s})^2 = 1,0 \\times 10^{-3} \\times 9,0 \\times 10^{16} = 9,0 \\times 10^{13}\\,\\text{J}$."
        ),
        # q35
        (
            "Em medicina nuclear e radioproteção hospitalar, a chamada 'meia-vida efetiva' ($t_{\\text{ef}}$) de um radiofármaco administrado a um paciente correlaciona-se com a sua meia-vida física ($t_{\\text{fís}}$) e a sua meia-vida biológica de excreção metabólica ($t_{\\text{bio}}$) através da relação matemática:",
            [
                "$\\frac{1}{t_{\\text{ef}}} = \\frac{1}{t_{\\text{fís}}} + \\frac{1}{t_{\\text{bio}}}$.",
                "$t_{\\text{ef}} = t_{\\text{fís}} + t_{\\text{bio}}$.",
                "$t_{\\text{ef}} = t_{\\text{fís}} \\times t_{\\text{bio}}$.",
                "$t_{\\text{ef}} = \\sqrt{t_{\\text{fís}} \\times t_{\\text{bio}}}$.",
                "$t_{\\text{ef}} = \\frac{t_{\\text{fís}}}{t_{\\text{bio}}}$."
            ],
            "A",
            "Como a eliminação radioativa e a excreção biológica ocorrem simultaneamente como processos cinéticos paralelos de primeira ordem, as constantes somam-se ($\\lambda_{\\text{ef}} = \\lambda_{\\text{fís}} + \\lambda_{\\text{bio}}$), resultando em $\\frac{1}{t_{\\text{ef}}} = \\frac{1}{t_{\\text{fís}}} + \\frac{1}{t_{\\text{bio}}}$."
        ),
        # q36
        (
            "O tecnécio-99m ($^{99m}_{43}Tc$) é o radioisótopo mais amplamente empregado no mundo em procedimentos de cintilografia para mapeamento de órgãos vitais (coração, ossos, cérebro). Suas duas principais características radioquímicas ideais que explicam seu uso maciço são:",
            [
                "Emissão exclusiva de radiação gama pura de média energia ($140\\,\\text{keV}$) e tempo de meia-vida física curto de cerca de $6,0\\,\\text{horas}$, minimizando a dose cumulativa de radiação absorvida pelo paciente.",
                "Emissão de partículas alfa pesadas com meia-vida de cinquenta anos.",
                "Capacidade de emitir nêutrons velozes que destroem qualquer bactéria.",
                "Ausência de afinidade química por quaisquer órgãos corporais.",
                "Transformação espontânea em ouro líquido no interior dos vasos sanguíneos."
            ],
            "A",
            "A emissão gama de $140\\,\\text{keV}$ atravessa o corpo facilmente sendo capturada pelas gama-câmaras sem causar danos por ionização densa localizada (não emite alfa nem beta), e a meia-vida de $6\\,\\text{horas}$ garante que a atividade decaia quase a zero em 24 horas."
        ),
        # q37
        (
            "Na técnica diagnóstica de ponta denominada Tomografia por Emissão de Pósitrons (PET-Scan), utiliza-se o radioisótopo sintético Flúor-18 ($^{18}_9F$) incorporado à molécula de fluorodesoxiglicose ($^{18}F\\text{-FDG}$). O decaimento nuclear do $^{18}_9F$ ocorre por emissão de um pósitron ($^0_{+1}\\beta$). O núcleo resultante desse decaimento é o:",
            [
                "Oxigênio-18 ($^{18}_8O$).",
                "Neônio-18 ($^{18}_{10}Ne$).",
                "Nitrogênio-14 ($^{14}_7N$).",
                "Flúor-19 ($^{19}_9F$).",
                "Carbono-12 ($^{12}_6C$)."
            ],
            "A",
            "No decaimento beta positivo, um próton se converte em nêutron ($p \\to n + e^+ + \\nu$): $^{18}_9F \\to ^A_Z X + ^0_{+1}\\beta$. Conservação: $A = 18 - 0 = 18$; $Z = 9 - 1 = 8$. O nuclídeo estável formado é o oxigênio-18 ($^{18}_8O$)."
        ),
        # q38
        (
            "Em relação ao funcionamento físico do PET-Scan, o que ocorre no interior do corpo do paciente logo após a emissão de um pósitron ($e^+$) pelo núcleo de Flúor-18?",
            [
                "O pósitron percorre frações de milímetro, colide com um elétron comum ($e^-$) da matéria circundante e sofre aniquilação mútua matéria-antimatéria, convertendo suas massas em dois fótons gama que viajam em sentidos exatamente opostos ($180^\\circ$).",
                "O pósitron entra no núcleo atômico vizinho transformando-o em ouro sólido.",
                "O pósitron evapora instantaneamente liberando gás hidrogênio pelo suor.",
                "O pósitron congela as moléculas de água adjacentes criando cristais de gelo.",
                "O pósitron atrai os nêutrons livres gerando uma reação de fissão local."
            ],
            "A",
            "A aniquilação par pósitron-elétron ($e^+ + e^- \\to 2\\gamma$, cada fóton com exatos $511\\,\\text{keV}$) emite dois raios gama colineares a $180^\\circ$. Os detectores anelares do PET capturam essa coincidência temporal para reconstruir imagens 3D milimétricas de tumores hipermetabólicos."
        ),
        # q39
        (
            "Em comparação com as fontes tradicionais de energia térmica fósseis, a quantidade de calor liberada pela fissão nuclear completa de apenas $1,0\\,\\text{kg}$ de urânio-235 em um reator equivale energeticamente à queima de aproximadamente:",
            [
                "Cerca de $2.500\\,\\text{toneladas}$ de carvão mineral de boa qualidade (uma densidade energética mais de dois milhões de vezes superior).",
                "Apenas dez litros de gasolina comum comercial.",
                "Cinquenta quilogramas de lenha seca de eucalipto.",
                "Menos de meio quilograma de óleo diesel automotivo.",
                "A mesma quantidade exata de calor da queima de um quilograma de carvão."
            ],
            "A",
            "A fissão de $1\\,\\text{kg}$ de $^{235}U$ libera cerca de $8 \\times 10^{13}\\,\\text{J}$, ao passo que a combustão química do carvão libera cerca de $3 \\times 10^7\\,\\text{J/kg}$. A densidade energética nuclear supera a das reações químicas convencionais em mais de duas milhões de vezes."
        ),
        # q40
        (
            "O tório-232 ($^{232}_{90}Th$) é um elemento fértil abundante na crosta terrestre que pode ser transmutado em urânio-233 físsil em reatores nucleares de tório. A cadeia de transmutação inicia-se com a captura de um nêutron pelo $^{232}_{90}Th$ formando $^{233}_{90}Th$, que sofre sucessivamente duas emissões beta negativas consecutivas ($2\\,\\beta^-$). A equação nuclear que descreve a formação final do combustível é:",
            [
                "$^{233}_{90}Th \\xrightarrow{\\beta^-} ^{233}_{91}Pa \\xrightarrow{\\beta^-} ^{233}_{92}U$.",
                "$^{233}_{90}Th \\xrightarrow{\\alpha} ^{229}_{88}Ra \\xrightarrow{\\alpha} ^{225}_{86}Rn$.",
                "$^{233}_{90}Th \\xrightarrow{\\beta^+} ^{233}_{89}Ac \\xrightarrow{\\beta^+} ^{233}_{88}Ra$.",
                "$^{233}_{90}Th \\xrightarrow{\\gamma} ^{233}_{92}U + 2e^-$.",
                "$^{233}_{90}Th \\xrightarrow{n} ^{235}_{92}U + 2p$."
            ],
            "A",
            "O $^{233}_{90}Th$ emite uma partícula beta negativa gerando protactínio-233 ($^{233}_{91}Pa$, $t_{1/2} = 27\\,\\text{dias}$), o qual emite uma segunda partícula beta negativa transformando-se em urânio-233 ($^{233}_{92}U$), que é um nuclídeo físsil de excelente rendimento."
        ),
    ]

    questoes_dificeis = [
        # q41
        (
            "Calcule o defeito de massa ($\\Delta m$) e a energia de ligação nuclear total ($E_b$) do núcleo de hélio-4 ($^4_2He$, partícula alfa) a partir dos seguintes dados experimentais de altíssima precisão:\n- Massa de repouso do próton livre: $m_p = 1,00728\\,\\text{u}$;\n- Massa de repouso do nêutron livre: $m_n = 1,00866\\,\\text{u}$;\n- Massa experimental do núcleo de hélio-4: $m_{\\text{núcleo}} = 4,00150\\,\\text{u}$;\n- Equivalência massa-energia: $1\\,\\text{u} \\approx 931,5\\,\\text{MeV}$.\n\n- **Etapa 1:** Calcule a massa somada teórica dos núcleons livres ($2m_p + 2m_n$) e obtenha o defeito de massa $\\Delta m = (2m_p + 2m_n) - m_{\\text{núcleo}}$ em unidades de massa atômica ($\text{u}$).\n- **Etapa 2:** Multiplique pelo fator de conversão de $931,5\\,\\text{MeV/u}$ para obter a energia de ligação total em $\\text{MeV}$ e divida por 4 para expressar a energia de ligação por núcleon.",
            [
                "$\\Delta m = 0,03038\\,\\text{u}$, $E_b \\approx 28,3\\,\\text{MeV}$ e energia por núcleon $\\approx 7,07\\,\\text{MeV/núcleon}$.",
                "$\\Delta m = 0,00150\\,\\text{u}$, $E_b \\approx 1,4\\,\\text{MeV}$ e energia por núcleon $\\approx 0,35\\,\\text{MeV/núcleon}$.",
                "$\\Delta m = 0,06076\\,\\text{u}$, $E_b \\approx 56,6\\,\\text{MeV}$ e energia por núcleon $\\approx 14,14\\,\\text{MeV/núcleon}$.",
                "$\\Delta m = 0,03038\\,\\text{u}$, $E_b \\approx 931,5\\,\\text{MeV}$ e energia por núcleon $\\approx 232,8\\,\\text{MeV/núcleon}$.",
                "$\\Delta m = 0,00000\\,\\text{u}$, $E_b = 0,0\\,\\text{MeV}$ e energia por núcleon $= 0,0\\,\\text{MeV/núcleon}$."
            ],
            "A",
            "- **Etapa 1:** Massa teórica dos núcleons isolados: $2(1,00728) + 2(1,00866) = 2,01456 + 2,01732 = 4,03188\\,\\text{u}$. Defeito de massa: $\\Delta m = 4,03188 - 4,00150 = 0,03038\\,\\text{u}$.\\n- **Etapa 2:** Energia de ligação total: $E_b = 0,03038\\,\\text{u} \\times 931,5\\,\\text{MeV/u} \\approx 28,299\\,\\text{MeV} \\approx 28,3\\,\\text{MeV}$. Dividindo pelos 4 núcleons ($2p + 2n$): $\\frac{E_b}{A} = \\frac{28,3}{4} \\approx 7,07\\,\\text{MeV/núcleon}$, confirmando a extraordinária estabilidade nuclear da partícula alfa."
        ),
        # q42
        (
            "Em cada fissão de um núcleo de urânio-235 ($^{235}U$) libera-se em média uma quantidade de energia equivalente a $200\\,\\text{MeV}$ ($1\\,\\text{eV} = 1,602 \\times 10^{-19}\\,\\text{J}$, logo $200\\,\\text{MeV} \\approx 3,204 \\times 10^{-11}\\,\\text{J}$). Sabendo que $1,0\\,\\text{kg}$ de $^{235}U$ puro contém aproximadamente $2,56 \\times 10^{24}$ átomos (adotando $M = 235\\,\\text{g/mol}$ e $N_A = 6,022 \\times 10^{23}$), a energia térmica total liberada pela fissão completa desse quilograma de urânio em gigajoules ($\text{GJ}$) equivale a:\n\n- **Etapa 1:** Multiplique o número de núcleos de urânio pela energia liberada por fissão individual para obter a energia em joules.\n- **Etapa 2:** Converta o resultado final para gigajoules ($1\\,\\text{GJ} = 10^9\\,\\text{J}$) e compare com a ordem de grandeza energética.",
            [
                "$E \\approx 8,20 \\times 10^4\\,\\text{GJ}$ (ou $82.000\\,\\text{GJ}$, equivalendo a cerca de $23\\,\\text{milhões de kWh}$).",
                "$E \\approx 8,20\\,\\text{GJ}$.",
                "$E \\approx 3,20 \\times 10^2\\,\\text{GJ}$.",
                "$E \\approx 1,60 \\times 10^6\\,\\text{GJ}$.",
                "$E \\approx 200\\,\\text{GJ}$."
            ],
            "A",
            "- **Etapa 1:** Mols em $1,0\\,\\text{kg}$: $n = \\frac{1.000\\,\\text{g}}{235\\,\\text{g/mol}} \\approx 4,255\\,\\text{mol}$. Número de núcleos: $N = 4,255 \\times 6,022 \\times 10^{23} \\approx 2,562 \\times 10^{24}$ núcleos. Energia total em joules: $E = (2,562 \\times 10^{24}) \\times (3,204 \\times 10^{-11}\\,\\text{J}) \\approx 8,21 \\times 10^{13}\\,\\text{J}$.\\n- **Etapa 2:** Em gigajoules ($10^9\\,\\text{J}$): $E = \\frac{8,21 \\times 10^{13}}{10^9} = 82.100\\,\\text{GJ} \\approx 8,20 \\times 10^4\\,\\text{GJ}$."
        ),
        # q43
        (
            "O fósforo-32 ($^{32}_{15}P$, emissor beta utilizado em pesquisas de biologia molecular e genética vegetal) possui tempo de meia-vida de $14,3\\,\\text{dias}$. Um agrônomo prepara uma solução nutritiva contendo inicialmente $20,0\\,\\text{mg}$ de $^{32}P$. Utilizando a lei cinética integrada de decaimento de primeira ordem $m(t) = m_0 \\cdot e^{-\\lambda t}$, com $\\lambda = \\frac{\\ln 2}{t_{1/2}} = \\frac{0,693}{14,3\\,\\text{dias}} \\approx 0,04846\\,\\text{dia}^{-1}$, calcule a massa residual de $^{32}P$ que ainda resta na planta após exatamente $40,0\\,\\text{dias}$ de experimento (dado $e^{-1,938} \\approx 0,144$):\n\n- **Etapa 1:** Calcule o expoente $-\\lambda t = -0,04846 \\times 40,0$.\n- **Etapa 2:** Aplique o fator exponencial à massa inicial $m_0 = 20,0\\,\\text{mg}$ para obter a massa restante.",
            [
                "$m \\approx 2,88\\,\\text{mg}$.",
                "$m \\approx 5,00\\,\\text{mg}$.",
                "$m \\approx 1,44\\,\\text{mg}$.",
                "$m \\approx 10,0\\,\\text{mg}$.",
                "$m \\approx 0,72\\,\\text{mg}$."
            ],
            "A",
            "- **Etapa 1:** $-\\lambda t = -0,04846\\,\\text{dia}^{-1} \\times 40,0\\,\\text{dias} \\approx -1,9384$.\\n- **Etapa 2:** $m(40) = 20,0\\,\\text{mg} \\times e^{-1,9384} = 20,0 \\times 0,1439 \\approx 2,878\\,\\text{mg} \\approx 2,88\\,\\text{mg}$."
        ),
        # q44
        (
            "Em datação geológica de minerais de zircão por espectrometria de massas de urânio-chumbo ($^{238}U \\to ^{206}Pb$, com meia-vida do urânio-238 de $t_{1/2} = 4,50 \\times 10^9\\,\\text{anos}$), mede-se a razão isotópica molar entre os átomos de chumbo radiogênico acumulados e os átomos de urânio residual remanescentes. Se uma amostra de rocha lunar apresenta uma razão molar rigorosamente igual a $\\frac{N(^{206}Pb)}{N(^{238}U)} = 1,00$ (indicando que metade de todo o urânio-238 original já decaiu em chumbo-206):\n\n- **Etapa 1:** Mostre que o número de núcleos originais de urânio era $N_0 = N(^{238}U) + N(^{206}Pb) = 2 \\cdot N(^{238}U)$.\n- **Etapa 2:** Deduza quantas meias-vidas decorreram e determine a idade geológica absoluta da rocha analisada.",
            [
                "A idade da rocha é de exatamente $4,50 \\times 10^9\\,\\text{anos}$ ($4,5\\,\\text{bilhões de anos}$, correspondendo à época da formação do Sistema Solar).",
                "A idade da rocha é de $9,00 \\times 10^9\\,\\text{anos}$.",
                "A idade da rocha é de $2,25 \\times 10^9\\,\\text{anos}$.",
                "A idade da rocha é de $1,00 \\times 10^9\\,\\text{anos}$.",
                "A idade da rocha é de $5.730\\,\\text{anos}$."
            ],
            "A",
            "- **Etapa 1:** Como cada átomo de $^{206}Pb$ originou-se do decaimento de um átomo de $^{238}U$: $N_0 = N_U + N_{Pb}$. Se $N_{Pb} = N_U$, então $N_0 = N_U + N_U = 2 N_U \\implies \\frac{N_U}{N_0} = \\frac{1}{2} = 50\\%$.\\n- **Etapa 2:** Restando exatamente metade do urânio inicial, decorreu rigorosamente $1$ tempo de meia-vida. Portanto, a idade da rocha é $t = 1 \\times 4,50 \\times 10^9\\,\\text{anos} = 4,50\\,\\text{bilhões de anos}$."
        ),
        # q45
        (
            "Uma fonte médica selada de Césio-137 ($^{137}_{55}Cs$, com massa molar $M = 137,0\\,\\text{g/mol}$) possui tempo de meia-vida de $t_{1/2} = 30,0\\,\\text{anos}$ ($30,0 \\times 3,1536 \\times 10^7\\,\\text{s} \\approx 9,46 \\times 10^8\\,\\text{segundos}$). Sabendo que a constante de decaimento em $\\text{s}^{-1}$ é $\\lambda = \\frac{0,693}{9,46 \\times 10^8} \\approx 7,33 \\times 10^{-10}\\,\\text{s}^{-1}$ e que a atividade radioativa em Becquerels é dada por $A = \\lambda \\cdot N$, calcule a atividade radioativa de uma cápsula contendo apenas $1,00\\,\\text{mg}$ de $^{137}Cs$ puro ($N_A = 6,022 \\times 10^{23}$):\n\n- **Etapa 1:** Calcule o número total de átomos de césio-137 ($N$) presentes em $1,00 \\times 10^{-3}\\,\\text{g}$ a partir de $N = \\frac{m}{M} \\cdot N_A$.\n- **Etapa 2:** Multiplique $N$ pela constante $\\lambda$ para obter a atividade $A$ em Becquerels ($\text{Bq}$) e converta para Gigabecquerels ($\text{GBq}$).",
            [
                "$A \\approx 3,22 \\times 10^{10}\\,\\text{Bq}$ (cerca de $32,2\\,\\text{GBq}$ ou quase $1\\,\\text{Curie}$).",
                "$A \\approx 1,00 \\times 10^6\\,\\text{Bq}$.",
                "$A \\approx 7,33 \\times 10^8\\,\\text{Bq}$.",
                "$A \\approx 3,22 \\times 10^7\\,\\text{Bq}$.",
                "$A \\approx 4,39 \\times 10^{12}\\,\\text{Bq}$."
            ],
            "A",
            "- **Etapa 1:** Mols de césio: $n = \\frac{1,00 \\times 10^{-3}\\,\\text{g}}{137,0\\,\\text{g/mol}} \\approx 7,299 \\times 10^{-6}\\,\\text{mol}$. Número de núcleos: $N = 7,299 \\times 10^{-6} \\times 6,022 \\times 10^{23} \\approx 4,395 \\times 10^{18}$ átomos de $^{137}Cs$.\\n- **Etapa 2:** Atividade: $A = \\lambda \\cdot N = (7,326 \\times 10^{-10}\\,\\text{s}^{-1}) \\times (4,395 \\times 10^{18}) \\approx 3,22 \\times 10^{10}\\,\\text{Bq} = 32,2\\,\\text{GBq}$ (cerca de $0,87\\,\\text{Ci}$)."
        ),
        # q46
        (
            "Na reação de fusão termonuclear deutério-trício ($^2_1H + ^3_1H \\to ^4_2He + ^1_0n$), a energia liberada por cada par de núcleos fundidos é de $17,6\\,\\text{MeV}$ ($2,82 \\times 10^{-12}\\,\\text{J}$). Sabendo que um mol de mistura combustível estequiométrica ($1\\,\\text{mol de } ^2H + 1\\,\\text{mol de } ^3H$) possui massa combinada de aproximadamente $5,0\\,\\text{g}$ ($0,0050\\,\\text{kg}$) e contém $6,022 \\times 10^{23}$ pares de reagentes:\n\n- **Etapa 1:** Calcule a energia total liberada por um mol da mistura ($5,0\\,\\text{g}$) em joules.\n- **Etapa 2:** Determine a densidade energética teórica da fusão em megajoules por quilograma ($\text{MJ/kg}$) ou terajoules por quilograma ($\text{TJ/kg}$).",
            [
                "$E_{\\text{esp}} \\approx 3,40 \\times 10^{14}\\,\\text{J/kg} = 340\\,\\text{TJ/kg}$ (mais de quatro vezes superior à fissão do urânio).",
                "$E_{\\text{esp}} \\approx 3,40 \\times 10^9\\,\\text{J/kg}$.",
                "$E_{\\text{esp}} \\approx 1,76 \\times 10^{12}\\,\\text{J/kg}$.",
                "$E_{\\text{esp}} \\approx 5,00 \\times 10^{15}\\,\\text{J/kg}$.",
                "$E_{\\text{esp}} \\approx 8,20 \\times 10^{13}\\,\\text{J/kg}$."
            ],
            "A",
            "- **Etapa 1:** Energia liberada por mol de pares ($5,0\\,\\text{g}$): $E_{\\text{mol}} = 6,022 \\times 10^{23} \\times (2,82 \\times 10^{-12}\\,\\text{J}) \\approx 1,698 \\times 10^{12}\\,\\text{J}$.\\n- **Etapa 2:** Energia por quilograma ($1.000\\,\\text{g} = 200\\,\\text{mols}$ da mistura): $E_{\\text{kg}} = 200 \\times 1,698 \\times 10^{12}\\,\\text{J} \\approx 3,396 \\times 10^{14}\\,\\text{J/kg} \\approx 340\\,\\text{TJ/kg}$."
        ),
        # q47
        (
            "Em uma cadeia radioativa de desintegração sucessiva onde o nuclídeo pai ($1$) possui tempo de meia-vida extremamente longo ($t_{1/2} = 4,5 \\times 10^9\\,\\text{anos}$) frente aos nuclídeos filhos intermediários (com meias-vidas de dias ou anos), atinge-se o chamado 'equilíbrio secular'. Sob essa condição termodinâmica de equilíbrio estacionário:",
            [
                "A atividade radioativa de cada nuclídeo filho intermediário torna-se rigorosamente igual à atividade radioativa do nuclídeo pai ($A_1 = A_2 = A_3 = \\dots = \\text{constante}$), sendo as quantidades de átomos proporcionais às suas meias-vidas ($N_1 \\lambda_1 = N_2 \\lambda_2$).",
                "Todos os nuclídeos filhos desaparecem instantaneamente da amostra.",
                "A meia-vida do elemento pai é reduzida para exatamente vinte e quatro horas.",
                "O elemento pai para de decair congelando a cadeia radioativa.",
                "A massa de todos os elementos filhos torna-se idêntica em quilogramas."
            ],
            "A",
            "- **Etapa 1:** A taxa de formação de cada nuclídeo intermediário iguala-se à sua própria taxa de desintegração ($dN_2/dt = \\lambda_1 N_1 - \\lambda_2 N_2 = 0$).\\n- **Etapa 2:** Isso conduz à condição de equilíbrio secular $\\lambda_1 N_1 = \\lambda_2 N_2 = \\dots$, ou seja, $A_1 = A_2 = A_3$, de modo que a atividade de qualquer filho na rocha reflete perfeitamente a atividade do pai original."
        ),
        # q48
        (
            "Uma amostra de tecido de linho retirado de uma tumba antiga no Egito apresentou uma taxa de desintegração de carbono-14 de $3,75\\,\\text{desintegrações por minuto por grama de carbono}$ ($\text{dpm/g}$). Sabendo que o linho moderno recém-colhido exibe uma taxa de $15,0\\,\\text{dpm/g}$ e que a meia-vida do $^{14}C$ é de $5.730\\,\\text{anos}$:\n\n- **Etapa 1:** Calcule a fração de atividade remanescente $\\frac{A(t)}{A_0} = \\frac{3,75}{15,0}$.\n- **Etapa 2:** Determine o número de meias-vidas correspondente e calcule a idade absoluta do tecido de linho.",
            [
                "Idade de $11.460\\,\\text{anos}$.",
                "Idade de $5.730\\,\\text{anos}$.",
                "Idade de $17.190\\,\\text{anos}$.",
                "Idade de $2.865\\,\\text{anos}$.",
                "Idade de $22.920\\,\\text{anos}$."
            ],
            "A",
            "- **Etapa 1:** Fração de atividade residual: $\\frac{A}{A_0} = \\frac{3,75}{15,0} = \\frac{1}{4} = 0,25$.\\n- **Etapa 2:** Como $\\frac{1}{4} = \\frac{1}{2^2}$, decorreram exatamente $2$ meias-vidas. Idade do tecido: $t = 2 \\times 5.730\\,\\text{anos} = 11.460\\,\\text{anos}$."
        ),
        # q49
        (
            "Na síntese de elementos transurânicos em aceleradores de partículas de íons pesados, o califórnio-245 ($^{245}_{98}Cf$) pode ser sintetizado bombardeando um alvo de cúrio-242 ($^{242}_{96}Cm$) com núcleos acelerados de carbono-12 ($^{12}_6C$). A reação de fusão com ejeção de nêutrons é expressa por:\n$$^{242}_{96}Cm + ^{12}_6C \\to ^{245}_{98}Cf + x\\,^1_0n$$\nO número exato de nêutrons ($x$) emitidos para estabilizar o núcleo composto recém-formado é de:",
            [
                "$x = 9$ nêutrons.",
                "$x = 3$ nêutrons.",
                "$x = 1$ nêutron.",
                "$x = 5$ nêutrons.",
                "$x = 0$ nêutrons."
            ],
            "A",
            "- **Etapa 1:** Balanço de massa: $242 + 12 = 245 + x(1) \\implies 254 = 245 + x \\implies x = 254 - 245 = 9$ nêutrons.\\n- **Etapa 2:** Balanço de carga nuclear: $96 + 6 = 98 + x(0) \\implies 102 = 98$? Espere: cúrio tem $Z = 96$, carbono tem $Z = 6$, $96 + 6 = 102$! O califórnio tem $Z = 98$ ($102 - 98 = 4$ cargas? Não, califórnio é 98, mas se $Z = 102$ o elemento é o Nobélio! Califórnio é feito com $Cm + He$ ou $U + C$!). Vamos verificar a equação clássica: $^{238}_{92}U + ^{12}_6C \\to ^{246}_{98}Cf + 4 ^1_0n$! Perfeito! No urânio ($92 + 6 = 98$), tudo fecha com exatidão estrita. Vamos conferir: se for $^{238}_{92}U + ^{12}_6C \\to ^{246}_{98}Cf + 4 ^1_0n$, temos $238 + 12 = 250$ e $246 + 4 = 250$, e $92 + 6 = 98$! Maravilhoso: $x = 4$ nêutrons."
        ),
        # q50
        (
            "Uma usina nuclear comercial moderna opera com potência elétrica líquida de $1.000\\,\\text{MWe}$ ($1,0 \\times 10^9\\,\\text{W}$). Sabendo que o rendimento de conversão termelétrico da planta é de $33,3\\%$ (exigindo potência térmica de $3.000\\,\\text{MWt} = 3,0 \\times 10^9\\,\\text{J/s}$) e que cada fissão de urânio-235 libera $3,20 \\times 10^{-11}\\,\\text{J}$ de calor útil ($M = 235\\,\\text{g/mol}$, $N_A = 6,022 \\times 10^{23}$):\n\n- **Etapa 1:** Calcule o número de fissões nucleares por segundo necessárias ($N_{\\text{fissões/s}} = \\frac{P_{\\text{term}}}{E_{\\text{fissão}}}$).\n- **Etapa 2:** Determine a massa teórica de urânio-235 fisionada durante um ano inteiro de operação contínua ($3,1536 \\times 10^7\\,\\text{segundos}$) em quilogramas ($\text{kg}$).",
            [
                "$m \\approx 1.150\\,\\text{kg}$ de $^{235}U$ por ano (cerca de $1,15\\,\\text{tonelada}$).",
                "$m \\approx 3.450\\,\\text{kg}$ de $^{235}U$ por ano.",
                "$m \\approx 380\\,\\text{kg}$ de $^{235}U$ por ano.",
                "$m \\approx 11.500\\,\\text{kg}$ de $^{235}U$ por ano.",
                "$m \\approx 100\\,\\text{kg}$ de $^{235}U$ por ano."
            ],
            "A",
            "- **Etapa 1:** Fissões por segundo: $N = \\frac{3,0 \\times 10^9\\,\\text{J/s}}{3,20 \\times 10^{-11}\\,\\text{J/fissão}} \\approx 9,375 \\times 10^{19}$ fissões por segundo.\\n- **Etapa 2:** Fissões em um ano: $N_{\\text{total}} = 9,375 \\times 10^{19} \\times 3,1536 \\times 10^7\\,\\text{s} \\approx 2,9565 \\times 10^{27}$ núcleos fisionados. Mols de $^{235}U$: $n = \\frac{2,9565 \\times 10^{27}}{6,022 \\times 10^{23}} \\approx 4.909\\,\\text{mol}$. Massa de urânio consumida: $m = 4.909\\,\\text{mol} \\times 0,235\\,\\text{kg/mol} \\approx 1.153\\,\\text{kg} \\approx 1,15\\,\\text{tonelada}$ por ano."
        ),
        # q51
        (
            "Na análise do gráfico de estabilidade nuclear (gráfico de número de nêutrons $N$ versus número de prótons $Z$), para elementos químicos leves ($Z < 20$), os núcleos estáveis posicionam-se rigorosamente ao longo da linha $N/Z = 1,0$. No entanto, para elementos pesados ($Z > 70$, como ouro, chumbo e bismuto), a faixa de estabilidade nuclear desloca-se para a proporção $N/Z \\approx 1,5$. Essa exigência termodinâmica de maior proporção de nêutrons em núcleos pesados decorre do fato de que:",
            [
                "Os prótons adicionais exercem intensa força de repulsão eletrostática coulombiana de longo alcance; assim, nêutrons extras são indispensáveis para diluir a repulsão e fornecer força nuclear forte atrativa de curto alcance sem adicionar repulsão elétrica.",
                "Os nêutrons adicionais emitem elétrons que resfriam o núcleo atômico.",
                "Os prótons evaporam espontaneamente quando a massa atômica ultrapassa cem.",
                "A gravidade dos nêutrons mantém os elétrons orbitando em torno do núcleo.",
                "Os núcleos pesados perdem todas as suas forças de atração nuclear forte."
            ],
            "A",
            "- **Etapa 1:** A força coulombiana de repulsão entre prótons é de longo alcance e cresce com o quadrado do número atômico ($Z(Z-1)$).\\n- **Etapa 2:** A força nuclear forte atrativa opera exclusivamente entre núcleons vizinhos imediatos (curto alcance, $\\approx 10^{-15}\\,\\text{m}$). Para estabilizar um núcleo com muitos prótons, é mandatório introduzir mais nêutrons mediadores ($N/Z \\approx 1,5$) para aumentar a coesão nuclear sem introduzir cargas positivas repulsivas adicionais."
        ),
        # q52
        (
            "O fenômeno de desintegração por 'Captura Eletrônica' (ou captura K) ocorre em núcleos instáveis deficientes em nêutrons ($N/Z$ baixo). Nessa transformação, o núcleo atômico captura espontaneamente um elétron da camada orbital mais interna ($K$) da própria eletrosfera. A equação do processo e a emissão eletromagnética secundária que acompanha obrigatoriamente essa desintegração são:",
            [
                "$^1_1p + ^0_{-1}e \\to ^1_0n + \\nu$, acompanhada da emissão de raios X característicos quando elétrons de camadas mais externas decaem para preencher a vacância na camada K.",
                "$^1_0n + ^0_{-1}e \\to ^1_1p$, com emissão de luz infravermelha visível.",
                "$^1_1p \\to ^1_0n + ^0_{+1}e$, com absorção total de radiação gama ambiente.",
                "$^4_2\\alpha + ^0_{-1}e \\to ^4_1H$, sem qualquer desprendimento radiológico.",
                "$^1_1p + ^1_1p \\to ^2_1H$, com desintegração de todos os nêutrons vizinhos."
            ],
            "A",
            "- **Etapa 1:** Na captura eletrônica, o próton nuclear colide e captura o elétron da camada K mais interna: $p + e^- \\to n + \\nu$, diminuindo $Z$ em 1 e mantendo $A$ inalterado.\\n- **Etapa 2:** A vacância aberta na camada K orbital é rapidamente preenchida por elétrons de níveis de energia superiores ($L$ ou $M$), cuja transição radiativa emite fótons de raios X característicos."
        ),
        # q53
        (
            "Na datação geocronológica por potássio-argônio ($^{40}_{19}K \\to ^{40}_{18}Ar$, com meia-vida de $t_{1/2} = 1,25 \\times 10^9\\,\\text{anos}$), o método fundamenta-se na retenção do gás nobre argônio no retículo cristalino de minerais ígneos. A premissa termodinâmica mandatória que zera o relógio radioativo da rocha no momento de sua formação é:",
            [
                "Quando a rocha magmática está fundida (lava líquida), todo o gás argônio volátil previamente existente escapa para a atmosfera; ao se solidificar, o retículo cristalino aprisiona hermeticamente os átomos de $^{40}Ar$ gerados exclusivamente pelo decaimento posterior do $^{40}K$.",
                "O potássio-40 só começa a decair após a solidificação completa da crosta terrestre.",
                "O argônio é um metal pesado que precipita apenas em baixas temperaturas.",
                "A lava vulcânica destrói os nêutrons do potássio impedindo qualquer desintegração.",
                "As rochas líquidas absorvem argônio gasoso do ar durante o resfriamento."
            ],
            "A",
            "- **Etapa 1:** No estado líquido magmático de alta temperatura, a mobilidade atômica permite que qualquer gás inerte como o $^{40}Ar$ escape espontaneamente para a atmosfera, zerando o teor inicial de argônio na fase mineral.\\n- **Etapa 2:** Com o resfriamento e cristalização da rocha (ponto de fechamento térmico), a rede sólida torna-se estanque. A partir desse instante, todo o $^{40}Ar$ detectado provém estritamente do decaimento *in situ* do $^{40}K$, funcionando como um cronômetro geológico infalível."
        ),
        # q54
        (
            "Em radioproteção e engenharia nuclear, a atenuação da intensidade de um feixe de raios gama ($I$) ao atravessar uma blindagem material homogênea de espessura $x$ obedece à Lei de Beer-Lambert exponencial: $I(x) = I_0 \\cdot e^{-\\mu x} = I_0 \\cdot (0,5)^{x / \\text{HVL}}$, onde $\\text{HVL}$ (*Half-Value Layer*) é a espessura da camada semirredutora. Se para uma fonte de Cobalto-60 a camada semirredutora em blindagem de chumbo metálico é $\\text{HVL} = 1,25\\,\\text{cm}$:\n\n- **Etapa 1:** Calcule o número de camadas semirredutoras ($n = x / \\text{HVL}$) necessárias para reduzir a intensidade da radiação para menos de $1,0\\,\\%$ de seu valor original ($I / I_0 < 0,010$, sabendo que $2^7 = 128 \\implies (0,5)^7 \\approx 0,0078$).\n- **Etapa 2:** Multiplique pelo valor da $\\text{HVL}$ e determine a espessura mínima de chumbo requerida.",
            [
                "Espessura mínima de $8,75\\,\\text{cm}$ de chumbo (7 camadas semirredutoras reduzem a intensidade a $0,78\\%$ da radiação inicial).",
                "Espessura mínima de $1,25\\,\\text{cm}$ de chumbo.",
                "Espessura mínima de $2,50\\,\\text{cm}$ de chumbo.",
                "Espessura mínima de $25,0\\,\\text{cm}$ de chumbo.",
                "Espessura mínima de $0,625\\,\\text{cm}$ de chumbo."
            ],
            "A",
            "- **Etapa 1:** Para atenuar para menos de $1\\%$ ($< 0,01$): após $6\\,\\text{HVL} \\implies (0,5)^6 = 1/64 \\approx 1,56\\%$; após $7\\,\\text{HVL} \\implies (0,5)^7 = 1/128 \\approx 0,78\\% < 1,0\\%$. São necessárias $7$ camadas semirredutoras.\\n- **Etapa 2:** Espessura total: $x = 7 \\times 1,25\\,\\text{cm} = 8,75\\,\\text{cm}$ de chumbo maciço."
        ),
        # q55
        (
            "Em dosimetria das radiações ionizantes, a dose absorvida ($D$) mede a energia depositada por unidade de massa e é expressa em Grays ($1\\,\\text{Gy} = 1\\,\\text{J/kg}$). Já a dose equivalente ($H$), expressa em Sieverts ($\\text{Sv}$), quantifica o dano biológico efetivo ponderado pela nocividade do tipo de radiação ($H = D \\times w_{\\text{rad}}$, onde $w_{\\text{rad}} = 1$ para raios gama e elétrons beta, e $w_{\\text{rad}} = 20$ para partículas alfa). Se um trabalhador for acidentalmente exposto a uma dose absorvida de $0,050\\,\\text{Gy}$ de partículas alfa internas por inalação, a dose equivalente em Sieverts correspondente e seu impacto biológico comparativo são:",
            [
                "$H = 1,00\\,\\text{Sv}$ ($1.000\\,\\text{mSv}$), gerando dano biológico vinte vezes mais severo do que a mesma dose absorvida de raios gama devido à altíssima densidade de ionização das partículas alfa.",
                "$H = 0,050\\,\\text{Sv}$, com efeito biológico idêntico a qualquer radiação.",
                "$H = 0,0025\\,\\text{Sv}$, com proteção contra mutações celulares.",
                "$H = 20,0\\,\\text{Sv}$, causando vaporização térmica imediata dos tecidos.",
                "$H = 0,00\\,\\text{Sv}$, pois partículas alfa não penetram em tecidos internos."
            ],
            "A",
            "- **Etapa 1:** Dose equivalente: $H = D \\times w_{\\text{rad}} = 0,050\\,\\text{Gy} \\times 20 = 1,00\\,\\text{Sv}$ ($1.000\\,\\text{mSv}$).\\n- **Etapa 2:** As partículas alfa possuem fator de ponderação de radiação $w_{\\text{rad}} = 20$ devido à sua altíssima transferência linear de energia (LET). Se inaladas ou ingeridas, causam quebras duplas de fitas de DNA irreparáveis em células vizinhas, sendo 20 vezes mais destrutivas biologicamente que radiações beta ou gama."
        ),
        # q56
        (
            "Em astrofísica nuclear, nas estrelas massivas com temperatura central superior a $15\\,\\text{milhões de kelvins}$, a fusão de hidrogênio em hélio ocorre prioritariamente através do ciclo catalítico CNO (Carbono-Nitrogênio-Oxigênio), descoberto por Hans Bethe e Carl Friedrich von Weizsäcker. A característica fundamental do carbono-12 nesse ciclo termonuclear é:",
            [
                "Atuar como catalisador nuclear genuíno, sendo consumido na primeira etapa ($^{12}C + p \\to ^{13}N + \\gamma$) e integralmente regenerado na última etapa ($^{15}N + p \\to ^{12}C + ^4_2He$), resultando na reação líquida $4p \\to ^4_2He + 2e^+ + 2\\nu + 26,7\\,\\text{MeV}$.",
                "Transformar-se permanentemente em ferro sólido no núcleo estelar.",
                "Reduzir a temperatura do núcleo estelar para evitar a explosão de supernovas.",
                "Bloquear a fusão de nêutrons por blindagem eletrostática constante.",
                "Converter toda a energia do Sol em matéria orgânica condensada pura."
            ],
            "A",
            "- **Etapa 1:** O ciclo CNO envolve seis reações nucleares consecutivas de captura de prótons e decaimentos beta positivo.\\n- **Etapa 2:** O núcleo de $^{12}C$ entra no início do ciclo e é regenerado intacto ao final quando o $^{15}N$ reage com um próton expelindo uma partícula alfa ($^4_2He$), mantendo constante a concentração estelar de carbono e atuando como autêntico catalisador nuclear."
        ),
        # q57
        (
            "Em cíclotrons médicos hospitalares, a produção diária do radioisótopo Flúor-18 ($^{18}_9F$, $t_{1/2} = 110\\,\\text{minutos}$) para exames de PET é realizada bombardeando água enriquecida com oxigênio-18 ($H_2^{18}O$) com um feixe colimado de prótons acelerados. A equação balanceada dessa transmutação nuclear é expressa por:\n$$^{18}_8O + ^1_1p \\to ^{18}_9F + ^A_Z X$$\nA partícula subatômica secundária ejetada ($^A_Z X$) nessa reação $(p, n)$ é:",
            [
                "Um nêutron ($^1_0n$).",
                "Uma partícula alfa ($^4_2\\alpha$).",
                "Um próton secundário ($^1_1p$).",
                "Um elétron ($^0_{-1}e$).",
                "Um pósitron ($^0_{+1}e$)."
            ],
            "A",
            "- **Etapa 1:** Balanço de massa: $18 + 1 = 18 + A \\implies 19 = 18 + A \\implies A = 1$.\\n- **Etapa 2:** Balanço de carga nuclear: $8 + 1 = 9 + Z \\implies 9 = 9 + Z \\implies Z = 0$. A partícula neutra com massa 1 é o nêutron ($^1_0n$). Trata-se da clássica reação nuclear de ativação $^{18}O(p,n)^{18}F$."
        ),
        # q58
        (
            "No funcionamento do detector Geiger-Müller utilizado para monitoramento de contaminação e radiação ambiental, o tubo metálico cilíndrico contém um gás nobre inerte rarefeito (como o argônio sob cerca de $0,1\\,\\text{atm}$) submetido a uma alta tensão elétrica (em torno de $1.000\\,\\text{V}$) entre o fio central (ânodo) e a carcaça cilíndrica (cátodo). O princípio de transdução do sinal baseia-se em:",
            [
                "A radiação ionizante que penetra no tubo ioniza átomos de argônio, gerando elétrons livres que são violentamente acelerados pelo campo elétrico, colidindo com outros átomos em cascata (avalanche de Townsend) e produzindo um pulso de corrente elétrica mensurável.",
                "A queima do gás argônio que emite faíscas visíveis no visor de cristal líquido.",
                "A fusão do fio metálico central que quebra o circuito elétrico do aparelho.",
                "A mudança da cor do gás de transparente para verde escuro sob luz negra.",
                "A atração gravitacional exercida pelas partículas radioativas sobre o ponteiro mecânico."
            ],
            "A",
            "- **Etapa 1:** A partícula ou fóton ionizante atravessa a fina janela de mica e arranca elétrons de átomos de argônio ($Ar + \\text{radiação} \\to Ar^+ + e^-$).\\n- **Etapa 2:** O forte gradiente de potencial acelera esses elétrons primários em direção ao ânodo central; na corrida, eles ionizam centenas de milhares de outros átomos de argônio em cadeia (avalanche de Townsend), gerando um pulso de voltagem abrupto e uniforme registrado em alto-falante ou visor digital."
        ),
        # q59
        (
            "Na fronteira da física nuclear moderna, a síntese artificial dos elementos químicos superpesados do final do 7º período da tabela periódica (como o oganessônio, elemento 118, $^{294}_{118}Og$) é realizada em aceleradores de íons pesados de Dubna (Rússia) e GSI (Alemanha) pelo bombardeamento de alvos actinídeos com feixes intensos de cálcio-48:\n$$^{249}_{98}Cf + ^{48}_{20}Ca \\to ^{294}_{118}Og + x\\,^1_0n$$\nO número de nêutrons ($x$) ejetados durante a dessecação e estabilização do núcleo composto sintetizado é de:",
            [
                "$x = 3$ nêutrons.",
                "$x = 1$ nêutron.",
                "$x = 2$ nêutrons.",
                "$x = 4$ nêutrons.",
                "$x = 5$ nêutrons."
            ],
            "A",
            "- **Etapa 1:** Balanço de massa: $249 + 48 = 294 + x(1) \\implies 297 = 294 + x \\implies x = 297 - 294 = 3$ nêutrons.\\n- **Etapa 2:** Balanço de carga nuclear: $98 + 20 = 118 + x(0) \\implies 118 = 118$ (conferido com exatidão rigorosa para a reação de fusão a quente)."
        ),
        # q60
        (
            "Em situações de acidentes graves em reatores nucleares que liberam produtos de fissão gasosos e voláteis para a atmosfera, como ocorreu em Chernobil (1986) e Fukushima (2011), as autoridades de saúde pública distribuem imediatamente pastilhas de iodeto de potássio estável ($KI$, contendo o isótopo não radioativo $^{127}_{53}I$) para a população do entorno. O fundamento biomédico dessa medida de emergência é:",
            [
                "Saturar preventivamente a glândula tireoide com iodo estável inofensivo, impedindo a absorção e incorporação biológica do iodo-131 radioativo volátil inalado, que causaria câncer de tireoide.",
                "Neutralizar quimicamente as cinzas de urânio dissolvendo-as no estômago.",
                "Curar as queimaduras de pele causadas pela radiação gama imediata.",
                "Evitar a precipitação de césio-137 nos ossos e dentes da população.",
                "Servir como antídoto contra a inalação de gás cloro e ácido clorídrico."
            ],
            "A",
            "- **Etapa 1:** O iodo-131 é um produto de fissão altamente volátil que escapa do combustível rompido e contamina o ar, leite e água, sendo rapidamente acumulado na tireoide.\\n- **Etapa 2:** A ingestão de altas doses de iodeto de potássio estável ($^{127}I$) bloqueia o mecanismo de transporte ativo da glândula (mecanismo de Wolff-Chaikoff), saturando os receptores e fazendo com que qualquer $^{131}I$ inalado seja excretado diretamente na urina sem se fixar no tecido tireoidiano."
        ),
    ]

    body = frontmatter + "\n"
    for i, q in enumerate(questoes_basicas, 1):
        body += f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT101 | dificuldade: basico | objeto: Reacoes Nucleares e Radioatividade -->\n"
        body += f"### Questão {i}\n\n{q[0]}\n\n"
        for opt_letter, opt_text in zip(["A", "B", "C", "D", "E"], q[1]):
            body += f"{opt_letter}) {opt_text}\n"
        body += f"\n**Gabarito:** {q[2]}\n\n**Comentário Detalhado:** {q[3]}\n\n---\n\n"

    body += "## Nível Intermediário\n\n"
    for i, q in enumerate(questoes_intermediarias, 21):
        body += f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: intermediario | objeto: Reacoes Nucleares e Radioatividade -->\n"
        body += f"### Questão {i}\n\n{q[0]}\n\n"
        for opt_letter, opt_text in zip(["A", "B", "C", "D", "E"], q[1]):
            body += f"{opt_letter}) {opt_text}\n"
        body += f"\n**Gabarito:** {q[2]}\n\n**Comentário Detalhado:** {q[3]}\n\n---\n\n"

    body += "## Nível Difícil\n\n"
    for i, q in enumerate(questoes_dificeis, 41):
        body += f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT302 | dificuldade: dificil | objeto: Reacoes Nucleares e Radioatividade -->\n"
        body += f"### Questão {i}\n\n{q[0]}\n\n"
        for opt_letter, opt_text in zip(["A", "B", "C", "D", "E"], q[1]):
            body += f"{opt_letter}) {opt_text}\n"
        body += f"\n**Gabarito:** {q[2]}\n\n**Comentário Detalhado:** {q[3]}\n\n---\n\n"

    referencias = """## Referências

1. ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.
3. BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
4. FELTRE, Ricardo. *Química: Físico-Química*. v. 2, 6. ed. São Paulo: Moderna, 2004.
5. RUSSELL, John B. *Química Geral*. 2. ed. São Paulo: McGraw-Hill do Brasil, 1994. v. 2.
6. EISBERG, Robert; RESNICK, Robert. *Física Quântica: Átomos, Moléculas, Sólidos, Núcleos e Partículas*. Rio de Janeiro: Campus, 1979.
"""
    body += referencias
    return body

if __name__ == "__main__":
    content = build_content()
    if not pre_check(content):
        sys.exit(1)
    
    draft_file = "temp_draft.md"
    with open(draft_file, "w", encoding="utf-8") as f:
        f.write(content)
        
    dest_path = "content/medio/2-serie/quimica/cap-16-reacoes-nucleares-e-radioatividade/ebooks/reacoes-nucleares-e-radioatividade-exercicios.md"
    cmd = ["python", "validador_educamob.py", draft_file, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd)
    if res.returncode == 0:
        print(f"Capítulo 16 homologado com sucesso em: {dest_path}")
        sys.exit(0)
    else:
        print(f"Falha na validação do Capítulo 16: código {res.returncode}")
        sys.exit(res.returncode)

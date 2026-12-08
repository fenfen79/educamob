# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 58: Dinâmica de Populações e Relações Ecológicas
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
        "enunciado": "A densidade de uma população biológica em um dado ecossistema é matematicamente definida pela razão entre:",
        "correta": "O número total de indivíduos e a área superficial (ou volume) ocupada.",
        "distratores": [
            "A taxa de natalidade anual e o número de predadores carnívoros locais.",
            "O total de indivíduos mortos e a quantidade de água da chuva acumulada.",
            "A biomassa vegetal produzida e o volume de oxigênio consumido.",
            "O número de fêmeas adultas dividido pela temperatura média em graus Celsius."
        ],
        "res": "A densidade populacional é a relação entre o número de indivíduos (N) e a unidade de espaço (área para terrestres ou volume para aquáticos)."
    },
    {
        "enunciado": "Uma população natural apresentará crescimento e expansão demográfica quando o balanço de suas taxas obedecer à seguinte condição:",
        "correta": "(Natalidade + Imigração) for estritamente maior que (Mortalidade + Emigração).",
        "distratores": [
            "(Natalidade + Mortalidade) for exatamente igual a (Imigração + Emigração).",
            "(Mortalidade + Emigração) superar em dez vezes a (Natalidade + Imigração).",
            "(Natalidade + Emigração) anular compulsoriamente a taxa de imigração líquida.",
            "A taxa de imigração for nula independentemente das outras três variáveis."
        ],
        "res": "O crescimento ocorre quando a soma dos fatores que adicionam indivíduos (N + I) supera os fatores que removem indivíduos (M + E)."
    },
    {
        "enunciado": "O potencial biótico de uma espécie representa a sua capacidade teórica de reprodução e multiplicação quando:",
        "correta": "Inserida em um ambiente ideal e ilimitado, sem qualquer resistência do meio ou predadores.",
        "distratores": [
            "Confinada em um ambiente hipóxico com alta incidência de patógenos letais.",
            "Submetida a severa competição interespecífica por alimentos e espaço seco.",
            "Forçada a realizar reprodução puramente assexuada em laboratório fechado.",
            "Atinge a capacidade de suporte máxima estática permitida pelo ecossistema."
        ],
        "res": "Potencial biótico é a taxa máxima de crescimento populacional sob condições perfeitamente ideais, sem limitações de recursos e sem predadores."
    },
    {
        "enunciado": "Em ecologia de populações, a 'capacidade de suporte' (ou capacidade de carga, representada pela letra K) de um ambiente expressa:",
        "correta": "O número máximo de indivíduos de uma espécie que o ecossistema consegue sustentar de forma estável no longo prazo.",
        "distratores": [
            "A taxa de mutação genética que os filhotes conseguem tolerar antes da morte embrionária.",
            "A velocidade máxima de corrida que um carnívoro atinge durante a perseguição de presas.",
            "A quantidade total de luz solar que atinge o dossel de uma floresta equatorial madura.",
            "O volume de água doce que evapora diariamente de uma bacia hidrográfica costeira."
        ],
        "res": "A capacidade de suporte (K) é o limite populacional superior imposto pela disponibilidade sustentável de recursos do ecossistema."
    },
    {
        "enunciado": "A curva de crescimento logístico (em forma de S), típica de populações em ecossistemas naturais reais, difere do crescimento exponencial puro (curva J) porque:",
        "correta": "Desacelera gradativamente ao aproximar-se da capacidade de suporte do meio (K) devido à resistência ambiental.",
        "distratores": [
            "Apresenta mortalidade nula durante todas as fases do desenvolvimento ontogenético.",
            "Cresce indefinidamente em progressão geométrica rumo ao infinito matemático.",
            "Depende exclusivamente de indivíduos clonados que não realizam divisão meiótica.",
            "Ocorre unicamente quando a temperatura do ambiente permanece abaixo de zero grau."
        ],
        "res": "O crescimento logístico (curva S) reflete a desaceleração provocada pela resistência ambiental (escassez de recursos, espaço), estabilizando em torno de K."
    },
    {
        "enunciado": "Organismos pioneiros oportunistas que adotam a estratégia r exibem um conjunto adaptativo marcado por:",
        "correta": "Alta taxa reprodutiva, prole numerosa de pequeno porte, ciclo vital curto e ausência de cuidado parental.",
        "distratores": [
            "Baixa fecundidade, gestação prolongada, grande porte corporal e intenso cuidado parental.",
            "Populações perfeitamente estáveis que habitam exclusivamente florestas clímax intocadas.",
            "Incapacidade genética de realizar recombinação meiótica durante a gametogênese adulta.",
            "Dieta carnívora estrita de predadores de topo que caçam grandes mamíferos ungulados."
        ],
        "res": "Estrategistas r priorizam quantidade rápida de descendentes pequenos (ex: bactérias, insetos, ervas daninhas) para colonizar ambientes instáveis."
    },
    {
        "enunciado": "Grandes mamíferos que vivem em ambientes estáveis investem na estratégia K, apresentando como características biológicas centrais:",
        "correta": "Reprodução tardia, poucos filhotes por ninhada com expressivo investimento energético e prolongado cuidado parental.",
        "distratores": [
            "Produção de milhares de ovos microscópicos abandonados à própria sorte no solo arenoso.",
            "Ciclo de vida curto completado em menos de duas semanas durante a primavera chuvosa.",
            "Flutuações caóticas de densidade que variam de zero a dez milhões em dias sucessivos.",
            "Mortalidade juvenil de quase cem por cento imediatamente após a eclosão dos ovos."
        ],
        "res": "Estrategistas K maximizam a sobrevivência individual competitiva através de filhotes grandes, gestação longa e forte cuidado parental (curva de sobrevivência tipo I)."
    },
    {
        "enunciado": "Em formigueiros e colmeias de abelhas, indivíduos da mesma espécie mantêm divisão social de trabalho com castas funcionais, embora vivam anatomicamente separados. Essa relação intraespecífica é uma:",
        "correta": "Sociedade.",
        "distratores": [
            "Colônia.",
            "Mutualismo obrigatório.",
            "Comensalismo alimentar.",
            "Competição interespecífica."
        ],
        "res": "Sociedades são relações intraespecíficas harmônicas (+/+) caracterizadas por divisão de trabalho entre indivíduos anatomicamente independentes."
    },
    {
        "enunciado": "A caravela-portuguesa (Physalia physalis) e os corais pétreos são formados por indivíduos da mesma espécie que estão fisicamente unidos entre si. Essa interação intraespecífica é denominada:",
        "correta": "Colônia.",
        "distratores": [
            "Sociedade.",
            "Inquilinismo.",
            "Protocooperação.",
            "Amensalismo."
        ],
        "res": "Colônias são associações intraespecíficas harmônicas (+/+) onde os indivíduos mantêm união anatômica ou fisiológica direta entre si."
    },
    {
        "enunciado": "A interação entre duas espécies diferentes que traz benefícios mútuos obrigatórios para ambas (+/+), de modo que nenhuma delas consegue sobreviver isolada na natureza, denomina-se:",
        "correta": "Mutualismo obrigatório.",
        "distratores": [
            "Protocooperação facultativa.",
            "Comensalismo comensal.",
            "Inquilinismo de abrigo.",
            "Competição por exploração."
        ],
        "res": "O mutualismo obrigatório (como em líquens ou micorrizas) é uma simbiose na qual a interdependência metabólica é indispensável à sobrevivência de ambos."
    },
    {
        "enunciado": "A associação entre líquens, formada pela união íntima entre um fungo (micobionte) e uma alga unicelular ou cianobactéria (fotobionte), constitui um exemplo clássico de:",
        "correta": "Mutualismo obrigatório.",
        "distratores": [
            "Parasitismo estrito.",
            "Predatismo celular.",
            "Comensalismo hídrico.",
            "Amensalismo alelopático."
        ],
        "res": "Nos líquens, a alga/cianobactéria fornece matéria orgânica fotossintética e o fungo fornece abrigo, retenção hídrica e minerais, em dependência mútua."
    },
    {
        "enunciado": "A relação ecológica entre o peixe-palhaço e a anêmona-do-mar, na qual ambos se beneficiam mas conseguem sobreviver independentemente sem a presença do outro, é classificada como:",
        "correta": "Protocooperação (ou mutualismo facultativo).",
        "distratores": [
            "Mutualismo simbiótico obrigatório.",
            "Inquilinismo intraespecífico.",
            "Parasitoidismo letal.",
            "Endossimbiose estrita."
        ],
        "res": "A protocooperação é uma relação interespecífica harmônica (+/+) benéfica para ambas as partes, mas não obrigatória para a sobrevivência."
    },
    {
        "enunciado": "Quando a rêmora fixa-se ao corpo do tubarão por meio de ventosa dorsal para aproveitar restos alimentares sem prejudicar nem beneficiar o tubarão, a relação interespecífica é:",
        "correta": "Comensalismo.",
        "distratores": [
            "Mutualismo obrigatório.",
            "Parasitismo ectodérmico.",
            "Amensalismo quimiotrófico.",
            "Competição direta."
        ],
        "res": "O comensalismo é uma relação interespecífica (+/0) onde uma espécie obtém alimento (comensal) e a outra não é afetada positivamente nem negativamente."
    },
    {
        "enunciado": "Orquídeas e bromélias que se fixam sobre o tronco e galhos de grandes árvores da floresta para obter melhor exposição à luz solar, sem retirar seiva do hospedeiro, estabelecem uma relação de:",
        "correta": "Epifitismo (uma forma de inquilinismo vegetal).",
        "distratores": [
            "Holoparasitismo radicular.",
            "Hemiparasitismo vascular.",
            "Mutualismo simbiótico.",
            "Predatismo foliar."
        ],
        "res": "O epifitismo é uma relação harmônica (+/0) em que a planta epífita usa a árvore apenas como suporte mecânico físico para alcançar luz, sem sugar seiva."
    },
    {
        "enunciado": "O cipó-chumbo (Cuscuta) é uma planta aclorofilada que penetra seus órgãos sugadores (haustórios) até o floema da planta hospedeira para absorver seiva elaborada. O cipó-chumbo é classificado como:",
        "correta": "Holoparasita vegetal.",
        "distratores": [
            "Hemiparasita fotossintetizante.",
            "Planta epífita pura.",
            "Planta carnívora autotrófica.",
            "Vegetal mutualista de raiz."
        ],
        "res": "Holoparasitas são plantas desprovidas de clorofila que parasitam o floema do hospedeiro, extraindo água, sais minerais e açúcares elaborados."
    },
    {
        "enunciado": "Por outro lado, a erva-de-passarinho (Struthanthus) possui folhas verdes com clorofila e realiza fotossíntese, mas extrai água e sais minerais do xilema de árvores hospedeiras. Ela é uma planta:",
        "correta": "Hemiparasita vegetal.",
        "distratores": [
            "Holoparasita obrigatória.",
            "Epífita estrita de copa.",
            "Decompositora de madeira.",
            "Mutualista simbiótica."
        ],
        "res": "Hemiparasitas possuem clorofila e realizam fotossíntese, mas dependem do hospedeiro para obter água e sais minerais (seiva bruta do xilema)."
    },
    {
        "enunciado": "O fungo Penicillium secreta naturalmente a substância antibiótica penicilina no meio em que cresce, inibindo o desenvolvimento de bactérias competidoras vizinhas. Essa interação interespecífica é o:",
        "correta": "Amensalismo (ou antibiose).",
        "distratores": [
            "Comensalismo alimentar.",
            "Inquilinismo de galhos.",
            "Protocooperação metabólica.",
            "Parasitismo intracelular."
        ],
        "res": "O amensalismo (antibiose) é uma relação (-/0) em que uma espécie inibe ou impede o crescimento de outra secretando substâncias químicas, sem ser afetada."
    },
    {
        "enunciado": "A coloração viva e chamativa de certos animais venenosos (como rãs dendrobatídeas e vespas), que serve como alerta visual explícito contra predadores visuais, é denominada:",
        "correta": "Aposematismo (ou coloração de advertência).",
        "distratores": [
            "Camuflagem por homocromia.",
            "Mimetismo batesiano neutro.",
            "Mimetismo críptico do solo.",
            "Polimorfismo genético aleatório."
        ],
        "res": "Aposematismo é o uso de cores conspícuas de alerta (amarelo, vermelho, preto) que avisam os predadores sobre a impalatabilidade ou toxicidade da presa."
    },
    {
        "enunciado": "Quando uma espécie palatável e inofensiva imita com fidelidade o padrão de cores de advertência de uma espécie perigosa ou venenosa para enganar predadores, o fenômeno biológico é o:",
        "correta": "Mimetismo batesiano.",
        "distratores": [
            "Mimetismo mülleriano.",
            "Camuflagem homotípica.",
            "Mutualismo defensivo.",
            "Aposematismo primário."
        ],
        "res": "No mimetismo batesiano (descrito por H. W. Bates), o modelo é tóxico e o mímico é inofensivo, beneficiando-se da repulsa aprendida pelos predadores."
    },
    {
        "enunciado": "Em contrapartida, quando duas ou mais espécies venenosas e impalatáveis convergem evolutivamente para o mesmo padrão visual de cores de advertência, reforçando a aversão de predadores, ocorre o:",
        "correta": "Mimetismo mülleriano.",
        "distratores": [
            "Mimetismo batesiano.",
            "Comensalismo de transporte.",
            "Epifitismo de folhas.",
            "Inquilinismo de tocas."
        ],
        "res": "No mimetismo mülleriano (Fritz Müller), todas as espécies mímicas são tóxicas; a convergência cromática compartilhada acelera a aprendizagem dos predadores."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos e dinâmicas
    # =========================================================================
    {
        "enunciado": "O ecólogo russo G. F. Gause cultivou duas espécies de protozoários ciliados (Paramecium aurelia e Paramecium caudatum) em tubos de ensaio contendo bactérias alimentares. Quando cultivadas separadamente, ambas apresentaram curvas de crescimento logístico normais. Contudo, quando cultivadas juntas no mesmo tubo com recursos alimentares limitados, P. aurelia sobreviveu e P. caudatum foi completamente extinto após 16 dias. Essa clássica pesquisa comprovou:",
        "correta": "O Princípio da Exclusão Competitiva, demonstrando que duas espécies com sobreposição total de nicho não conseguem coexistir em um mesmo ambiente estável.",
        "distratores": [
            "A ocorrência de mutualismo obrigatório que levou à transformação celular de Paramecium caudatum em bactérias do caldo.",
            "O efeito da biomagnificação trófica de toxinas que envenenou os ribossomos de Paramecium aurelia.",
            "A superioridade compulsória da reprodução assexuada de bactérias sobre organismos eucarióticos ciliados.",
            "A existência de mimetismo batesiano que induziu o suicídio meiótico dos protozoários perdedores."
        ],
        "res": "O Princípio da Exclusão Competitiva de Gause postula que competidores que disputam exatamente os mesmos recursos limitantes no mesmo nicho não podem coexistir."
    },
    {
        "enunciado": "Em uma análise de curvas de sobrevivência em ecologia animal, uma população de ostras marinhas que produz mais de um milhão de larvas microscópicas por postura, das quais mais de 99% morrem nas primeiras semanas de vida pelágica, enquadra-se na:",
        "correta": "Curva de sobrevivência do Tipo III (alta mortalidade juvenil com poucos sobreviventes que atingem a velhice).",
        "distratores": [
            "Curva de sobrevivência do Tipo I (baixa mortalidade juvenil e alta taxa de sobrevivência até idades avançadas).",
            "Curva de sobrevivência do Tipo II (taxa de mortalidade constante e independente da idade durante toda a vida).",
            "Curva exponencial puramente linear sem qualquer declínio populacional mensurável.",
            "Curva parabólica invertida na qual os adultos morrem e depois voltam a nascer na velhice."
        ],
        "res": "A Curva Tipo III é característica de estrategistas r (peixes, invertebrados marinhos): mortalidade juvenil massiva, com sobrevivência estável apenas dos poucos que superam a fase larval."
    },
    {
        "enunciado": "Um lago fechado com capacidade de suporte K = 1.000 carpas apresenta uma população inicial de 950 indivíduos. Sob a equação diferencial do crescimento logístico [dN/dt = rN(K - N)/K], o fator redutor da resistência ambiental [(K - N)/K] vale:",
        "correta": "0,05 (ou 5%), indicando que o crescimento da população está fortemente desacelerado pela proximidade de K.",
        "distratores": [
            "0,95 (ou 95%), indicando crescimento exponencial explosivo da população.",
            "1,00 (ou 100%), comprovando que a população atingiu o potencial biótico irrestrito.",
            "0,50 (ou 50%), ponto exato onde a taxa de crescimento da população seria máxima.",
            "Zero absoluto, comprovando que a população está totalmente extinta no lago."
        ],
        "res": "Fator redutor = (1.000 - 950) / 1.000 = 50 / 1.000 = 0,05 (5%). Como restam apenas 5% de espaço ambiental vago, o crescimento é muito lento."
    },
    {
        "enunciado": "Em que estágio da curva logística de crescimento populacional (curva sigmoide ou S) a velocidade de incremento de novos indivíduos na população (dN/dt) atinge o seu valor quantitativo MÁXIMO absoluto?",
        "correta": "No ponto de inflexão da curva, correspondente a N = K / 2 (metade da capacidade de suporte).",
        "distratores": [
            "No início da fase lag, quando a população possui menos de 2 indivíduos adaptando-se ao meio.",
            "No platô final de saturação, quando a população atinge rigorosamente N = K.",
            "Após o colapso catastrófico da capacidade de carga com a população em regressão.",
            "A velocidade de crescimento é perfeitamente idêntica em qualquer valor numérico de N."
        ],
        "res": "A derivada dN/dt = rN(1 - N/K) atinge o ápice matemático no ponto de inflexão, exatamente quando N = K/2 (ponto de máximo rendimento sustentável)."
    },
    {
        "enunciado": "Em uma floresta nativa, formigas-cortadeiras (gênero Atta) cortam folhas frescas de árvores e as transportam para o interior do formigueiro subterrâneo. No interior das câmaras úmidas, as folhas trituradas não são consumidas pelas formigas, mas servem de substrato de cultivo exclusivo para um fungo basidiomiceto específico, do qual as formigas e suas larvas se alimentam exclusivamente. Essa interação é uma relação de:",
        "correta": "Mutualismo obrigatório interespecífico entre as formigas e o fungo cultivado.",
        "distratores": [
            "Comensalismo alimentar unicamente vantajoso para o fungo da colônia.",
            "Parasitismo vegetal em que o fungo adoece as glândulas salivares das operárias.",
            "Predatismo celular em que as formigas escravizam bactérias na cutícula.",
            "Competição interespecífica pelo consumo direto da lignina das folhas."
        ],
        "res": "Nem o fungo cultivado vive na natureza sem os cuidados de limpeza das formigas, nem as formigas sobrevivem sem os corpos nutritivos (gongilídios) do fungo (mutualismo obrigatório)."
    },
    {
        "enunciado": "A 'maré vermelha' é um fenômeno caracterizado pela proliferação explosiva de certas microalgas dinoflageladas em águas costeiras litorâneas. Essas algas liberam toxinas hidrossolúveis potentes que provocam a morte em massa de peixes, quelônios e moluscos. Sob a taxonomia das relações biológicas, a maré vermelha é classificada como:",
        "correta": "Amensalismo interespecífico.",
        "distratores": [
            "Mutualismo facultativo aquático.",
            "Predatismo ativo de carnívoros.",
            "Epifitismo subaquático marinho.",
            "Canibalismo celular coletivo."
        ],
        "res": "Os dinoflagelados liberam toxinas que afetam severamente outras espécies aquáticas sem obter benefício trófico direto dessa mortalidade (-/0), enquadrando-se em amensalismo."
    },
    {
        "enunciado": "Considere o bicho-pau, que exibe corpo alongado, nós e coloração idênticos aos gravetos secos das árvores onde habita, passando totalmente despercebido por aves predadoras que forrageiam na copa. Essa notável adaptação evolutiva contra a predação é um caso de:",
        "correta": "Camuflagem por homotipia (mimetismo críptico com o meio inanimado).",
        "distratores": [
            "Aposematismo com sinais visuais de alerta conspícuos.",
            "Mimetismo batesiano imitando animais perigosos.",
            "Mimetismo mülleriano entre predadores carnívoros.",
            "Mutualismo defensivo mediado por toxinas voláteis."
        ],
        "res": "A camuflagem por homotipia ocorre quando o organismo assemelha-se a um objeto inanimado do ambiente (gravetos, pedras, folhas secas) para ocultar-se de predadores."
    },
    {
        "enunciado": "A serpente falsa-coral (gênero Erythrolamprus) é desprovida de peçonha e inofensiva aos seres humanos, mas apresenta anéis corporais coloridos (vermelho, preto e branco) praticamente idênticos aos da serpente coral-verdadeira (gênero Micrurus), dotada de peçonha neurotóxica letal. Esse par de espécies documenta o:",
        "correta": "Mimetismo batesiano.",
        "distratores": [
            "Mimetismo mülleriano.",
            "Mutualismo obrigatório.",
            "Amensalismo interespecífico.",
            "Inquilinismo de tocas."
        ],
        "res": "A falsa-coral (mímico inofensivo) copia o padrão aposemático da coral-verdadeira (modelo letal), ludibriando predadores que aprenderam a evitar a serpente venenosa."
    },
    {
        "enunciado": "Duas espécies de borboletas tropicais impalatáveis e altamente tóxicas a aves predadoras (Heliconius melpomene e Heliconius erato) compartilham exatamente o mesmo padrão conspícuo de listras vermelhas e amarelas nas asas. Ambas coexistem na mesma área florestal. Esse caso ilustra o:",
        "correta": "Mimetismo mülleriano.",
        "distratores": [
            "Mimetismo batesiano.",
            "Comensalismo forético.",
            "Competição predatória pura.",
            "Epifitismo de asas."
        ],
        "res": "Ambas as espécies são tóxicas e compartilham o mesmo padrão aposemático; qualquer predador que prove uma aprende a evitar ambas, reforçando o aprendizado (mimetismo mülleriano)."
    },
    {
        "enunciado": "Em um campo de pastagem, pequenos pássaros anus-pretos pousam sobre o dorso de vacas e cavalos para se alimentar de carrapatos que sugam sangue dos mamíferos. A relação ecológica entre o anu-preto e a vaca é de ________________, enquanto a relação entre o carrapato e a vaca é de ________________. As lacunas são preenchidas corretamente por:",
        "correta": "Protocooperação ; Parasitismo.",
        "distratores": [
            "Mutualismo obrigatório ; Comensalismo.",
            "Inquilinismo ; Amensalismo.",
            "Comensalismo ; Competição.",
            "Predatismo ; Sociedade."
        ],
        "res": "A ave come carrapatos livrando a vaca do ectoparasita (protocooperação facultativa, +/+); o carrapato retira sangue do hospedeiro bovino provocando-lhe dano (parasitismo, +/-)."
    },
    {
        "enunciado": "Em uma toalete intestinal humana, o verme achatado Taenia solium fixa-se à mucosa do duodeno por meio de ventosas e ganchos de seu escólex, absorvendo monossacarídeos e aminoácidos pré-digeridos diretamente pela superfície de seu tegumento, desprovida de tubo digestório. A relação entre a tênia e o ser humano é:",
        "correta": "Endoparasitismo interespecífico.",
        "distratores": [
            "Ectoparasitismo facultativo.",
            "Comensalismo comensal neutro.",
            "Inquilinismo não prejudicial.",
            "Protocooperação intestinal."
        ],
        "res": "A tênia vive no interior do corpo do hospedeiro (endoparasita), nutrindo-se à sua custa e gerando deficiências nutricionais (relação desarmônica parasitária, +/-)."
    },
    {
        "enunciado": "O peixe-agulha (Fieraster) abriga-se no interior do canal digestório e câmara respiratória de pepinos-do-mar (holotúrias) para proteger-se de predadores carnívoros maiores durante o dia, saindo à noite para forragear, sem causar danos mensuráveis nem transferir nutrientes ao pepino-do-mar. Essa relação ecológica é o:",
        "correta": "Inquilinismo.",
        "distratores": [
            "Parasitoidismo.",
            "Mutualismo.",
            "Sociedade.",
            "Amensalismo."
        ],
        "res": "O inquilinismo é uma associação harmônica (+/0) em que uma espécie (inquilino) utiliza o corpo de outra como moradia ou abrigo físico sem lhe causar prejuízo."
    },
    {
        "enunciado": "A mosca-do-berne (Dermatobia hominis) captura em pleno voo fêmeas de mosquitos comuns e deposita seus ovos sobre o abdômen do mosquito. O mosquito não sofre qualquer dano e transporta os ovos até a pele de animais de sangue quente. Esse tipo específico de relação harmônica de transporte de uma espécie por outra é denominado:",
        "correta": "Forésia.",
        "distratores": [
            "Epifitismo.",
            "Colônia.",
            "Predatismo.",
            "Canibalismo."
        ],
        "res": "Forésia é a modalidade de comensalismo (+/0) na qual um organismo utiliza outro animal exclusivamente como meio temporário de locomoção e transporte."
    },
    {
        "enunciado": "Em certas espécies de formigas do gênero Polyergus (formigas-amazonas), as operárias realizam ataques a formigueiros da espécie Formica fusca, matam as operárias adultas e saqueiam as pupas, levando-as para seu ninho. As formigas que eclodem das pupas passam a trabalhar alimentando e cuidando das crias de Polyergus. Essa interação desarmônica é classificada como:",
        "correta": "Esclavagismo (ou escravismo).",
        "distratores": [
            "Comensalismo obrigatório.",
            "Competição por interferência pura.",
            "Mimetismo batesiano larvar.",
            "Mutualismo simbiótico."
        ],
        "res": "O esclavagismo (escravismo) é uma relação desarmônica (+/-) em que uma espécie explora o trabalho e as atividades funcionais de outra espécie em proveito próprio."
    },
    {
        "enunciado": "Na fêmea do louva-a-deus (Mantis religiosa) e em certas aranhas caranguejeiras, a fêmea costuma devorar a cabeça do macho durante ou imediatamente após a cópula, garantindo um suprimento proteico extra para a maturação dos ovos fecundados. Esse comportamento intraespecífico é o:",
        "correta": "Canibalismo sexual.",
        "distratores": [
            "Predatismo interespecífico.",
            "Mutualismo comportamental.",
            "Amensalismo genital.",
            "Comensalismo reprodutivo."
        ],
        "res": "O canibalismo caracteriza-se pelo ato de um indivíduo matar e devorar outro organismo pertencente à mesmíssima espécie biológica."
    },
    {
        "enunciado": "A associação simbiótica obrigatória entre térmitas (cupins) e protozoários flagelados (como Trichonympha) presentes no interior de seu tubo digestivo é crucial para a biologia dos cupins porque:",
        "correta": "Os cupins são incapazes de sintetizar a enzima celulase e dependem dos protozoários anaeróbicos para hidrolisar a celulose da madeira ingerida.",
        "distratores": [
            "Os protozoários produzem veneno para que os cupins matem pássaros insetívoros predadores.",
            "Os flagelados absorvem a luz solar transformando os cupins em organismos fotossintetizantes.",
            "A união impede que os cupins desenvolvam asas durante a fase reprodutiva do ciclo biológico.",
            "Os protozoários eliminam o esqueleto calcário dos cupins tornando seus corpos mais flexíveis."
        ],
        "res": "Os cupins mastigam a madeira, mas não produzem celulase; os protozoários intestinais digerem a celulose e fermentam-na em ácidos graxos que nutrem o inseto (mutualismo obrigatório)."
    },
    {
        "enunciado": "O conceito de 'aleopatia' em ecologia vegetal refere-se à capacidade que certas plantas (como o eucalipto e certas gramíneas) possuem de secretar compostos químicos secundários pelas raízes ou folhas que:",
        "correta": "Inibem a germinação e o crescimento de plântulas concorrentes nas proximidades, constituindo um caso de amensalismo.",
        "distratores": [
            "Atraem insetos herbívoros para devorarem as próprias folhas adultas durante o inverno.",
            "Estimulam a fotossíntese de árvores vizinhas aumentando a densidade da mata nativa.",
            "Convertem a água da chuva em soluções alcalinas de carbonato de sódio concentrado.",
            "Transformam o solo em sedimentos fósseis impermeáveis à penetração de oxigênio."
        ],
        "res": "A alelopatia é a liberação de compostos químicos no solo que prejudicam o desenvolvimento de outras espécies vizinhas, atuando como mecanismo amensalista de inibição."
    },
    {
        "enunciado": "Em uma comunidade ecológica aquática, a introdução de uma espécie exótica invasora de carpa herbívora desprovida de predadores locais provocou uma proliferação explosiva inicial em curva J, seguida de um colapso demográfico severo com morte de mais de 90% dos peixes. Esse padrão demográfico de colapso após ultrapassar bruscamente K é denominado:",
        "correta": "Choque demográfico (ou die-off / crash populacional).",
        "distratores": [
            "Equilíbrio pontuado clímax.",
            "Sucessão primária pioneira.",
            "Mimetismo mülleriano tardio.",
            "Competição intraespecífica harmônica."
        ],
        "res": "Quando uma população cresce exponencialmente além da capacidade de carga (K), esgota violentamente os recursos do meio, sofrendo mortalidade em massa (*die-off* ou choque demográfico)."
    },
    {
        "enunciado": "Considere o modelo clássico de oscilação presa-predador: quando a população de presas (lebres) atinge densidades elevadas na floresta, qual é a resposta demográfica acoplada e defasada no tempo esperada na população de predadores (linces)?",
        "correta": "Aumento na taxa de natalidade e na densidade de linces, seguido por um pico predatório que reduz as lebres, provocando posterior declínio dos linces.",
        "distratores": [
            "Extinção imediata de todos os linces por excesso de esforço físico durante a caça.",
            "Paralisação permanente da reprodução meiótica em ambas as espécies do ecossistema.",
            "Conversão dos linces carnívoros em animais herbívoros que passam a comer casca de árvores.",
            "Diminuição da população de linces em virtude da intoxicação por excesso de carne de lebre."
        ],
        "res": "O modelo presa-predador oscila ciclicamente: mais presas geram mais predadores com defasagem temporal; o aumento de predadores reduz as presas, gerando posterior escassez e queda dos predadores."
    },
    {
        "enunciado": "Em um estudo sobre o parasitismo de vespas parasitoides da família Ichneumonidae, a fêmea adulta inocula ovos no interior de uma lagarta viva. As larvas que eclodem consomem os tecidos internos da lagarta viva ao longo de semanas, matando o hospedeiro compulsoriamente no momento da emergência adulta. Por que esse organismo é denominado 'parasitoide' e não parasita clássico?",
        "correta": "Porque, diferentemente dos parasitas verdadeiros que raramente matam o hospedeiro de forma intencional e imediata, os parasitoides invariavelmente matam seu hospedeiro ao completar a ontogênese.",
        "distratores": [
            "Porque os parasitoides pertencem ao reino dos fungos microscópicos e não ao reino animal.",
            "Porque realizam fotossíntese utilizando a radiação solar que incide na cutícula da lagarta.",
            "Porque dividem seus corpos em colônias anatômicas fundidas que realizam autofecundação.",
            "Porque os parasitoides mantêm o hospedeiro imortal e com reprodução assexuada infinita."
        ],
        "res": "Parasitoides diferem de parasitas comuns porque suas larvas devoram sistematicamente o hospedeiro de dentro para fora, culminando obrigatoriamente na morte deste ao final da fase larval."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — 3+ passos, resolução em Etapa 1 e Etapa 2
    # =========================================================================
    {
        "enunciado": "Em uma reserva florestal de 200 hectares, uma população de 800 cervos herbívoros nativos é monitorada por zoólogos. Durante um ano, foram registrados: 240 nascimentos, 160 mortes naturais, 40 cervos que imigraram de vales vizinhos e 20 cervos que emigraram para fora dos limites da reserva. Sabendo que a capacidade de suporte da reserva é K = 1.000 cervos, qual será a nova densidade populacional (D) e o saldo percentual de crescimento populacional ao fim desse ano?",
        "correta": "D = 4,5 cervos/hectare; crescimento populacional líquido de +12,5%.",
        "distratores": [
            "D = 5,0 cervos/hectare; crescimento populacional de +25%.",
            "D = 4,0 cervos/hectare; estabilidade populacional de 0%.",
            "D = 3,5 cervos/hectare; declínio populacional de -10%.",
            "D = 8,0 cervos/hectare; crescimento explosivo de +50%."
        ],
        "res": "- **Etapa 1:** Calcular a variação populacional absoluta: ΔN = (Nascimentos + Imigrações) - (Mortes + Emigrações) = (240 + 40) - (160 + 20) = 280 - 180 = +100 indivíduos. Nova população total = 800 + 100 = 900 cervos.\n- **Etapa 2:** Calcular a densidade e o crescimento relativo: Densidade = 900 cervos / 200 hectares = 4,5 cervos/ha. Crescimento relativo = (+100 / 800) * 100 = +12,5% em relação ao efetivo inicial."
    },
    {
        "enunciado": "Um lago experimental fechado com capacidade de suporte K = 2.000 tilápias abriga atualmente uma população de N = 1.000 indivíduos. Sabendo que a taxa própria de crescimento per capita da espécie é r = 0,2 por mês, qual é a taxa de incremento instantâneo de novos indivíduos adicionados à população por mês (dN/dt) calculada pela equação diferencial logística de Verhulst?",
        "correta": "dN/dt = 100 tilápias novas por mês.",
        "distratores": [
            "dN/dt = 200 tilápias novas por mês.",
            "dN/dt = 50 tilápias novas por mês.",
            "dN/dt = 400 tilápias novas por mês.",
            "dN/dt = 20 tilápias novas por mês."
        ],
        "res": "- **Etapa 1:** Calcular o fator de resistência ambiental relativo: (K - N) / K = (2.000 - 1.000) / 2.000 = 1.000 / 2.000 = 0,5.\n- **Etapa 2:** Aplicar a equação do crescimento logístico: dN/dt = r * N * [(K - N) / K] = 0,2 * 1.000 * 0,5 = 200 * 0,5 = 100 tilápias novas adicionadas ao lago por mês (o valor máximo de produtividade do sistema)."
    },
    {
        "enunciado": "Numa ilha de 50 km², duas espécies de roedores foram acidentalmente introduzidas. A espécie A apresenta taxa própria de crescimento r = 0,8 (estrategista r). A espécie B apresenta r = 0,2, maior porte e alta eficiência competitiva (estrategista K). Com base no princípio da exclusão competitiva, qual trajetória populacional é esperada entre as duas espécies na ilha?",
        "correta": "A espécie A proliferará rapidamente na fase inicial de colonização por seu alto potencial biótico (r), mas será gradualmente sobrepujada e excluída ou empurrada para nichos marginais pela espécie B quando os recursos ficarem escassos próximos a K.",
        "distratores": [
            "A espécie B extinguir-se-á compulsoriamente na primeira semana por ser incapaz de tolerar o clima oceânico.",
            "Ambas as espécies cruzarão compulsoriamente gerando híbridos triploides que ocuparão todo o território.",
            "A espécie A eliminará imediatamente a espécie B através de ataques carnívoros sincronizados em tocas.",
            "As duas espécies adotarão reprodução clonal assexuada por brotamento mantendo densidades idênticas."
        ],
        "res": "- **Etapa 1:** Analisar a fase de colonização inicial: quando os recursos são abundantes e o espaço está livre, o estrategista r (espécie A) cresce de forma explosiva devido ao alto valor de *r*, dominando a paisagem a curto prazo.\n- **Etapa 2:** Analisar a fase de saturação densidade-dependente: conforme a população aproxima-se da capacidade de carga (K), a competição por recursos escassos torna-se intensa; o competidor superior com maior eficiência de forrageio e adaptação K (espécie B) prevalece, excluindo o generalista da maior parte do habitat."
    },
    {
        "enunciado": "Em um estudo de caso sobre o mutualismo defensivo entre a acácia (Vachellia cornigera) e formigas do gênero Pseudomyrmex, o pesquisador Daniel Janzen realizou a remoção manual sistemática de todas as formigas de um lote de árvores experimentais. Em poucas semanas, as acácias privadas de formigas apresentaram:",
        "correta": "Ataques maciços de insetos herbívoros, sufocamento por trepadeiras invasoras e mortalidade acentuada das árvores em comparação ao lote controle com formigas.",
        "distratores": [
            "Crescimento foliar dez vezes mais rápido e florescimento contínuo durante o outono seco.",
            "Transformação espontânea de seus espinhos ocos em ramos produtores de frutos doces carnosos.",
            "Perda irreversível de todos os cloroplastos tornando as plantas totalmente dependentes de seiva alheia.",
            "Invasão de fungos patogênicos que converteram as raízes em depósitos sedimentares de carvão."
        ],
        "res": "- **Etapa 1:** Compreender a simbiose: a acácia fornece néctar em nectários foliares, corpúsculos de Belt ricos em lipídios e espinhos ocos para abrigo das formigas.\n- **Etapa 2:** Interpretar a função protetora das formigas: em contrapartida, as formigas patrulham vorazmente a planta, atacando qualquer herbívoro que tente mastigá-la e cortando gavinhas de trepadeiras que tentem sombreá-la; na ausência das formigas, a árvore perece por superherbivoria e competição por luz."
    },
    {
        "enunciado": "A modelagem matemática do crescimento de duas espécies em competição interespecífica incorpora os coeficientes de equivalência de competição (α e β): para a espécie 1, dN1/dt = r1N1[(K1 - N1 - αN2)/K1]. Se o coeficiente de competição for α = 2,0, o que esse valor numérico expressa biologicamente sobre o impacto ecológico de um indivíduo da espécie 2 sobre a espécie 1?",
        "correta": "Cada indivíduo da espécie 2 consome recursos equivalentes ao consumo de dois indivíduos da espécie 1, exercendo forte pressão competitiva sobre a espécie 1.",
        "distratores": [
            "Cada indivíduo da espécie 2 fornece alimentos adicionais suficientes para sustentar dois indivíduos da espécie 1.",
            "A espécie 2 possui taxa de mutação genética duas vezes menor do que a da espécie 1.",
            "O cruzamento meiótico entre as espécies gera sempre o dobro de descendentes viáveis.",
            "A espécie 1 atua como predadora carnívora devorando o dobro de indivíduos da espécie 2."
        ],
        "res": "- **Etapa 1:** Compreender o coeficiente de competição α: ele converte o efeito de indivíduos de uma espécie no efeito equivalente de indivíduos da outra espécie na equação de esgotamento de recursos.\n- **Etapa 2:** Interpretar α = 2,0: significa que a presença de um único indivíduo da espécie 2 consome tanto alimento ou espaço quanto 2 indivíduos da espécie 1 (forte impacto competitivo interespecífico sobre a espécie 1)."
    },
    {
        "enunciado": "Em uma floresta australiana, a lagarta da mariposa Cactoblastis cactorum foi introduzida como agente de controle biológico para conter a proliferação descontrolada do cacto invasor Opuntia stricta, que havia infestado milhões de hectares de pastagens. Qual mecanismo de dinâmica populacional densidade-dependente garantiu o sucesso definitivo e sustentável desse controle biológico?",
        "correta": "O acoplamento populacional oscilatório do modelo presa-predador: a lagarta consumiu vorazmente os cactos até densidades mínimas, estabilizando ambas as populações em equilíbrio dinâmico de baixa densidade.",
        "distratores": [
            "A mariposa causou a esterilidade meiótica de todos os mamíferos carnívoros da Austrália.",
            "O cacto desenvolveu toxinas aposemáticas que exterminaram todas as mariposas em dois dias.",
            "As lagartas transformaram os cactos em árvores coníferas madeireiras de alta densidade.",
            "O controle falhou completamente porque insetos herbívoros nunca reduzem densidades de plantas."
        ],
        "res": "- **Etapa 1:** Analisar o princípio do controle biológico clássico: a espécie invasora (*Opuntia*) expandiu-se pela ausência de inimigos naturais na nova área.\n- **Etapa 2:** Analisar a regulação densidade-dependente: a introdução do herbívoro especializado (*Cactoblastis*) derrubou a biomassa do cacto; com a escassez de alimento, a população da mariposa decresceu na mesma proporção, mantendo o cacto confinado a manchas residuais sob controle permanente sem uso de agroquímicos."
    },
    {
        "enunciado": "Em um frasco homogêneo, o protozoário predador Didinium consome todo o Paramecium caudatum e depois extingue-se por inanição. Contudo, quando o pesquisador adiciona sedimentos de vidro fosco no fundo do tubo, criando refúgios físicos impenetráveis ao predador, qual é o desfecho ecológico observado na dinâmica presa-predador?",
        "correta": "Alguns indivíduos de Paramecium refugiam-se nos sedimentos e sobrevivem; com a morte dos Didinium no meio líquido por fome, os Paramecium recolonizam a coluna d'água.",
        "distratores": [
            "Didinium desenvolve asas celulares nadadoras e destrói o vidro fosco com ácido clorídrico.",
            "Ambas as espécies realizam conjugação sexual simultânea fundindo-se em uma única célula gigante.",
            "A presença do vidro induz fotossíntese profunda em Paramecium eliminando a dependência de bactérias.",
            "Os dois microrganismos entram em dormência química permanente paralisando a mitose para sempre."
        ],
        "res": "- **Etapa 1:** Analisar a predação em ambiente sem heterogeneidade espacial: o predador eficiente consome 100% das presas disponíveis, levando ambas as populações ao colapso (*crash* demográfico total).\n- **Etapa 2:** Analisar o papel do refúgio estrutural: o refúgio impede o consumo da última presa; quando a densidade do predador cai a zero por inanição, a presa sobrevivente prolifera novamente, atestando que a complexidade do hábitat é essencial para a persistência de sistemas presa-predador."
    },
    {
        "enunciado": "A 'hipótese da Rainha Vermelha' (proposta pelo biólogo evolutivo Leigh Van Valen a partir da personagem de Lewis Carroll) descreve as corridas armamentistas coevolutivas em relações biológicas antagônicas (presa-predador e hospedeiro-parasita). Qual postulado central dessa teoria explica a manutenção da reprodução sexuada na biosfera?",
        "correta": "Espécies biológicas precisam evoluir e diversificar suas defesas geneticamente a cada geração continuamente apenas para manter sua aptidão relativa frente a parasitas e predadores que também coevoluem.",
        "distratores": [
            "A rainha de sociedades de formigas é a única responsável pela mutação de cromossomos sexuais.",
            "Presas carnívoras correm mais rápido do que predadores porque absorvem menos calor solar.",
            "A seleção natural para de agir quando a população atinge a capacidade de suporte máxima.",
            "Parasitas intestinais realizam fotossíntese para alimentar os hospedeiros durante o sono diurno."
        ],
        "res": "- **Etapa 1:** Compreender a analogia da Rainha Vermelha ('é preciso correr o mais rápido que puder apenas para permanecer no mesmo lugar'): predadores e patógenos acumulam contra-adaptações constantes para quebrar as defesas das presas.\n- **Etapa 2:** Explicar a vantagem do sexo: a recombinação meiótica da reprodução sexuada gera combinações alélicas novas e raras a cada geração, impedindo que parasitas adaptem-se perfeitamente a genótipos clonais idênticos, conferindo vantagem competitiva dinâmica aos indivíduos sexuados."
    },
    {
        "enunciado": "O conceito de 'espécie engenheira de ecossistemas' (ecosystem engineer) aplica-se a organismos como os castores (Castor canadensis), que constroem represas de troncos em rios florestais. Qual é a assinatura ecológica de um engenheiro de ecossistemas sobre a comunidade biótica?",
        "correta": "Modifica fisicamente a estrutura física e a disponibilidade de recursos abióticos do hábitat, criando novos nichos ecológicos e aumentando a riqueza total de espécies da paisagem.",
        "distratores": [
            "Consome compulsoriamente todos os decompositores bacterianos tornando o solo estéril e seco.",
            "Atua como parasita intracelular obrigatório de anfíbios e peixes carnívoros dos riachos.",
            "Elimina a ação da gravidade sobre o leito dos rios mantendo a água permanentemente parada.",
            "Substitui a radiação solar pelo calor gerado na cauda para aquecer a água no inverno polar."
        ],
        "res": "- **Etapa 1:** Definir engenheiros de ecossistema: são organismos que modulam a disponibilidade de recursos por meio de alterações mecânicas no meio físico.\n- **Etapa 2:** Analisar os efeitos dos castores: ao represar a água de riachos rápidos, transformam o hábitat lótico em lêntico (pantanais e lagoas rasas), permitindo o assentamento de invertebrados de águas calmas, anfíbios, aves aquáticas e vegetação paludosa, multiplicando a biodiversidade regional."
    },
    {
        "enunciado": "A 'hipótese da perturbação intermediária' formulada pelo ecólogo Joseph Connell postula que a riqueza e diversidade máxima de espécies em uma comunidade ecológica não ocorre em hábitats perfeitamente estáveis nem em hábitats com distúrbios violentos frequentes, mas sim em níveis moderados de perturbação ambiental. Qual a justificativa competitiva e demográfica desse modelo?",
        "correta": "Perturbações moderadas quebram periodicamente a dominância de espécies competidoras superiores antes da exclusão competitiva, permitindo que espécies pioneiras colonizadoras coexistam no sistema.",
        "distratores": [
            "Distúrbios intermediários congelam o metabolismo de todos os predadores eliminando a respiração celular.",
            "A ausência de perturbações estimula a extinção de todas as espécies vegetais por excesso de nutrientes.",
            "Catástrofes contínuas selecionam unicamente espécies de grande porte com gestações de dez anos.",
            "A diversidade é mantida porque os animais perdem a capacidade de competir durante as tempestades."
        ],
        "res": "- **Etapa 1:** Analisar os extremos: com perturbações raras e fracas, o competidor dominante expulsa todas as outras espécies (exclusão competitiva reduz a diversidade); com perturbações brutais e contínuas, apenas poucas espécies resistentes sobrevivem (alta mortalidade).\n- **Etapa 2:** Concluir sobre o patamar intermediário: distúrbios moderados abrem clareiras e mosaicos de sucessão sem extinguir as populações maduras, maximizando a heterogeneidade espacial e a coexistência de pioneiras e clímax."
    },
    {
        "enunciado": "Sementes de rabanete foram semeadas em duas densidades: canteiro 1 (50 sementes/m²) e canteiro 2 (2.000 sementes/m²). O canteiro 1 gerou plantas vigorosas de 80 g. No canteiro 2, a mortalidade foi severa e as sobreviventes pesaram apenas 2 g. A biomassa total colhida por m² foi equivalente em ambos. Esse fenômeno característico da competição intraespecífica vegetal é a:",
        "correta": "Lei do auto-desbaste (ou regra dos -3/2 de Yoda) associada à compensação de tamanho densidade-dependente.",
        "distratores": [
            "Mimetismo mülleriano foliar induzido por estresse de água.",
            "Amensalismo alelopático estrito com produção de penicilina no solo.",
            "Inquilinismo interespecífico de raízes de monocotiledôneas.",
            "Mutualismo obrigatório entre plântulas irmãs de rabanete."
        ],
        "res": "- **Etapa 1:** Analisar a competição intraespecífica intensa: em alta densidade, os indivíduos competem pelos mesmos recursos limitantes (luz, água, minerais do solo).\n- **Etapa 2:** Aplicar a lei do auto-desbaste: a população ajusta-se dinamicamente por mortalidade dependente de densidade (desbaste natural) e plasticidade fenotípica (plantas menores); assim, a biomassa total atinge um teto constante independente da densidade de semeadura inicial."
    },
    {
        "enunciado": "Em uma colônia de bactérias Escherichia coli inoculada em frasco estéril contendo glicose limitada, a curva de crescimento celular foi dividida em quatro fases clássicas: Lag (adaptação fisiológica inicial sem divisão expressiva), Log (crescimento exponencial acelerado), Estacionária (taxa de duplicação igual à taxa de mortalidade) e Declínio (mortalidade massiva). Por que a fase estacionária se instala na cultura?",
        "correta": "O esgotamento gradativo do substrato nutritivo (glicose) e o acúmulo de subprodutos metabólicos ácidos e tóxicos no meio igualam as taxas de reprodução e morte celular.",
        "distratores": [
            "As bactérias perdem compulsoriamente seus plasmídeos e entram em dormência fotossintética.",
            "A ausência de luz ultravioleta impede a síntese de peptidoglicano nas paredes bacterianas.",
            "As células bacterianas realizam autofecundação meiótica que bloqueia a divisão binária simples.",
            "O oxigênio gasoso transforma-se espontaneamente em nitrogênio líquido na superfície do caldo."
        ],
        "res": "- **Etapa 1:** Analisar o consumo de recursos na fase Log: a rápida multiplicação consome os nutrientes dissolvidos e preenche o espaço líquido.\n- **Etapa 2:** Explicar o equilíbrio na fase estacionária: o esgotamento do nutriente e a intoxicação por metabólitos residuais elevam a mortalidade até igualar a natalidade (dN/dt = 0), conformando a capacidade de carga temporária do sistema fechado antes do declínio final."
    },
    {
        "enunciado": "Em uma pastagem de savana, carrapatos ectoparasitas infectam zebras e transmitem protozoários parasitas que infectam eritrócitos. Qual combinação hierárquica de interações ecológicas desarmônicas atua simultaneamente nesse sistema triplo?",
        "correta": "Ectoparasitismo interespecífico (carrapato-zebra) associado a endoparasitismo interespecífico (protozoário-zebra).",
        "distratores": [
            "Mutualismo simbiótico (carrapato-zebra) e comensalismo celular (protozoário-zebra).",
            "Inquilinismo de pele (carrapato-zebra) e amensalismo bacteriano (protozoário-zebra).",
            "Protocooperação trófica (carrapato-zebra) e canibalismo sanguíneo (protozoário-zebra).",
            "Predatismo de ápice (carrapato-zebra) e mimetismo batesiano (protozoário-zebra)."
        ],
        "res": "- **Etapa 1:** Analisar a interação do carrapato com o mamífero: o carrapato aloja-se na superfície externa do corpo retirando sangue com dano tecidual, sendo um ectoparasita (+/-).\n- **Etapa 2:** Analisar a interação do protozoário com o mamífero: o protozoário aloja-se no interior das hemácias (células sanguíneas), caracterizando endoparasitismo patogênico (+/-)."
    },
    {
        "enunciado": "A introdução do sapo-cururu (Rhinella marina) na Austrália para combater besouros da cana-de-açúcar é considerado um dos maiores desastres ecológicos mundiais de controle biológico. O sapo-cururu não controlou os besouros e multiplicou-se descontroladamente, dizimando predadores carnívoros nativos (crocodilos-de-água-doce, serpentes e mamíferos marsupiais carnívoros como o quoll). Qual característica biológica do sapo-cururu provocou essa hecatombe na fauna nativa australiana?",
        "correta": "A presença de glândulas paratoides massivas que secretam bufotoxinas cardiotóxicas letais, contra as quais os predadores nativos australianos não possuíam história coevolutiva de resistência.",
        "distratores": [
            "A capacidade dos sapos de voarem sobre as copas das árvores para caçar aves de rapina nos ninhos.",
            "O hábito dos sapos de perfurarem os canaviais com dentes venenosos inoculadores de ácido sulfúrico.",
            "A ingestão compulsória de toda a água potável dos rios australianos gerando seca permanente.",
            "A conversão dos sapos em animais carnívoros gigantes de cinco metros de comprimento corporal."
        ],
        "res": "- **Etapa 1:** Analisar a falha de nicho trófico: o besouro ficava no topo da cana-de-açúcar e o sapo no solo, não ocorrendo predação eficaz do alvo.\n- **Etapa 2:** Analisar a ausência de coevolução dos predadores locais: ao tentarem prender e devorar o sapo invasor, predadores nativos (crocodilos, lagartos-monitores, marsupiais) ingerem bufotoxinas potentes que provocam parada cardíaca fulminante, dizimando as populações de predadores do topo trófico australiano."
    },
    {
        "enunciado": "Em uma população de aves com sobrevida prolongada, a curva de sobrevivência aproxima-se do Tipo II (diagonal retilínea em escala logarítmica). Sob a perspectiva da probabilidade estatística de sobrevivência ao longo do tempo de vida, o Tipo II indica que:",
        "correta": "A probabilidade de morte de um indivíduo é aproximadamente constante em qualquer idade ou fase da vida, independente de ser jovem, adulto ou idoso.",
        "distratores": [
            "Todos os indivíduos sobrevivem até a velhice extrema morrendo simultaneamente em um mesmo dia.",
            "A mortalidade é concentrada unicamente nas primeiras 24 horas de vida após a eclosão do ninho.",
            "Os indivíduos adultos tornam-se imortais fisiologicamente após atingirem a maturidade reprodutiva.",
            "A taxa de natalidade da espécie é compulsoriamente nula durante todos os anos de seca."
        ],
        "res": "- **Etapa 1:** Diferenciar as curvas I e III: a Curva I tem alta sobrevivência inicial com mortes concentradas no fim (humanos); a Curva III tem mortalidade maciça na juventude (peixes, insetos).\n- **Etapa 2:** Compreender a dinâmica da Curva Tipo II: a inclinação diagonal constante expressa risco de mortalidade similar por predação, acidentes ou doenças ao longo de todo o ciclo de vida (comum em aves canoras, roedores e répteis)."
    },
    {
        "enunciado": "A 'seleção dependente de frequência negativa' atua frequentemente na dinâmica presa-predador e no polimorfismo de coloração aposemática. Sob esse mecanismo seletivo populacional:",
        "correta": "O sucesso adaptativo e a aptidão biológica de um determinado fenótipo aumentam à medida que ele se torna mais raro na população.",
        "distratores": [
            "O fenótipo mais comum na população é sempre favorecido até eliminar todas as outras variações.",
            "A seleção natural deixa de atuar quando a frequência de heterozigotos atinge cem por cento.",
            "Mutações genéticas benéficas são compulsoriamente destruídas pelos ribossomos das células.",
            "Predadores carnívoros alimentam-se unicamente de indivíduos que possuem genótipo homozigoto recessivo."
        ],
        "res": "- **Etapa 1:** Compreender a imagem de busca do predador (*search image*): predadores aprendem a focar nos morfotipos de presas mais comuns e abundantes no ambiente.\n- **Etapa 2:** Analisar a vantagem do fenótipo raro: os indivíduos com coloração incomum passam desapercebidos pelo predador, sofrendo menor taxa de predação; assim, sua aptidão relativa eleva-se quando são raros, mantendo o polimorfismo balanceado no tempo."
    },
    {
        "enunciado": "Em um manguezal, centenas de caranguejos-chama-maré (gênero Uca) machos exibem uma quela (garra) extremamente hipertrofiada e colorida, que agitam ritmicamente em rituais de exibição na lama. O custo energético da grande quela é alto (reduz a eficiência alimentar e atrai aves predadoras), mas machos com quelas maiores atraem fêmeas com maior sucesso e vencem disputas por tocas. Esse padrão de interação intraespecífica representa:",
        "correta": "Seleção sexual intraespecífica (conflito intrassexual e escolha intersexual).",
        "distratores": [
            "Mutualismo interespecífico obrigatório com bactérias do solo.",
            "Parasitismo ectodérmico mediado por hormônios juvenis.",
            "Amensalismo comensal contra plantas de mangue-vermelho.",
            "Mimetismo batesiano defensivo contra tubarões litorâneos."
        ],
        "res": "- **Etapa 1:** Analisar a disputa entre machos e a preferência de fêmeas: a quela serve como arma mecânica em disputas territoriais (combate intrassexual) e como chamariz de cortejo (escolha intersexual).\n- **Etapa 2:** Integrar o custo de handicap: o traço é mantido pela seleção sexual porque os ganhos reprodutivos superam os custos de sobrevivência individual, um clássico mecanismo seletivo intraespecífico."
    },
    {
        "enunciado": "A teoria da 'biogeografia de ilhas' formulada por Robert MacArthur e E. O. Wilson estabelece que o número de espécies em equilíbrio dinâmico em uma ilha resulta do balanço entre a taxa de colonização por novas espécies e a taxa de extinção de espécies residentes. De acordo com o modelo, qual ilha apresentará a MAIOR riqueza e número de espécies em equilíbrio?",
        "correta": "Uma ilha grande (área ampla que reduz a extinção e oferece mais nichos) e próxima ao continente (alta taxa de imigração/colonização).",
        "distratores": [
            "Uma ilha pequena e extremamente distante do continente.",
            "Uma ilha grande e isolada a mais de dez mil quilômetros de qualquer terra firme.",
            "Uma ilha pequena e próxima ao continente com área de menos de um metro quadrado.",
            "O tamanho da ilha e a distância do continente não exercem nenhuma influência no número de espécies."
        ],
        "res": "- **Etapa 1:** Analisar o efeito da distância: ilhas próximas ao continente-fonte recebem maior fluxo contínuo de propágulos e migrantes (maior taxa de imigração).\n- **Etapa 2:** Analisar o efeito da área: ilhas com grandes extensões territoriais comportam populações maiores (menor risco de extinção por deriva) e maior variedade de micro-habitats (menor taxa de extinção); logo, ilhas grandes e próximas suportam a maior riqueza de espécies em equilíbrio dinâmico."
    },
    {
        "enunciado": "Em uma comunidade florestal, o pecarí (porco-do-mato) consome sementes de palmeiras, pisoteia o solo e cria pequenas poças de lama que são colonizadas por larvas de insetos e girinos. Além disso, ao triturar sementes duras com sua potente mandíbula, impede que uma única espécie de palmeira domine o sub-bosque. Na ecologia de comunidades, o pecarí atua funcionalmente como:",
        "correta": "Uma espécie-chave (keystone species) e um engenheiro de ecossistemas simultaneamente.",
        "distratores": [
            "Um produtor primário autotrófico obrigatório de florestas temperadas.",
            "Um parasitoide intracelular de plantas vasculares tropicais.",
            "Um competidor batesiano sem impacto na estrutura da comunidade.",
            "Um decompositor fúngico anaeróbico restrito a solos basálticos."
        ],
        "res": "- **Etapa 1:** Reconhecer a espécie-chave: sua presença impede a monopolização de recursos por uma presa vegetal dominante, mantendo a diversidade vegetal alta.\n- **Etapa 2:** Reconhecer o engenheiro de ecossistema: suas pegadas e fossas na lama criam micro-hábitats aquáticos para anfíbios e invertebrados, alterando a estrutura física do ecossistema de forma desproporcional à sua biomassa."
    },
    {
        "enunciado": "Um filósofo e ecólogo afirma: 'A natureza não é uma harmonia estática e idílica de cooperação desinteressada, mas uma rede dinâmica de tensões e compromissos evolutivos onde cada linhagem busca perpetuar seus genes frente à resistência do meio e às outras espécies'. Sob os fundamentos da dinâmica de populações e relações ecológicas, essa proposição é cientificamente correta porque:",
        "correta": "As relações harmônicas e desarmônicas são produtos da seleção natural agindo sobre o sucesso reprodutivo diferencial de indivíduos, e não sobre o benefício altruísta da comunidade como um todo.",
        "distratores": [
            "Os seres vivos realizam mutações genéticas deliberadas com o objetivo altruísta de evitar a extinção de seus predadores.",
            "A capacidade de suporte de qualquer ecossistema da Terra é infinita e permite crescimento sem limites.",
            "As espécies carnívoras caçam unicamente indivíduos que expressam o desejo voluntário de morrer pela floresta.",
            "A seleção natural foi completamente abolida na biosfera após o surgimento da biosfera terrestre."
        ],
        "res": "- **Etapa 1:** Desconstruir a visão finalista ingênua: interações ecológicas não existem para manter um 'bem comum cósmico', mas refletem estratégias moldadas pela seleção natural para maximizar a transmissão de genes do indivíduo.\n- **Etapa 2:** Integrar o mutualismo e o antagonismo: mesmo no mutualismo (+/+), cada parceiro explora o outro para obter alimento ou abrigo com o menor custo energético possível; quando os custos superam os benefícios, o mutualismo pode colapsar em parasitismo ou competição, atestando o dinamismo evolutivo das interações biológicas."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Dinâmica de Populações e Relações Ecológicas Harmônicas e Desarmônicas"')
    linhas.append('ebook_fonte: "em-bio-c58-obj1-dinamica-populacoes-relacoes-ecologicas.md"')
    linhas.append('habilidades: "EM13CNT101, EM13CNT203, EM13CNT206, EM13CNT301, EM13CNT303"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Banco de Exercícios — Dinâmica de Populações e Relações Ecológicas")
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

        objeto = "Dinâmica de Populações, Curvas de Crescimento e Relações Ecológicas"
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT101 | dificuldade: {dif} | objeto: {objeto} -->"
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
    caminho_draft = r"C:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_bio_em_c58.md"
    caminho_final = r"content/medio/volume-unico/biologia/cap-58-dinamica-populacoes-relacoes-ecologicas/ebooks/em-bio-c58-obj1-dinamica-populacoes-relacoes-ecologicas-exercicios.md"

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
        print("[SUCESSO] Capítulo 58 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    main()

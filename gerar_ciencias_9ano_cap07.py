# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios - 9º Ano - Ciências - Capítulo 07
Objeto de Conhecimento: Radiações e suas aplicações na saúde
Habilidade BNCC: EF09CI07
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis)
"""

import sys

def main():
    questoes_basicas = [
        # 1
        ("Qual é o critério biofísico fundamental que classifica uma radiação como ionizante?",
         ["Apresentar fótons ou partículas com energia suficiente para ejetar elétrons dos átomos, transformando-os em íons.",
          "Possuir comprimento de onda superior a cem metros nas camadas da atmosfera.",
          "Transmitir calor térmico agradável através de vibração mecânica das moléculas.",
          "Ser obrigatoriamente produzida por reações químicas entre bases fortes e ácidos.",
          "Deslocar-se no ar atmosférico com velocidade muito inferior à velocidade do som."],
         "A",
         "A radiação ionizante possui energia superior à energia de ligação eletrônica dos átomos, ejetando elétrons e gerando íons."),

        # 2
        ("Dentre as radiações a seguir, qual pertence rigorosamente ao grupo das radiações não ionizantes utilizadas na tecnologia moderna?",
         ["Ondas de rádio.",
          "Raios X duros.",
          "Raios gama nucleares.",
          "Feixe de partículas alfa.",
          "Feixe de partículas beta de alta energia."],
         "A",
         "Ondas de rádio possuem baixíssima frequência e baixa energia por fóton, sendo não ionizantes."),

        # 3
        ("Qual exame de imagem utiliza ondas sonoras mecânicas inaudíveis de alta frequência em vez de radiação eletromagnética, sendo absolutamente seguro para acompanhamento pré-natal de gestantes?",
         ["Ultrassonografia (ecografia).",
          "Tomografia computadorizada de crânio.",
          "Radiografia de tórax com contraste.",
          "Mamografia digital bilateral.",
          "Cintilografia óssea com tecnécio."],
         "A",
         "A ultrassonografia opera por pulsos sonoros mecânicos (acima de 2 MHz) e seus ecos em tecidos, sem envolver radiação ionizante."),

        # 4
        ("A técnica diagnóstica que emprega um campo magnético potente em conjunto com pulsos de radiofrequência para alinhar os prótons de hidrogênio dos tecidos corporais é a:",
         ["Ressonância Magnética Nuclear (RMN).",
          "Radiografia convencional de contraste.",
          "Tomografia por feixe de nêutrons.",
          "Angiografia fluoroscópica contínua.",
          "Eletrocardiografia de repouso."],
         "A",
         "A Ressonância Magnética utiliza campos magnéticos estáticos intensos e ondas de rádio (não ionizantes) interagindo com prótons da água e gordura corporal."),

        # 5
        ("Em uma radiografia convencional de tórax, os ossos da caixa torácica aparecem com tonalidade clara (branca) na imagem porque:",
         ["O cálcio ósseo tem densidade e número atômico elevados, absorvendo intensamente os feixes de raios X e impedindo que alcancem o detector.",
          "As costelas emitem naturalmente luz fosforescente verde em contato com filmes plásticos.",
          "Os ossos refletem todo o ar alveolar diretamente para os detectores digitais.",
          "O oxigênio dos pulmões dissolve a matriz calcária durante o disparo do feixe.",
          "A medula óssea queima a placa fotográfica por liberação instantânea de calor."],
         "A",
         "Tecidos densos e ricos em cálcio (alto Z) atenuam e absorvem os raios X, gerando áreas radiopacas esbranquiçadas."),

        # 6
        ("Qual tecnologia médica revolucionária combina rotação contínua de tubos de raios X com processamento computadorizado avançado para gerar múltiplos cortes anatômicos tridimensionais milimétricos?",
         ["Tomografia Computadorizada (TC).",
          "Ecocardiograma com Doppler colorido.",
          "Termografia infravermelha de superfície.",
          "Ressonância paramagnética de baixa frequência.",
          "Audiometria tonal em cabine acústica."],
         "A",
         "A TC reconstrói fatias transversais tridimensionais do organismo a partir de feixes de raios X disparados em 360 graus."),

        # 7
        ("Qual modalidade terapêutica hospitalar utiliza feixes de radiação ionizante de alta energia para destruir células cancerígenas e inibir a proliferação de neoplasias malignas?",
         ["Radioterapia.",
          "Hemodiálise crônica.",
          "Fisioterapia respiratória.",
          "Acupuntura sistêmica com agulhas.",
          "Fitoterapia tópica com óleos essenciais."],
         "A",
         "A radioterapia emprega radiações ionizantes (raios X de megavoltagem ou raios gama) para danificar o genoma de células tumorais."),

        # 8
        ("O que são os radiofármacos administrados em pacientes na especialidade da Medicina Nuclear?",
         ["Compostos químicos marcados com elementos radioativos que se fixam em órgãos-alvo para emitir radiação diagnóstica ou terapêutica de dentro para fora.",
          "Pomadas antibióticas bactericidas aplicadas sobre feridas cirúrgicas externas.",
          "Comprimidos analgésicos que neutralizam a acidez gástrica no duodeno.",
          "Frascos de soro fisiológico enriquecidos exclusivamente com glicose anidra e cálcio.",
          "Filtros de carvão ativado destinados à purificação do ar ambiental hospitalar."],
         "A",
         "Radiofármacos são moléculas com afinidade bioquímica por determinados órgãos ou tecidos ligadas a isótopos radioativos emissores."),

        # 9
        ("Qual isótopo radioativo é historicamente administrado por via oral na Medicina Nuclear para tratar patologias e tumores malignos da glândula tireoide?",
         ["Iodo-131.",
          "Carbono-12.",
          "Oxigênio-16.",
          "Hélio-4.",
          "Ferro-56."],
         "A",
         "A tireoide concentra quase todo o iodo corporal; o radioisótopo Iodo-131 emite partículas que destroem seletivamente células tireoidianas hiperativas ou tumorais."),

        # 10
        ("Qual é o significado e objetivo central do princípio de radioproteção denominado ALARA ('As Low As Reasonably Achievable')?",
         ["Manter as doses de radiação recebidas tão baixas quanto razoavelmente exequíveis, considerando fatores econômicos e sociais.",
          "Permitir qualquer dosagem de radiação desde que o paciente assine um termo de consentimento prévio.",
          "Aumentar a intensidade dos feixes em cem vezes para encurtar o tempo de revelação do filme.",
          "Substituir todos os exames médicos por cirurgias abertas exploratórias preventivas.",
          "Proibir o uso de chumbo nas salas de raio X para reduzir o peso da estrutura predial."],
         "A",
         "O princípio ALARA preconiza que todas as exposições a radiações ionizantes devem ser otimizadas para o menor nível de dose viável."),

        # 11
        ("Qual dos três pilares éticos da proteção radiológica determina que nenhuma prática médica com radiação ionizante deve ser realizada sem que os benefícios diagnósticos superem com clareza os riscos biológicos?",
         ["Justificação.",
          "Limitação individual de dose.",
          "Inspeção mecânica anual.",
          "Equalização térmica de sensores.",
          "Amortização contábil de equipamentos."],
         "A",
         "A Justificação estabelece que o benefício líquido clínico para a saúde deve ser positivo e superior aos riscos estocásticos da radiação."),

        # 12
        ("Qual material de elevado número atômico e alta densidade é universalmente empregado na fabricação de aventais, biombos e protetores de tireoide em salas de radiologia?",
         ["Chumbo.",
          "Alumínio laminado.",
          "Madeira compensada.",
          "Plástico policarbonato.",
          "Fibra de algodão puro."],
         "A",
         "O chumbo (Pb, Z = 82) possui alta densidade e elevado poder de atenuação e absorção de feixes de raios X e gama."),

        # 13
        ("Qual equipamento portátil de monitoramento individual de radiação é de uso obrigatório no tórax de profissionais ocupacionalmente expostos durante toda a jornada de trabalho em clínicas radiológicas?",
         ["Dosímetro termoluminescente (TLD).",
          "Termômetro de mercúrio sublingual.",
          "Oxímetro de pulso digital.",
          "Esfigmomanômetro aneróide com manguito.",
          "Pedômetro mecânico de caminhada."],
         "A",
         "O dosímetro individual registra e acumula a dose de radiação ionizante recebida pelo trabalhador para controle metrológico mensal."),

        # 14
        ("Após a realização de uma radiografia de tórax em um posto de saúde, o que acontece com a radiação no corpo do paciente ao término do disparo da máquina?",
         ["Cessa instantaneamente no mesmo milissegundo em que a máquina é desligada, sem que o paciente emita qualquer radiação ao sair da sala.",
          "Permanece acumulada no suor por vários meses, exigindo isolamento domiciliar rigoroso.",
          "Transforma o sangue do indivíduo em uma solução luminescente visível na escuridão.",
          "Induz radioatividade contagiosa que pode ser transmitida por aperto de mão.",
          "Gera vapor d'água no pulmão que é expelido na tosse durante várias semanas."],
         "A",
         "Feixes de raios X são ondas eletromagnéticas que atravessam ou são absorvidas; ao desligar o equipamento, nenhuma radiação residual permanece."),

        # 15
        ("Na física da radioproteção prática, quais são as três regras operacionais de ouro consagradas para diminuir a dose absorvida por um trabalhador?",
         ["Reduzir o tempo de exposição, aumentar a distância da fonte e utilizar blindagens adequadas.",
          "Aumentar o tempo de contato, reduzir a distância e remover qualquer anteparo protetor.",
          "Consumir bebidas isotônicas geladas, usar roupas escuras e respirar ar comprimido.",
          "Lavar os equipamentos com sabão neutro, manter as janelas fechadas e apagar as lâmpadas.",
          "Elevar a voltagem da rede elétrica, utilizar luvas de borracha fina e calçar sapatos de couro."],
         "A",
         "As três variáveis operacionais de proteção radiológica são: tempo (mínimo), distância (máxima) e blindagem (adequada)."),

        # 16
        ("Por que aparelhos celulares, conexões sem fio (Wi-Fi) e fornos micro-ondas domésticos não causam quebras no material genético (DNA) dos seres vivos?",
         ["Porque emitem radiações não ionizantes cujos fótons possuem energia quântica extremamente baixa, incapaz de romper ligações químicas moleculares.",
          "Porque os circuitos de silício anulam qualquer campo elétrico emitido pelas baterias de lítio.",
          "Porque as ondas de telecomunicação são repelidas naturalmente pelas células epidérmicas secas.",
          "Porque o ar da atmosfera oxida instantaneamente as ondas antes de atingirem a pele humana.",
          "Porque as membranas celulares humanas são feitas de ligas de tungstênio impenetráveis."],
         "A",
         "A energia por fóton das radiofrequências e micro-ondas é de ordens de grandeza inferior à necessária para ionizar átomos ou quebrar o DNA."),

        # 17
        ("Qual exame de rastreamento radiológico periódico de alta definição e baixa dosagem é preconizado pelo Ministério da Saúde para o diagnóstico precoce do câncer de mama em mulheres?",
         ["Mamografia.",
          "Densitometria óssea do fêmur.",
          "Radiografia de bacia anteroposterior.",
          "Eletroencefalografia clínica.",
          "Esofagograma com bário."],
         "A",
         "A mamografia é o exame radiográfico padronizado para rastreamento e detecção precoce de lesões e microcalcificações mamárias."),

        # 18
        ("Qual efeito biológico grave a nível molecular ocorre no núcleo da célula quando ela recebe doses elevadas de radiação ionizante?",
         ["Ruptura de ligações fosfodiéster e quebra de fitas duplas da molécula de DNA.",
          "Transformação instantânea de açúcares citoplasmáticos em minerais de quartzo.",
          "Duplicação imediata do número de hemácias circulantes na corrente sanguínea.",
          "Congelamento reversível da mitocôndria sem alteração de síntese proteica.",
          "Substituição de elétrons da água por nêutrons estáveis e pesados."],
         "A",
         "Radiações ionizantes podem romper ligações covalentes da molécula de DNA, induzindo quebras de fita dupla e aberrações cromossômicas."),

        # 19
        ("A braquiterapia é uma modalidade radioterápica específica na qual:",
         ["Pequenas sementes ou agulhas radioativas seladas são implantadas cirurgicamente no interior ou próximo ao tumor.",
          "O paciente caminha dentro de uma câmara hiperbárica de oxigênio enriquecido.",
          "Feixes de ultrassom aquecem a pele para desobstruir vasos sanguíneos periféricos.",
          "O indivíduo recebe inalação contínua de vapores de eucalipto enriquecidos com ferro.",
          "Eletrodos metálicos aplicam choques de corrente alternada de baixa amperagem na epiderme."],
         "A",
         "A braquiterapia consiste no implante interno de fontes radioativas seladas diretamente adjacentes à lesão tumoral (ex: próstata, colo uterino)."),

        # 20
        ("Qual órgão governamental brasileiro é responsável pela normatização técnica, licenciamento e fiscalização rigorosa do uso de fontes radioativas e usinas nucleares no país?",
         ["Comissão Nacional de Energia Nuclear (CNEN).",
          "Departamento Nacional de Infraestrutura de Transportes (DNIT).",
          "Agência Nacional de Telecomunicações (Anatel).",
          "Instituto Brasileiro de Geografia e Estatística (IBGE).",
          "Conselho Administrativo de Defesa Econômica (CADE)."],
         "A",
         "A CNEN é a autarquia federal encarregada de normatizar, licenciar e fiscalizar materiais e instalações radioativas e nucleares no Brasil.")
    ]

    questoes_intermediarias = [
        # 21
        ("Em relação à interação biológica celular, qual é a distinção crucial entre o efeito biológico direto e o efeito biológico indireto provocado pela radiação ionizante?",
         ["O efeito direto decorre da colisão do feixe ionizante direto contra as bases e o esqueleto do DNA, enquanto o indireto provém da radiólise da água com geração de radicais livres oxidantes.",
          "O efeito direto causa queimaduras na pele externa, enquanto o efeito indireto afeta exclusivamente os globos oculares.",
          "O efeito indireto ocorre na velocidade da luz e o efeito direto leva várias décadas para se manifestar.",
          "O efeito direto depende do tipo sanguíneo do paciente e o efeito indireto independe da dosagem absorvida.",
          "Ambos os efeitos são rigorosamente equivalentes e não envolvem fenômenos moleculares no citoplasma."],
         "A",
         "No efeito direto, o fóton ioniza diretamente a molécula de DNA; no efeito indireto, a ionização da água celular produz radicais livres (OH*, etc.) que atacam o DNA."),

        # 22
        ("A Lei do Inverso do Quadrado da Distância é um dos pilares físicos da segurança em radiologia. Se um técnico afastar-se de uma distância de 1 metro para 3 metros de uma fonte emissora de radiação gama pontual, a intensidade da taxa de radiação incidente sobre seu corpo cairá para:",
         ["Um nono (1/9) da taxa de dose original, representando uma redução de aproximadamente 89%.",
          "Um terço (1/3) da taxa de dose original, reduzindo 33% da intensidade.",
          "A metade (1/2) exata da taxa de dose original registrada no ponto inicial.",
          "Um sexto (1/6) da intensidade inicial pela multiplicação do fator distância.",
          "Zero absoluto imediatamente, pois radiações gama não se propagam além de dois metros."],
         "A",
         "Como I2 / I1 = (d1 / d2)^2, temos I2 = I1 * (1/3)^2 = I1 / 9, demonstrando a drástica redução da radiação com o afastamento físico."),

        # 23
        ("Um médico atende um paciente em choque após um grave traumatismo cranioencefálico em um pronto-socorro. Para detectar hemorragias cerebrais agudas e fraturas no crânio em questão de segundos, qual exame de imagem de escolha possui indicação diagnóstica mandatória segundo o princípio da Justificação?",
         ["Tomografia Computadorizada de Crânio, pois o benefício vital imediato de diagnosticar um sangramento agudo supera largamente o risco da radiação ionizante.",
          "Ultrassonografia transcutânea craniana, por não utilizar radiação eletromagnética em adultos.",
          "Radiografia de tórax de rotina para avaliação das costelas flutuantes posteriores.",
          "Ressonância Magnética funcional de 4 horas, em virtude de sua absoluta ausência de campo magnético.",
          "Termografia infravermelha com câmera termográfica de visão noturna superficial."],
         "A",
         "A TC de crânio é rápida, amplamente disponível e salva vidas ao mapear fraturas e hemorragias encefálicas agudas, justificando plenamente a dose recebida."),

        # 24
        ("A grandeza física utilizada em radioproteção para quantificar o risco biológico estocástico à saúde humana de uma exposição à radiação, levando em conta o tipo de radiação e a sensibilidade específica dos diferentes órgãos expostos, é a:",
         ["Dose Efetiva, cuja unidade de medida no Sistema Internacional é o Sievert (Sv) ou millisievert (mSv).",
          "Dose Térmica Absoluta, aferida em Graus Celsius por centímetro quadrado.",
          "Frequência Harmônica Relativa, medida em ciclos de Hertz por segundo.",
          "Pressão Hidrostática Nuclear, expressa em atmosferas terrestres padrões.",
          "Resistência Ôhmica Cutânea, expressa em Ohms de corrente alternada."],
         "A",
         "A Dose Efetiva (E), expressa em Sieverts (Sv), pondera a energia depositada com fatores de peso para o tipo de radiação (wR) e tecido exposto (wT)."),

        # 25
        ("Uma pessoa comum residente no Brasil recebe anualmente uma dose média de radiação natural de fundo de cerca de 2,4 a 3,0 mSv proveniente de fontes cósmicas e terrestres naturais. Ao realizar uma radiografia simples de tórax, ela absorve aproximadamente 0,02 mSv. Isso significa que essa radiografia equivale a:",
         ["Apenas cerca de 3 dias de radiação natural de fundo que o organismo já receberia espontaneamente no cotidiano.",
          "Exatamente vinte anos contínuos de exposição a raios cósmicos de alta densidade.",
          "O dobro de toda a radiação que a Terra recebeu desde a sua formação geológica.",
          "Um nível perigoso e letal que exige internação imediata em câmara de chumbo.",
          "Uma dose cinquenta vezes maior que a emitida por uma explosão nuclear controlada."],
         "A",
         "Uma radiografia simples de tórax (~0,02 mSv) expõe o corpo a uma dose muito reduzida, compatível com meros 2 a 3 dias de radiação ambiental natural."),

        # 26
        ("Por que a glândula tireoide e as gônadas (órgãos reprodutores) de pacientes jovens recebem protetores de borracha com chumbo durante radiografias odontológicas ou ortopédicas de membros?",
         ["Porque são órgãos formados por tecidos biológicos com alta taxa proliferativa e elevada radiossensibilidade celular aos efeitos estocásticos da radiação.",
          "Porque esses tecidos absorvem ondas mecânicas e desregulam a temperatura do consultório.",
          "Porque o chumbo atrai os ossos facilitando o alinhamento da postura do paciente.",
          "Porque essas glândulas produzem descargas elétricas estáticas que queimam o detector de raio X.",
          "Porque a borracha impede a penetração de ondas sonoras ultrassônicas que alteram os dentes."],
         "A",
         "Tecidos com rápida renovação celular (como epitélios germinativos das gônadas e células foliculares da tireoide) são muito radiossensíveis, devendo ser protegidos."),

        # 27
        ("Em relação aos efeitos da radiação ionizante no corpo humano, como se diferenciam os efeitos determinísticos (reações teciduais) dos efeitos estocásticos (aleatórios)?",
         ["Efeitos determinísticos possuem um limiar de dose abaixo do qual não ocorrem e sua gravidade cresce com a dose (ex: queimadura cutânea); efeitos estocásticos não possuem dose limiar conhecida e sua probabilidade de ocorrência aumenta com a dose (ex: câncer).",
          "Efeitos determinísticos ocorrem exclusivamente em fetos, ao passo que efeitos estocásticos ocorrem apenas em pessoas com mais de oitenta anos.",
          "Efeitos estocásticos provocam amputação imediata de membros e efeitos determinísticos são completamente inofensivos à saúde celular.",
          "Efeitos determinísticos são causados apenas por luz visível e efeitos estocásticos derivam exclusivamente de ondas de som.",
          "Ambos dependem de picadas de insetos contaminados por elementos radioativos artificiais."],
         "A",
         "Efeitos determinísticos dependem de dose limiar (eritema, catarata, necrose); efeitos estocásticos são probabilísticos sem dose limiar segura comprovada (câncer, mutações)."),

        # 28
        ("Qual é a razão biofísica pela qual pacientes portadores de marca-passo cardíaco metálico tradicional ou fragmentos ferromagnéticos nos olhos são terminantemente proibidos de entrar na sala de Ressonância Magnética Nuclear?",
         ["O campo magnético supercondutor extremamente potente do aparelho atrai violentamente objetos ferromagnéticos e pode deslocar ou desregular o circuito do marca-passo gerando risco de morte.",
          "As ondas de rádio do aparelho induzem reações radioativas nucleares no coração do indivíduo.",
          "A radiação ionizante da ressonância derrete instantaneamente o corpo metálico das baterias.",
          "O ar da sala de ressonância é rarefeito e despressurizado, rompendo os pulmões do paciente.",
          "Os sensores de som do aparelho emitem ruídos que desintegram a cartilagem das costelas."],
         "A",
         "O forte campo magnético estático (1,5 a 3 T) exerce intensa força atrativa e torque em materiais ferromagnéticos e interfere em circuitos eletrônicos."),

        # 29
        ("Como atua o exame de Tomografia por Emissão de Pósitrons (PET-Scan) na detecção precoce de focos microscópicos de metástase de tumores malignos?",
         ["Utiliza uma molécula análoga à glicose marcada com flúor-18 (18F-FDG), a qual é consumida vorazmente pelas células cancerígenas ávidas por energia metabólica, revelando os focos tumorais em imagens funcionais de alta sensibilidade.",
          "Injeta óleo mineral nos pulmões do paciente para refletir feixes de luz infravermelha.",
          "Emite pulsos sonoros que quebram as células malignas gerando estalos audíveis no tórax.",
          "Mede a condutividade elétrica do suor das mãos através de sensores em anéis plásticos.",
          "Dispara feixes de elétrons que mudam a cor dos cabelos em regiões inflamadas."],
         "A",
         "Células tumorais apresentam taxa glicolítica acelerada (Efeito Warburg); o análogo de glicose radioativo (FDG) concentra-se nas lesões metabólicas hiperativas."),

        # 30
        ("Em procedimentos de hemodinâmica intervencionista e cirurgias ortopédicas guiadas por fluoroscopia (raio X em tempo real), os cirurgiões utilizam óculos plumbíferos especiais. O objetivo dessa proteção ocular específica é prevenir:",
         ["A opacificação do cristalino e o surgimento precoce de catarata radioinduzida decorrente de radiação espalhada contínua.",
          "O ressecamento da retina provocado pelo brilho da tela do monitor de alta resolução.",
          "A proliferação de bactérias oportunistas nos canais lacrimais devido ao uso de máscaras.",
          "A perda de foco visual causada pela baixa temperatura do centro cirúrgico hospitalar.",
          "O surgimento de miopia congênita em decorrência da iluminação de lâmpadas de LED cirúrgicas."],
         "A",
         "O cristalino do olho humano é extremamente radiossensível; a exposição crônica à radiação espalhada pode induzir catarata subcapsular posterior precoce."),

        # 31
        ("No célebre e trágico acidente radiológico de Goiânia em setembro de 1987, uma fonte abandonada contendo Césio-137 em pó foi violada por catadores de recicláveis. O pó brilhava com uma atraente luminescência azulada na escuridão. O elemento Césio-137 emite predominantemente qual tipo de radiação ionizante de alto perigo à saúde humana?",
         ["Radiação beta e radiação gama altamente penetrante.",
          "Ondas de rádio FM de baixa frequência.",
          "Pulsos ultrassônicos mecânicos inaudíveis.",
          "Radiação infravermelha de longo alcance.",
          "Feixes inofensivos de luz solar visível verde."],
         "A",
         "O Césio-137 desintegra-se emitindo partículas beta e seu filho metaestável (Bário-137m) emite fótons gama penetrantes de 662 keV."),

        # 32
        ("Qual é o papel das paredes de concreto baritado (concreto enriquecido com sulfato de bário, BaSO4) na construção civil de salas de radiologia hospitalar e aceleradores lineares?",
         ["Aumentar a densidade das paredes para atenuar e absorver a radiação ionizante espalhada, impedindo que ela alcance corredores e salas vizinhas.",
          "Facilitar a circulação de ar frio gerado pelo sistema de ar condicionado central.",
          "Eliminar a necessidade de fiação elétrica através de condução mineral natural.",
          "Acelerar a cura do reboco para viabilizar pinturas artísticas em óleo nas paredes.",
          "Impedir a passagem de ondas de telefonia celular e sinais de rádio para o interior da sala."],
         "A",
         "A barita confere alta densidade e elevado número atômico médio ao concreto, elevando sua capacidade de blindar feixes de raios X e gama."),

        # 33
        ("Por que exames radiológicos abdominais com contraste iodado ou baritado exigem rigorosa triagem prévia da função renal (mediante dosagem de ureia e creatinina sérica) e histórico de alergias?",
         ["Porque os meios de contraste iodados são excretados pelos rins e podem sobrecarregar a filtração glomerular, provocando nefropatia induzida por contraste em pacientes vulneráveis.",
          "Porque o contraste absorve cálcio dos ossos dissolvendo as costelas durante a micção.",
          "Porque os sais de bário evaporam pela pele gerando bolhas de queimadura térmica superficial.",
          "Porque o iodo neutraliza todas as enzimas digestivas impedindo a nutrição do paciente por meses.",
          "Porque substâncias de contraste despolarizam os neurônios cerebrais paralisando os batimentos cardíacos."],
         "A",
         "Meios de contraste iodados intravenosos possuem potencial nefrotóxico e demandam rins funcionais para sua eliminação segura e sem risco de insuficiência renal aguda."),

        # 34
        ("A ultrassonografia obstétrica periódica é realizada rotineiramente durante o pré-natal para acompanhar a biometria fetal. Qual propriedade mecânica das ondas sonoras permite construir a imagem do feto no interior do útero materno?",
         ["A reflexão do feixe ultrassônico nas interfaces entre tecidos de diferentes impedâncias acústicas (como líquido amniótico, ossos fetais e placenta).",
          "A ionização atômica que quebra as moléculas de água do útero gerando luz ultravioleta.",
          "A atração gravitacional exercida pelo transdutor sobre a coluna vertebral do feto.",
          "A queima controlada da gordura subcutânea materna por indução térmica focal.",
          "A polarização magnética permanente dos glóbulos vermelhos do cordão umbilical."],
         "A",
         "O transdutor emite som e capta ecos refletidos nas fronteiras teciduais de impedâncias acústicas distintas, calculando distâncias e densidades em tempo real."),

        # 35
        ("Na radioterapia oncológica com feixes externos, o acelerador linear médico gira ao redor do paciente alinhando múltiplos feixes coplanares que se cruzam exatamente no centro do volume tumoral (técnica IMRT ou arcoterapia). O fundamento físico desse cruzamento geométrico é:",
         ["Concentrar a dose destrutiva máxima de radiação no tecido tumoral no ponto de interseção dos feixes, enquanto os tecidos sadios vizinhos recebem frações de dose muito menores e toleráveis.",
          "Acelerar o movimento da mesa cirúrgica para que o paciente adormeça durante o procedimento.",
          "Fundir os ossos da bacia para evitar a disseminação mecânica de células malignas pelo sangue.",
          "Eliminar o oxigênio do interior do tumor por combustão forçada com faíscas elétricas.",
          "Duplicar a velocidade da luz no ponto focal para que os fótons viajem ao infinito."],
         "A",
         "A técnica conformacional modula os feixes para que eles somem uma dose ablativa cumulativa no alvo tumoral enquanto diluem a dose nos tecidos sadios periféricos."),

        # 36
        ("Em relação à sensibilidade biológica das diferentes fases do ciclo celular humano à ação deletéria das radiações ionizantes, em qual fase as células tumorais são mais vulneráveis e radiossensíveis?",
         ["Durante as fases G2 e M (Mitose), momentos em que os cromossomos estão condensados e a maquinaria de divisão celular está plenamente ativa.",
          "Exclusivamente durante a fase de repouso metabólico profundo e quiescência G0.",
          "Durante a síntese de colágeno extracelular no retículo endoplasmático liso.",
          "Apenas quando o núcleo celular estiver completamente desidratado e inerte.",
          "Em nenhuma fase, pois o genoma celular é invulnerável a qualquer feixe eletromagnético."],
         "A",
         "Células em processo de divisão (fases G2 e Mitose) são estruturalmente mais radiossensíveis do que na fase de síntese precoce ou repouso celular."),

        # 37
        ("Um técnico de radiologia realiza disparos diários de raios X através de um comando eletrônico protegido. Se ele permanecer a 2 metros de distância do tubo emissor em vez de se posicionar a apenas 0,5 metro da fonte, qual será a redução na intensidade de dose recebida de acordo com a lei física do inverso do quadrado?",
         ["A dose a 2 metros será 16 vezes menor do que a dose a 0,5 metro.",
          "A dose será reduzida pela metade exata em razão da proporcionalidade direta.",
          "A dose será 4 vezes maior devido à dispersão angular dos elétrons.",
          "A dose permanecerá idêntica, pois a distância não afeta a radiação em recintos fechados.",
          "A intensidade da radiação cairá a zero absoluto por blindagem aerodinâmica do ar."],
         "A",
         "I(2m) / I(0,5m) = (0,5 / 2)^2 = (1/4)^2 = 1/16. Aumentar a distância em 4 vezes (de 0,5m para 2m) reduz a taxa de radiação em 16 vezes."),

        # 38
        ("Qual é a finalidade precípua do uso de filtros de alumínio posicionados na saída do feixe do tubo de raios X médico ('filtração do feixe')?",
         ["Remover os fótons de raios X de baixa energia ('raios moles') que apenas seriam absorvidos pela pele do paciente sem contribuir para a formação da imagem diagnóstica útil.",
          "Colorir o feixe de luz visível para que o técnico possa enxergar a posição exata dos pulmões.",
          "Acelerar os elétrons para que eles atinjam o solo do consultório sem tocar o paciente.",
          "Transformar feixes de raios X em ondas sonoras ultrassônicas de alta definição.",
          "Resfriar o ânodo de tungstênio através da dispersão de jatos de óleo pressurizado."],
         "A",
         "Filtros de alumínio absorvem fótons de baixa energia que causariam dose de radiação desnecessária na pele superficial do paciente sem penetrar até o detector."),

        # 39
        ("A cintilografia óssea utiliza o radioisótopo Tecnécio-99 metaestável (99mTc) conjugado a fosfonatos. Por que o Tecnécio-99m é considerado o radioisótopo ideal de excelência para diagnósticos em Medicina Nuclear em todo o mundo?",
         ["Porque emite fótons gama puros de energia ideal para detecção (~140 keV) e possui meia-vida física curta de apenas cerca de 6 horas, minimizando a dose no organismo.",
          "Porque permanece no corpo do paciente por várias décadas emitindo luz verde decorativa.",
          "Porque é uma substância doce comestível que não requer administração por injeção.",
          "Porque destrói qualquer bactéria presente no hospital por emissão de calor térmico.",
          "Porque atrai a gravidade da Terra estabilizando o esqueleto de pacientes acamados."],
         "A",
         "O 99mTc tem meia-vida de 6h e emite gama de 140 keV quase pura, propiciando excelente resolução de imagem nas gamacâmaras com dose biológica muito baixa."),

        # 40
        ("Qual conduta profissional e técnica deve ser adotada de imediato por uma clínica médica se o relatório mensal de dosimetria individual de um técnico em radiologia acusar leitura com dose acumulada acima do limite de investigação pré-estabelecido pela CNEN?",
         ["Afastar temporariamente o profissional das atividades com radiação, investigar as causas operacionais da superexposição e revisar imediatamente os procedimentos de radioproteção da sala.",
          "Descartar o relatório no lixo hospitalar e ignorar o ocorrido para evitar burocracia governamental.",
          "Aumentar a carga horária de trabalho do funcionário para que ele desenvolva imunidade natural à radiação.",
          "Administrar antibióticos de amplo espectro por via venosa para neutralizar os elétrons do corpo.",
          "Substituir o dosímetro por uma medalha metálica ornamental sem sensores radiológicos."],
         "A",
         "Doses anômalas no dosímetro exigem investigação compulsória imediata do Serviço de Proteção Radiológica, afastamento do operador se necessário e auditoria do equipamento.")
    ]

    questoes_dificeis = [
        # 41
        ("Em um serviço de radioterapia hospitalar, uma fonte selada puntiforme de Cobalto-60 emite fótons gama penetrantes. A taxa de dose medida por um sensor de radiação a 1,0 metro da fonte é de 80 mSv/h. Um médico radioterapeuta precisa adentrar momentaneamente a sala para realizar um ajuste de posicionamento em um dispositivo e posiciona-se a exatamente 4,0 metros de distância da fonte durante um intervalo de 15 minutos (0,25 horas). Desprezando a atenuação pelo ar, qual será a taxa de dose horária na posição do médico e qual a dose efetiva total absorvida por ele durante esse procedimento?",
         ["Taxa de dose a 4,0 metros = 5,0 mSv/h; Dose total absorvida = 1,25 mSv.",
          "Taxa de dose a 4,0 metros = 20,0 mSv/h; Dose total absorvida = 5,0 mSv.",
          "Taxa de dose a 4,0 metros = 10,0 mSv/h; Dose total absorvida = 2,5 mSv.",
          "Taxa de dose a 4,0 metros = 1,25 mSv/h; Dose total absorvida = 0,3125 mSv.",
          "Taxa de dose a 4,0 metros = 40,0 mSv/h; Dose total absorvida = 10,0 mSv."],
         "A",
         "Calcular a taxa de dose na nova distância aplicando a Lei do Inverso do Quadrado: I2 = I1 * (d1 / d2)^2 = 80 mSv/h * (1,0 m / 4,0 m)^2 = 80 * (1/16) = 5,0 mSv/h.",
         "Determinar a dose total absorvida considerando o tempo de permanência: Dose = Taxa * tempo = 5,0 mSv/h * 0,25 h = 1,25 mSv."),

        # 42
        ("A espessura semirredutora (Camada Semirredutora - CSR) de um material de blindagem é a espessura física necessária para atenuar a intensidade de um feixe de radiação ionizante pela metade (50%). Para um determinado feixe de raios X de alta energia, a CSR do chumbo é de 2,0 milímetros. Qual deve ser a espessura total mínima de uma placa de chumbo para reduzir a intensidade original desse feixe para apenas 6,25% de seu valor inicial?",
         ["8,0 milímetros de chumbo (equivalente a 4 camadas semirredutoras sucessivas).",
          "4,0 milímetros de chumbo (equivalente a 2 camadas semirredutoras).",
          "16,0 milímetros de chumbo (equivalente a 8 camadas semirredutoras).",
          "6,0 milímetros de chumbo (equivalente a 3 camadas semirredutoras).",
          "10,0 milímetros de chumbo (equivalente a 5 camadas semirredutoras)."],
         "A",
         "Determinar o número de atenuações pela metade necessárias para atingir 6,25%: I / I0 = (1/2)^n => 6,25% = 0,0625 = 1/16 = (1/2)^4. São necessárias n = 4 camadas semirredutoras.",
         "Calcular a espessura total requerida: Espessura = n * CSR = 4 * 2,0 mm = 8,0 mm de chumbo metálico."),

        # 43
        ("Considere que a norma oficial brasileira CNEN-NN-3.01 estipula um limite de dose efetiva anual para indivíduos ocupacionalmente expostos (IOE) de 20 mSv por ano, calculada como média ponderada em períodos de 5 anos consecutivos, não podendo ultrapassar 50 mSv em nenhum ano isolado. Se um técnico em radiologia atuar 40 semanas por ano, trabalhando 20 horas por semana em procedimentos fluoroscópicos, qual é a taxa de dose horária média máxima permitida na posição de trabalho do operador para que a dose anual regulamentar de 20 mSv não seja excedida?",
         ["0,025 mSv por hora (25 microsieverts por hora).",
          "0,25 mSv por hora (250 microsieverts por hora).",
          "1,0 mSv por hora (1.000 microsieverts por hora).",
          "0,005 mSv por hora (5 microsieverts por hora).",
          "0,10 mSv por hora (100 microsieverts por hora)."],
         "A",
         "Calcular o total de horas de trabalho efetivo por ano: Horas anuais = 40 semanas * 20 horas/semana = 800 horas anuais de operação.",
         "Determinar a taxa de dose limite por hora de trabalho: Taxa máxima = Dose limite anual / Horas anuais = 20 mSv / 800 h = 0,025 mSv/h = 25 microSv/h."),

        # 44
        ("O radiofármaco Fludesoxiglicose (18F-FDG), utilizado mundialmente em exames de PET-Scan, contém o radioisótopo Flúor-18, que possui uma meia-vida física precisa de aproximadamente 110 minutos. Se uma dose de 400 Megabecquerels (MBq) de 18F-FDG for produzida em um cíclotron hospitalar às 08h00 da manhã, qual será a atividade radioativa remanescente dessa amostra às 13h30 do mesmo dia (após transcorridos 330 minutos)?",
         ["50 Megabecquerels (MBq).",
          "100 Megabecquerels (MBq).",
          "25 Megabecquerels (MBq).",
          "200 Megabecquerels (MBq).",
          "12,5 Megabecquerels (MBq)."],
         "A",
         "Calcular o número de períodos de meia-vida decorridos: o intervalo de tempo entre 08h00 e 13h30 é de 5 horas e 30 minutos = 330 minutos. Número de meias-vidas n = 330 min / 110 min = 3 períodos de meia-vida.",
         "Aplicar a lei do decaimento radioativo: Atividade residual = Atividade inicial / (2^n) = 400 MBq / (2^3) = 400 MBq / 8 = 50 MBq."),

        # 45
        ("Na física das radiações ionizantes aplicadas ao tecido biológico, a radiólise da água é o principal desencadeador do dano indireto ao genoma. A sequência de reações desencadeada quando fótons de raios X colidem com moléculas de H2O no citoplasma é expressa corretamente por:",
         ["H2O + fóton -> H2O+ + e-; o elétron hidratado e o cátion reagem com outras moléculas formando radicais hidroxila livres (OH*) altamente oxidantes que clivam o DNA.",
          "H2O + fóton -> 2 H2 + O2; ocorre explosão mecânica imediata das membranas celulares por acúmulo de gás hidrogênio.",
          "H2O + fóton -> H2O2 sólido; o peróxido congela o citoplasma desidratando o retículo celular.",
          "H2O + fóton -> NaOH + HCl; a água do citoplasma dissocia-se em soda cáustica e ácido muriático puro.",
          "H2O + fóton -> H3O+ estático; a água se converte em cristais de gelo que impedem a passagem de corrente."],
         "A",
         "Acompanhar a ionização molecular inicial da água: a radiação ionizante ejeta um elétron orbital da água formando o radical cátion H2O+ e um elétron livre de alta energia (e-).",
         "Compreender a cascata de radicais oxidantes: H2O+ decompõe-se rapidamente em H+ e radical hidroxila livre (*OH). O radical hidroxila possui um elétron desemparelhado extremamente reativo que ataca as ligações de hidrogênio e pontes fosfodiéster do DNA, causando quebras de fita simples e dupla."),

        # 46
        ("Um setor de oncologia pediátrica decide reformar sua sala de radiologia e precisa substituir uma blindagem de chumbo puro de 6,0 mm de espessura por paredes de concreto baritado. Sabendo que o poder de atenuação de 1,0 mm de chumbo equivale ao poder de atenuação de 10,0 mm de concreto baritado para a faixa de energia diagnóstica utilizada, qual espessura mínima de concreto baritado deverá ser construída nas paredes da nova sala?",
         ["60,0 milímetros (6,0 centímetros).",
          "6,0 milímetros (0,6 centímetros).",
          "120,0 milímetros (12,0 centímetros).",
          "30,0 milímetros (3,0 centímetros).",
          "600,0 milímetros (60,0 centímetros)."],
         "A",
         "Determinar a espessura em chumbo equivalente requerida pela proteção radiológica: Espessura em chumbo = 6,0 mm.",
         "Aplicar o fator de equivalência estrutural do concreto baritado: como 1,0 mm de Pb = 10,0 mm de concreto baritado, a espessura correspondente é Espessura = 6,0 mm * 10,0 = 60,0 mm = 6,0 cm."),

        # 47
        ("Considere os seguintes três pacientes atendidos em um hospital geral: (I) Paciente A realizou uma ultrassonografia de abdômen total; (II) Paciente B realizou uma Ressonância Magnética da coluna lombar; (III) Paciente C realizou uma Tomografia Computadorizada de tórax. Ao voltarem para casa no mesmo dia, quais desses pacientes representam algum risco potencial de emissão de radiação ionizante para crianças ou mulheres grávidas em sua residência?",
         ["Nenhum dos três pacientes emite qualquer tipo de radiação ionizante nem oferece qualquer risco à família ao chegar em casa.",
          "Apenas o Paciente C emite raios X residuais pela pele por até 48 horas após o exame.",
          "Apenas os Pacientes A e B, pois os ecos ultrassônicos e as ondas de rádio permanecem ecoando nos pulmões.",
          "Todos os três pacientes emitem radiação perigosa e devem ser isolados em quartos separados por uma semana.",
          "Apenas o Paciente B, cujos prótons magnetizados atraem facas e garfos de metal na cozinha."],
         "A",
         "Analisar o princípio físico de cada exame diagnóstico realizado: USG opera por ondas sonoras inofensivas; RMN opera por campo magnético e radiofrequência sem radiação ionizante; TC utiliza feixes de raios X transmitidos durante o escaneamento.",
         "Concluir sobre a ausência de contaminação residual: em nenhum desses exames qualquer substância radioativa é injetada ou incorporada ao corpo. O raio X da TC cessa no mesmo instante do disparo do tubo. Assim, nenhum dos três pacientes se torna radioativo, e todos podem interagir normalmente com familiares imediatamente após os exames."),

        # 48
        ("Um técnico em radiologia está posicionado a 2,0 metros de um tubo de raios X durante um procedimento de fluoroscopia contínua e absorve uma dose de 120 microSv em 10 minutos. Se em uma próxima intervenção o profissional puder dobrar sua distância de afastamento para 4,0 metros e, simultaneamente, reduzir o tempo do disparo para apenas 5 minutos de fluoroscopia, qual será a nova dose absorvida por ele?",
         ["15 microSieverts.",
          "30 microSieverts.",
          "60 microSieverts.",
          "7,5 microSieverts.",
          "3 microSieverts."],
         "A",
         "Calcular o efeito do aumento da distância pela Lei do Inverso do Quadrado: dobrar a distância de 2,0 m para 4,0 m reduz a taxa de dose em um fator de (2/4)^2 = (1/2)^2 = 1/4.",
         "Calcular o efeito conjugado da redução do tempo de exposição: a dose é diretamente proporcional ao tempo. Reduzir o tempo de 10 min para 5 min diminui a dose pela metade (fator 1/2). A dose final combinada será Dose = 120 microSv * (1/4) * (1/2) = 120 * (1/8) = 15 microSv."),

        # 49
        ("O Iodo-131 (131I) decai por emissão combinada de partículas beta negativas e fótons gama, com uma meia-vida radioativa física de 8,0 dias. Um paciente com carcinoma metastático de tireoide é internado em quarto terapêutico blindado e ingere uma dose terapêutica líquida com atividade de 3.200 MBq. Supondo que nenhuma fração do iodo fosse eliminada biologicamente pela urina e considerando puramente o decaimento radioativo físico, após quantos dias a atividade da fonte no organismo decairá para 100 MBq?",
         ["40 dias (equivalente a 5 meias-vidas de 8 dias).",
          "24 dias (equivalente a 3 meias-vidas de 8 dias).",
          "16 dias (equivalente a 2 meias-vidas de 8 dias).",
          "32 dias (equivalente a 4 meias-vidas de 8 dias).",
          "48 dias (equivalente a 6 meias-vidas de 8 dias)."],
         "A",
         "Determinar o número de meias-vidas n necessárias para a redução de atividade: Atividade final = Atividade inicial / (2^n) => 100 MBq = 3.200 MBq / (2^n) => 2^n = 3.200 / 100 = 32. Como 32 = 2^5, temos n = 5 períodos de meia-vida.",
         "Calcular o tempo físico decorrido em dias: Tempo total = n * T1/2 = 5 * 8,0 dias = 40 dias."),

        # 50
        ("Em um acelerador linear moderno de radioterapia conformacional 3D (RT-3D), um feixe colimado de raios X de megavoltagem atravessa tecidos saudáveis superficiais até atingir a profundidade de um tumor hepático. O fenômeno de 'poupança da pele' (Skin Sparing Effect) característico de feixes de alta energia ocorre porque:",
         ["A dose máxima de radiação absorvida não se deposita na epiderme superficial, mas atinge seu pico a uma certa profundidade tecidual (profundidade de equilíbrio eletrônico), protegendo a pele do paciente.",
          "O ar do acelerador resfria a pele com nitrogênio líquido estéril durante a radiação.",
          "A radiação de alta energia é repelida pelas gorduras superficiais sem causar deposição de elétrons.",
          "Os feixes de megavoltagem atravessam o corpo humano sem colidir com nenhum elétron atômico.",
          "O colimador projeta uma sombra magnética que blinda a pele contra qualquer absorção."],
         "A",
         "Compreender a física do equilíbrio de partículas carregadas secundárias: fótons de megavoltagem ejetam elétrons rápidos primários que se movem predominantemente para frente, liberando energia cinética ao longo de seu percurso.",
         "Explicar a distribuição de dose em profundidade: como a densidade de elétrons secundários cresce com a profundidade até alcançar o equilíbrio com a atenuação do feixe de fótons, o pico de deposição de dose ocorre a vários milímetros ou centímetros sob a superfície, poupando a pele de graves radiodermites superficiais."),

        # 51
        ("Uma paciente com suspeita de embolia pulmonar realiza um exame de cintilografia pulmonar de inalação/perfusão em um centro de Medicina Nuclear. Ela inala um aerossol contendo Tecnécio-99m e recebe por via intravenosa microagregados de albumina também marcados com 99mTc. Qual é a principal diferença de princípio entre esse exame funcional e uma radiografia convencional de tórax?",
         ["Na cintilografia o corpo do paciente atua como fonte radioativa emissora e o detector externo capta o funcionamento metabólico e a distribuição de fluxo sanguíneo; na radiografia convencional a fonte é externa e o detector capta a atenuação anatômica estática.",
          "A cintilografia utiliza apenas ondas mecânicas inaudíveis enquanto a radiografia usa campos magnéticos contínuos.",
          "A radiografia convencional destrói tumores malignos enquanto a cintilografia apenas resfria a temperatura pulmonar.",
          "Na radiografia o paciente engole cápsulas metálicas de chumbo e na cintilografia respira ar comprimido.",
          "Ambos os exames são absolutamente idênticos em tecnologia, diferenciando-se apenas pelo modelo do computador."],
         "A",
         "Diferenciar a radiologia de transmissão da medicina nuclear de emissão: na radiografia, feixes gerados externamente atravessam a anatomia e são atenuados diferencialmente, gerando imagens anatômicas estruturais 2D.",
         "Compreender a medicina nuclear: radiofármacos integrados aos tecidos emitem radiação internamente (de dentro para fora), permitindo às gamacâmaras mapear parâmetros funcionais, fisiológicos e metabólicos de perfusão em tempo real."),

        # 52
        ("Durante o planejamento radioterápico de um tumor prostático, o físico-médico calcula a probabilidade de controle tumoral (TCP) e a probabilidade de complicação no tecido normal vizinho (NTCP), como o reto e a bexiga. O objetivo central da técnica de IMRT (Radioterapia por Intensidade Modulada) nesse contexto clínico é:",
         ["Maximizar a probabilidade de cura do tumor elevando a dose na próstata enquanto minimiza a probabilidade de lesões crônicas na parede retal e na bexiga através de colimadores multilâminas dinâmicos.",
          "Paralisar os movimentos intestinais do paciente através de feixes sonoros ultrassônicos.",
          "Substituir o tecido ósseo da bacia por resinas acrílicas imunes à radiação.",
          "Aumentar a dosagem na bexiga para prevenir infecções bacterianas hospitalares.",
          "Realizar o procedimento em menos de três segundos para evitar o aquecimento das lâmpadas."],
         "A",
         "Definir o índice terapêutico em oncologia radioterápica: o objetivo é obter a máxima dose conformada no volume-alvo (TCP elevado) com o menor dano aos órgãos de risco adjacentes (NTCP minimizado).",
         "Explicar a tecnologia IMRT: lâminas metálicas de tungstênio controladas por computador modulam a intensidade do feixe de raios X durante a rotação do acelerador, esculpindo doses côncavas complexas que protegem estruturas sensíveis vizinhas como reto e bexiga."),

        # 53
        ("Ao medir a radiação cósmica recebida pela tripulação de um voo comercial de passageiros em rota transpolar intercontinental voando a 11.000 metros de altitude, um dosímetro registra uma taxa de dose de 5 microSv por hora (significativamente maior que os 0,1 microSv/h ao nível do mar). Essa elevação da taxa de dose com a altitude explica-se biofisicamente porque:",
         ["Em altitudes elevadas a camada de ar atmosférico que atua como blindagem protetora natural contra os raios cósmicos galácticos e solares é muito menos espessa e rarefeita.",
          "A turbina das aeronaves queima querosene de aviação sintetizando núcleos de urânio enriquecido no ar.",
          "O oxigênio das cabines de passageiros é purificado por filtros ionizantes que emitem raios X contínuos.",
          "A alta velocidade do avião atrai elétrons solares através de efeito fotoelétrico aerodinâmico.",
          "A temperatura abaixo de zero congela as ondas eletromagnéticas concentrando-as nas asas."],
         "A",
         "Compreender a atmosfera como blindagem radiológica: a coluna total de ar atmosférico ao nível do mar oferece blindagem equivalente a cerca de 10 metros de água contra partículas cósmicas.",
         "Avaliar o impacto da altitude: ao subir a 11 km de altitude (tropopausa), a espessura da coluna de ar filtrante cai drasticamente, aumentando o fluxo de nêutrons e múons cósmicos primários e secundários incidentes sobre a fuselagem da aeronave."),

        # 54
        ("Considere um feixe colimado de raios X com intensidade I0 incidindo perpendicularmente sobre uma barreira composta por duas camadas justapostas de materiais de blindagem diferentes: uma primeira placa com espessura correspondente a 2 Camadas Semirredutoras (2 CSR) do material A, seguida por uma segunda placa correspondente a 3 Camadas Semirredutoras (3 CSR) do material B. Qual fração percentual exata da intensidade original do feixe conseguirá emergir após atravessar essa barreira combinada?",
         ["3,125% da intensidade original (I = I0 / 32).",
          "6,25% da intensidade original (I = I0 / 16).",
          "12,5% da intensidade original (I = I0 / 8).",
          "1,5625% da intensidade original (I = I0 / 64).",
          "20,0% da intensidade original por compensação dielétrica."],
         "A",
         "Somar o total de camadas semirredutoras sucessivas na trajetória do feixe: n_total = n_A + n_B = 2 + 3 = 5 camadas semirredutoras.",
         "Calcular a atenuação cumulativa exponencial: I / I0 = (1/2)^n_total = (1/2)^5 = 1/32 = 0,03125 = 3,125% da intensidade original."),

        # 55
        ("Na proteção contra radiações ionizantes de alta energia, o chumbo puro é excelente para atenuar raios X e gama, mas NUNCA deve ser utilizado como blindagem primária única para feixes de elétrons ou partículas beta de alta energia (como as emitidas pelo Estrôncio-90). Em vez de chumbo, deve-se utilizar primeiro uma blindagem de material de baixo número atômico (como acrílico ou alumínio). Essa recomendação técnica imperiosa deve-se ao fato de que:",
         ["Elétrons rápidos colidindo com núcleos pesados de alto Z (como o chumbo) desaceleram bruscamente e sofrem o fenômeno de Bremsstrahlung (radiação de freamento), emitindo raios X secundários altamente penetrantes.",
          "O chumbo reage quimicamente com os elétrons explodindo em chamas de gás venenoso.",
          "Partículas beta dissolvem a matriz cristalina do chumbo transformando-o em mercúrio líquido.",
          "O acrílico atrai os elétrons transformando-os em prótons estáveis por decaimento forçado.",
          "O chumbo perde sua densidade e torna-se um gás inflamável quando bombardeado por elétrons."],
         "A",
         "Compreender a produção de radiação de freamento (Bremsstrahlung): a probabilidade de elétrons emitirem raios X de freamento ao desacelerarem no campo coulombiano nuclear é proporcional ao quadrado do número atômico (Z^2) do meio desacelerador.",
         "Concluir o projeto da blindagem beta: se elétrons colidirem com chumbo (Z = 82), produzem intensa radiação secundária penetrante de raios X. Usando primeiro materiais de baixo Z (como acrílico, Z ~ 6 a 7), os elétrons perdem energia primariamente por colisões atômicas ionizantes com mínima produção de raios X de freamento."),

        # 56
        ("Um técnico em radiologia acidentalmente tocou uma ampola metálica aquecida de tubo de raio X em operação, sofrendo uma pequena queimadura térmica na mão. Em outro momento, ele recebeu uma leitura dosimétrica de radiação de corpo inteiro em nível moderado. Esse cenário exemplifica com precisão a distinção conceitual médica entre:",
         ["Contaminação radioativa, irradiação externa e lesão mecânico-térmica convencional.",
          "Envenenamento nuclear crônico e síndrome aguda da radiação hematopoiética.",
          "Degradação genética induzida por campos sonoros mecânicos ultrassônicos.",
          "Fusão nuclear epidérmica assistida por fótons luminosos inofensivos.",
          "Necrose osmótica provocada por desidratação do líquido intersticial cutâneo."],
         "A",
         "Diferenciar que a queimadura na carcaça do tubo é puramente térmica (efeito joule mecânico do aquecimento dos componentes elétricos da máquina), sem qualquer relação biológica com radiação nuclear.",
         "Compreender o conceito de irradiação externa: o técnico foi exposto à passagem de feixe eletromagnético sem que nenhum átomo radioativo ficasse depositado sobre seu corpo ou pele (não houve contaminação radioativa), ilustrando a clássica separação física entre queimar-se termicamente, ser irradiado e ser contaminado."),

        # 57
        ("Um paciente com hipertireoidismo severo por Doença de Graves recebe tratamento definitivo com dose ablativa ambulatorial de Iodo-131 em cápsula oral. A equipe médica orienta o paciente a dormir em cama separada de seu cônjuge por 7 dias, manter distância mínima de 2 metros de crianças e gestantes, e dar duas descargas após usar o vaso sanitário. Qual é a justificativa técnica para essas orientações específicas de biossegurança radiológica?",
         ["O Iodo-131 emite radiação gama penetrante de dentro do corpo do paciente (irradiando pessoas próximas) e sua fração excedente é excretada pela urina e saliva, criando risco de contaminação cruzada interna para terceiros.",
          "O iodo emite vapores inflamáveis de gás cloro que podem explodir em contato com carpetes de lã.",
          "O paciente desenvolve campos gravitacionais anômalos que desregulam marcapassos a cinco metros de distância.",
          "A tireoide passa a repelir o ar atmosférico tornando o ambiente doméstico rarefeito.",
          "O tratamento oral atrai insetos vetores de doenças parasitárias gastrointestinais."],
         "A",
         "Avaliar a emissão da radiação interna: o Iodo-131 emite fótons gama de 364 keV que emergem através da pele do paciente, exigindo distância física de terceiros para cumprir a lei do inverso do quadrado da distância.",
         "Identificar a via de excreção metabólica: como o iodo não fixado na tireoide é depurado e excretado pelos rins na urina e pelas glândulas salivares nos primeiros dias, medidas de higiene individual em sanitários evitam a ingestão inadvertida ou contaminação externa por outros familiares."),

        # 58
        ("No controle de qualidade diário de um tomógrafo computadorizado, um físico-médico realiza a calibração da Escala Hounsfield (HU) digitalizando um simulador volumétrico de água pura desaerada. De acordo com a definição padronizada da escala de coeficientes de atenuação linear de Hounsfield, qual é o valor numérico de Unidade Hounsfield (HU) atribuído à água pura e qual o valor atribuído ao ar atmosférico normal?",
         ["Água pura = 0 HU; Ar atmosférico = -1.000 HU.",
          "Água pura = 1.000 HU; Ar atmosférico = 0 HU.",
          "Água pura = 100 HU; Ar atmosférico = -100 HU.",
          "Água pura = 0 HU; Ar atmosférico = +1.000 HU.",
          "Água pura = -500 HU; Ar atmosférico = +500 HU."],
         "A",
         "Compreender a definição matemática da Escala Hounsfield: HU = 1.000 * (mu_tecido - mu_água) / (mu_água - mu_ar).",
         "Concluir os pontos de calibração universal: para a água pura, o numerador anula-se, resultando em rigorosamente 0 HU. Para o ar atmosférico, cujo coeficiente de atenuação mu é praticamente zero frente à água, a escala atinge seu limite inferior padronizado de -1.000 HU. Ossos densos situam-se acima de +1.000 HU."),

        # 59
        ("A mamografia moderna utiliza alvos metálicos de molibdênio (Mo, Z = 42) ou ródio (Rh, Z = 45) operando em baixas tensões de aceleração (25 a 32 kV), ao contrário dos tubos de radiografia convencional de tórax que utilizam ânodos de tungstênio (W, Z = 74) operando a 100-120 kV. O motivo físico primordial para essa escolha tecnológica especializada na mamografia é:",
         ["Produzir raios X característicos de baixa energia (17 a 20 keV) que propiciam máximo contraste óptico entre o tecido adiposo, o parênquima glandular fibroso e as microcalcificações minerais da mama.",
          "Evitar que o tubo superaqueça e quebre os espelhos de focalização de vidro policristalino.",
          "Reduzir o custo operacional do equipamento dispensando o consumo de energia da rede elétrica.",
          "Impedir que as ondas mecânicas do tubo interfiram nas vibrações do diafragma da paciente.",
          "Transformar a mama em uma câmara escura que reflita fótons visíveis fluorescentes."],
         "A",
         "Analisar o desafio radiológico do tecido mamário: a mama é composta essencialmente por tecidos moles com coeficientes de atenuação muito próximos (gordura e glândula).",
         "Explicar a escolha dos ânodos de Mo e Rh: essas ligas emitem picos de radiação característica em energias baixas ideais (~17 a 20 keV) que maximizam o efeito fotoelétrico frente ao espalhamento Compton, proporcionando o alto contraste radiológico indispensável para visualizar minúsculas microcalcificações malignas precoces."),

        # 60
        ("Em caso de acidente nuclear com liberação de pluma radioativa na atmosfera contendo grandes quantidades do radioisótopo Iodo-131, os protocolos internacionais de Defesa Civil recomendam a distribuição emergencial imediata de comprimidos de Iodeto de Potássio (KI) estável não radioativo à população local. A fundamentação biofísica e fisiológica dessa intervenção médica profilática consiste em:",
         ["Saturar precocemente todos os receptores bioquímicos e folículos da tireoide com iodo estável inofensivo, impedindo que a glândula absorva e concentre o Iodo-131 radioativo inalado da pluma atmosférica.",
          "Neutralizar as partículas nucleares no ar através de uma reação de precipitação gasosa estática.",
          "Eliminar todos os outros órgãos do corpo para concentrar a imunidade nos linfonodos cervicais.",
          "Destruir a membrana plasmática das células para que a radiação não encontre matéria biológica.",
          "Induzir sonolência profunda para reduzir a frequência respiratória dos cidadãos atingidos."],
         "A",
         "Compreender a fisiologia da captação tireoidiana de iodeto: a glândula tireoide utiliza um mecanismo de transporte ativo (simporte sódio-iodeto, NIS) para captar e concentrar avidamente iodeto plasmático com capacidade máxima de saturação.",
         "Explicar o bloqueio competitivo profilático: ao administrar uma sobrecarga terapêutica de iodeto de potássio frio (não radioativo, KI), a tireoide atinge saturação total de seus estoques. Caso a pessoa inale ou ingira Iodo-131 da nuvem radioativa posteriormente, o radioisótopo não encontra vagas de incorporação metabólica na glândula e é eliminado rapidamente pelos rins sem irradiar o tecido tireoidiano, prevenindo câncer de tireoide radioinduzido.")
    ]

    # Construção do documento
    linhas = []
    linhas.append("---")
    linhas.append('série: "9º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Matéria e energia"')
    linhas.append('objeto_de_conhecimento: "Radiações e suas aplicações na saúde"')
    linhas.append("habilidades:")
    linhas.append('  - "EF09CI07"')
    linhas.append('ebook_fonte: "content/fundamental-2/9-ano/ciencias/cap-07-radiacoes-aplicacoes-saude-seguranca/ebooks/ef09ci07.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "radiações na medicina"')
    linhas.append('  - "radiação ionizante e não ionizante"')
    linhas.append('  - "radiografia e tomografia"')
    linhas.append('  - "ressonância magnética"')
    linhas.append('  - "ultrassonografia"')
    linhas.append('  - "radioterapia e medicina nuclear"')
    linhas.append('  - "radioproteção e dosimetria"')
    linhas.append("fonte_bibliografica:")
    linhas.append('  - "BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/SEB, 2018."')
    linhas.append('  - "CNEN. Comissão Nacional de Energia Nuclear. Diretrizes Básicas de Proteção Radiológica: Norma CNEN NN 3.01. Rio de Janeiro: CNEN, 2014."')
    linhas.append('  - "HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física, Volume 4: Óptica e Física Moderna. 10. ed. Rio de Janeiro: LTC, 2016."')
    linhas.append('  - "OKUNO, Emico; YOSHIMURA, Elisabeth Mateus. Física das Radiações. São Paulo: Oficina de Textos, 2010."')
    linhas.append('  - "ORGANIZAÇÃO MUNDIAL DA SAÚDE (OMS). Manual de Proteção Radiológica em Hospitais e Práticas Médicas. Genebra: OMS/IAEA, 2018."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Radiações e Suas Aplicações na Saúde\n")

    # BÁSICAS 1 a 20
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    letras = ["A", "B", "C", "D", "E"]
    for i, (enun, alts, gab, exp) in enumerate(questoes_basicas, 1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI07 | dificuldade: basico | objeto: Radiações e suas aplicações na saúde -->")
        linhas.append(f"### Questão {i:02d}")
        linhas.append(f"{enun}\n")
        for let, alt in zip(letras, alts):
            linhas.append(f"- ({let}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> **Justificativa:** {exp}\n")

    # INTERMEDIÁRIAS 21 a 40
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enun, alts, gab, exp) in enumerate(questoes_intermediarias, 21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI07 | dificuldade: intermediario | objeto: Radiações e suas aplicações na saúde -->")
        linhas.append(f"### Questão {i:02d}")
        linhas.append(f"{enun}\n")
        for let, alt in zip(letras, alts):
            linhas.append(f"- ({let}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> **Justificativa:** {exp}\n")

    # DIFÍCEIS 41 a 60
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enun, alts, gab, et1, et2) in enumerate(questoes_dificeis, 41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI07 | dificuldade: dificil | objeto: Radiações e suas aplicações na saúde -->")
        linhas.append(f"### Questão {i:02d}")
        linhas.append(f"{enun}\n")
        for let, alt in zip(letras, alts):
            linhas.append(f"- ({let}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> - **Etapa 1:** {et1}")
        linhas.append(">")
        linhas.append(f"> - **Etapa 2:** {et2}\n")

    linhas.append("## Referências\n")
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC): Educação é a Base**. Versão final. Brasília: MEC/SEB, 2018.")
    linhas.append("- COMISSÃO NACIONAL DE ENERGIA NUCLEAR (CNEN). **Diretrizes Básicas de Proteção Radiológica: Norma CNEN NN 3.01**. Rio de Janeiro: CNEN, 2014.")
    linhas.append("- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física, Volume 4: Óptica e Física Moderna**. 10. ed. Rio de Janeiro: LTC, 2016.")
    linhas.append("- OKUNO, Emico; YOSHIMURA, Elisabeth Mateus. **Física das Radiações**. São Paulo: Oficina de Textos, 2010.")
    linhas.append("- ORGANIZAÇÃO MUNDIAL DA SAÚDE (OMS). **Manual de Proteção Radiológica em Hospitais e Práticas Médicas**. Genebra: OMS/IAEA, 2018.\n")

    conteudo = "\n".join(linhas)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("temp_draft.md gerado com sucesso para o Cap 07!")

if __name__ == "__main__":
    main()

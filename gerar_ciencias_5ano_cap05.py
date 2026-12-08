# -*- coding: utf-8 -*-
import os
import subprocess
import sys

def main():
    dest = r"content/fundamental-1/5-ano/ciencias/cap-05-nutricao-digestorio-respiratorio/ebooks/ef05ci06-exercicios.md"
    tmp = "temp_draft.md"
    
    lines = [
        "---",
        'série: "5º Ano"',
        'disciplina: "Ciências"',
        'objeto_de_conhecimento: "Nutrição do organismo e correspondência dos sistemas digestório e respiratório"',
        'ebook_fonte: "ef05ci06.md"',
        'habilidades: "EF05CI06"',
        'total_exercicios: 60',
        'distribuicao:',
        '  basico: 20',
        '  intermediario: 20',
        '  dificil: 20',
        "---",
        "",
        "# Exercícios — Nutrição do Organismo: Sistemas Digestório e Respiratório",
        "",
        "## Nível Básico (Questões 1-20)",
        ""
    ]
    
    # 20 Questões Básicas (q01-q20)
    basicas = [
        (
            "Do ponto de vista biológico e celular, a nutrição do corpo humano consiste fundamentalmente em:",
            [
                "Apenas mastigar alimentos volumosos para encher o estômago de comida.",
                "Fornecer às células nutrientes combustíveis (como a glicose) e gás oxigênio para a produção contínua de energia vital (ATP).",
                "Armazenar gordura no corpo para não precisar respirar ar durante a noite.",
                "Ingerir água pura uma vez ao mês sem qualquer necessidade de carboidratos.",
                "Um processo voluntário que termina no momento em que engolimos a refeição."
            ],
            "B",
            "A nutrição celular requer o trabalho conjunto da digestão (que fornece moléculas de glicose e nutrientes) e da respiração (que fornece oxigênio para queimar a glicose nas mitocôndrias)."
        ),
        (
            "Em qual órgão do trato gastrointestinal tem início a digestão química dos carboidratos (como o amido de pães e batatas)?",
            [
                "No estômago, por ação do ácido clorídrico.",
                "Na cavidade bucal, pela ação da enzima amilase salivar (ptialina).",
                "No intestino grosso, através da microbiota bacteriana.",
                "No esôfago, pelo atrito com a parede muscular lisa.",
                "No fígado, através da injeção de bile líquida."
            ],
            "B",
            "A digestão química dos amidos inicia-se na boca através da ptialina (amilase salivar), que quebra polissacarídeos em maltose sob pH neutro."
        ),
        (
            "Qual estrutura cartilaginosa atua como uma válvula protetora que fecha a entrada da via aérea respiratória (laringe) durante a deglutição?",
            [
                "A epiglote.",
                "A traqueia.",
                "A úvula palatina.",
                "A amígdala lingual.",
                "A pleura pulmonar."
            ],
            "A",
            "A epiglote rebate sobre a glote durante o ato de engolir, impedindo que o bolo alimentar caia na traqueia e cause engasgos e asfixia."
        ),
        (
            "Como são denominadas as ondas involuntárias de contração da musculatura lisa que transportam o alimento ao longo do esôfago e intestinos?",
            [
                "Batimentos ciliares.",
                "Movimentos peristálticos (ou peristaltismo).",
                "Reflexos patelares.",
                "Contrações cardíacas sistólicas.",
                "Espirros respiratórios."
            ],
            "B",
            "O peristaltismo é o mecanismo neuromuscular involuntário que propulsiona o bolo alimentar e o quimo unidirecionalmente pelo tubo digestório."
        ),
        (
            "No estômago, o suco gástrico é composto predominantemente por ácido clorídrico ($HCl$) e pela enzima pepsina. A pepsina inicia a digestão de qual tipo de nutriente?",
            [
                "Proteínas (quebrando-as em fragmentos menores chamados peptídeos).",
                "Gorduras vegetais puras.",
                "Sais minerais como ferro e cálcio.",
                "Vitaminas hidrossolúveis.",
                "Água destilada pura."
            ],
            "A",
            "A pepsina é uma protease gástrica ativada pelo ácido clorídrico que atua especificamente na quebra das ligações peptídicas das proteínas."
        ),
        (
            "Qual é o principal órgão do sistema digestório responsável pela digestão química final e pela absorção da quase totalidade dos nutrientes para a corrente sanguínea?",
            [
                "O intestino delgado.",
                "O estômago.",
                "O intestino grosso.",
                "O esôfago.",
                "A vesícula biliar."
            ],
            "A",
            "O intestino delgado (duodeno, jejuno e íleo) é o grande centro de digestão e absorção de monossacarídeos, aminoácidos, ácidos graxos e vitaminas."
        ),
        (
            "A parede interna do intestino delgado apresenta milhões de dobras e projeções digitiformes chamadas vilosidades e microvilosidades. Qual é a função dessa arquitetura anatômica?",
            [
                "Multiplicar a área superficial de absorção de nutrientes em centenas de vezes.",
                "Armazenar gordura sólida para proteger o abdômen contra socos.",
                "Impedir que a água ingerida entre na corrente sanguínea.",
                "Fazer o intestino delgado pesar dez vezes mais que o cérebro.",
                "Produzir saliva ácida para matar vermes intestinais."
            ],
            "A",
            "As vilosidades e microvilosidades expandem a superfície de absorção intestinal para cerca de 250 a 300 metros quadrados, permitindo absorção ultrarrápida."
        ),
        (
            "A bile é um líquido esverdeado produzido pelo fígado e armazenado na vesícula biliar. Em relação à digestão, a função biológica exclusiva da bile é:",
            [
                "Emulsionar gorduras (atuando como detergente que divide grandes gotas em micelas menores para facilitar o trabalho da lipase).",
                "Digerir amido transformando-o em açúcar cristal de cozinha.",
                "Quebrar proteínas vegetais em aminoácidos essenciais puros.",
                "Produzir ácido clorídrico concentrado para queimar os alimentos.",
                "Congelar os lipídios para que eles sejam eliminados nas fezes."
            ],
            "A",
            "A bile não contém enzimas digestivas; ela contém sais biliares que emulsionam fisicamente as gorduras, aumentando a superfície de ataque da lipase pancreática."
        ),
        (
            "O pâncreas secreta no duodeno o suco pancreático, rico em enzimas e bicarbonato de sódio. O bicarbonato exerce a função crucial de:",
            [
                "Neutralizar a acidez do quimo vindo do estômago, elevando o pH para cerca de 8,0 para permitir a ação das enzimas intestinais.",
                "Acidificar o intestino até pH zero para queimar os alimentos sólidos.",
                "Colorir os alimentos de vermelho brilhante para atrair os glóbulos brancos.",
                "Transformar a água potável em óleo mineral lubrificante.",
                "Solidificar a glicose em pedras de açúcar no interior do duodeno."
            ],
            "A",
            "O bicarbonato de sódio neutraliza o ácido gástrico irritante, criando um meio alcalino ideal para a atividade catalítica das enzimas digestivas do pâncreas."
        ),
        (
            "A principal função fisiológica desempenhada pelo intestino grosso no final da digestão humana é a:",
            [
                "Reabsorção maciça de água e sais minerais, com formação das fezes e abrigo de bactérias benéficas da microbiota.",
                "Absorção de 100% das proteínas e vitaminas da refeição.",
                "Digestão de carnes cruas através de dentes microscópicos internos.",
                "Produção de gás oxigênio puro para bombear aos pulmões.",
                "Filtragem da urina que será eliminada pela bexiga natatória."
            ],
            "A",
            "O intestino grosso reabsorve a maior parte da água utilizada no processo digestivo, consolidando a massa fecal e abrigando a microbiota produtora de vitaminas."
        ),
        (
            "Por qual razão fisiológica é muito mais saudável inspirar o ar atmosférico pelo nariz em vez de respirar pela boca?",
            [
                "As fossas nasais possuem pelos, muco e vasos sanguíneos que filtram impurezas, aquecem e umedecem o ar antes de chegar aos pulmões.",
                "A boca não possui ligação com a traqueia humana, apenas com os ouvidos.",
                "O nariz transforma o oxigênio do ar em glicose líquida para o sangue.",
                "A respiração pela boca congela os dentes e quebra a mandíbula óssea.",
                "O ar que entra pela boca viaja diretamente para os rins e bexiga."
            ],
            "A",
            "O nariz condiciona o ar: as vibrissas e o muco retêm poeira e microrganismos, enquanto os capilares superficiais aquecem o ar à temperatura corporal de 36 °C."
        ),
        (
            "A traqueia humana é um tubo condutor de ar reforçado por anéis de cartilagem rígida em formato de 'C'. Esses anéis existem para:",
            [
                "Impedir que a traqueia se feche (colapse) durante as variações de pressão da inspiração e expiração.",
                "Triturar pedaços de carne que tenham sido engolidos sem mastigar.",
                "Aquecer o pescoço da pessoa durante tempestades frias de inverno.",
                "Produzir sons musicais agudos sempre que o coração bate no peito.",
                "Guardar oxigênio de reserva caso a pessoa fique embaixo d'água."
            ],
            "A",
            "A rigidez dos anéis cartilaginosos impede o colabamento da luz traqueal sob as pressões subatmosféricas geradas durante a inspiração pulmonar."
        ),
        (
            "As trocas gasosas entre o ar atmosférico e o sangue ocorrem em bolsas microscópicas nos pulmões chamadas:",
            [
                "Alvéolos pulmonares.",
                "Cápsulas de Bowman.",
                "Vilosidades gástricas.",
                "Brônquios principais duros.",
                "Gânglios linfáticos faríngeos."
            ],
            "A",
            "Os alvéolos pulmonares são estruturas em fundo de cego extremamente vascularizadas onde se processa a hematose por difusão gasosa."
        ),
        (
            "O processo biológico no qual o oxigênio passa dos alvéolos para o sangue e o dióxido de carbono passa do sangue para os alvéolos recebe o nome de:",
            [
                "Hematose pulmonar.",
                "Digestão anaeróbia.",
                "Fagocitose celular.",
                "Emulsificação lipídica.",
                "Peristaltismo aéreo."
            ],
            "A",
            "Hematose é o intercâmbio gasoso passivo que converte o sangue venoso pobre em oxigênio em sangue arterial oxigenado na rede capilar alveolar."
        ),
        (
            "Qual é a proteína contida no interior das hemácias (glóbulos vermelhos) que se liga aos átomos de oxigênio para transportá-lo pelos vasos sanguíneos?",
            [
                "Hemoglobina.",
                "Queratina capilar.",
                "Colágeno ósseo.",
                "Insulina hormonal.",
                "Amilase salivar."
            ],
            "A",
            "A hemoglobina possui quatro grupamentos heme com ferro que se ligam cooperativamente ao oxigênio, formando a oxiemoglobina para transporte sistêmico."
        ),
        (
            "A ventilação pulmonar (ato mecânico de encher e esvaziar o peito de ar) e a respiração celular (nas mitocôndrias) diferem porque a respiração celular:",
            [
                "É a reação química que queima a glicose com oxigênio para fabricar moléculas de energia (ATP) dentro das células.",
                "Consiste apenas em movimentar as costelas para cima e para baixo no tórax.",
                "Ocorre exclusivamente dentro dos dentes quando mastigamos carne bovina.",
                "É um processo voluntário que só acontece quando a pessoa pensa em respirar.",
                "Não utiliza nenhum gás, funcionando apenas com água mineral doce."
            ],
            "A",
            "Ventilar é a mecânica macroscópica de renovação do ar nos pulmões; respirar biologicamente é a quebra intracelular da glicose com $O_2$ para síntese de ATP."
        ),
        (
            "Qual é o gás eliminado pelo sistema respiratório humano na expiração que resulta da queima de nutrientes nas células do corpo?",
            [
                "Dióxido de carbono ($CO_2$).",
                "Gás oxigênio puro ($O_2$).",
                "Gás metano inflamável ($CH_4$).",
                "Hélio gasoso medicinal.",
                "Ozônio protetor ($O_3$)."
            ],
            "A",
            "O dióxido de carbono ($CO_2$) é o subproduto metabólico da descarboxilação de nutrientes no interior das mitocôndrias celulares, sendo eliminado pela expiração."
        ),
        (
            "O principal músculo do corpo humano responsável pelos movimentos respiratórios, localizado entre o tórax e o abdômen, chama-se:",
            [
                "Diafragma.",
                "Bíceps braquial.",
                "Glúteo máximo.",
                "Músculo trapézio.",
                "Esfíncter anal."
            ],
            "A",
            "A contração e descida do diafragma amplia a cavidade torácica, gerando pressão negativa que aspira o ar para o interior dos pulmões durante a inspiração."
        ),
        (
            "Na respiração celular aeróbia, o que acontece com a molécula de glicose ($C_6H_{12}O_6$) que absorvemos da comida quando ela reage com o oxigênio ($O_2$)?",
            [
                "Ela é degradada em dióxido de carbono e água, liberando energia útil armazenada na forma de ATP.",
                "Ela se transforma em pedras de calcário sólido nos ossos da perna.",
                "Ela evapora pelos olhos na forma de lágrimas doces sem gerar energia.",
                "Ela congela o sangue da pessoa para mantê-lo gelado durante o verão.",
                "A glicose se transforma em óleo diesel que alimenta os pulmões humanos."
            ],
            "A",
            "A quebra completa da glicose por combustão oxidativa ($C_6H_{12}O_6 + 6O_2 \to 6CO_2 + 6H_2O + \text{energia}$) gera cerca de 30 a 32 moléculas de ATP por molécula consumida."
        ),
        (
            "Por que sentimos fraqueza, tontura e cansaço extremo quando passamos muitas horas sem comer nada e em seguida fazemos uma corrida esportiva?",
            [
                "Porque as células musculares e neurônios ficam desprovidos de glicose suficiente para realizar a respiração celular e produzir energia.",
                "Porque o estômago bebe todo o sangue do corpo quando não recebe comida.",
                "Porque os pulmões param de funcionar quando a pessoa está em jejum.",
                "Porque o coração vira de cabeça para baixo dentro do peito sem comida.",
                "Porque o oxigênio do ar se transforma em veneno quando a barriga está vazia."
            ],
            "A",
            "Sem substrato glicídico absorvido pelo sistema digestório, a taxa de respiração celular mitocondrial cai, gerando déficit agudo de ATP para o trabalho muscular e cerebral."
        )
    ]
    
    # 20 Questões Intermediárias (q21-q40)
    intermediarias = [
        (
            "Durante um almoço de domingo, uma pessoa riu enquanto mastigava um pedaço grande de carne e engasgou violentamente, ficando subitamente sem conseguir falar, tossir ou respirar, levando as mãos ao pescoço (sinal universal de asfixia). Qual socorro imediato de primeiros socorros deve ser aplicado para desobstruir a via aérea?",
            [
                "A Manobra de Heimlich (compressões abdominais vigorosas para dentro e para cima abaixo da caixa torácica para forçar a saída do ar residual dos pulmões).",
                "Oferecer três copos de água gelada para a pessoa engolir de uma vez só.",
                "Bater palmas perto do ouvido da pessoa para assustá-la com barulho.",
                "Colocar a pessoa deitada de cabeça para baixo e puxar seus pés com força.",
                "Dar tapas leves no rosto da vítima e esperar cinco minutos em silêncio."
            ],
            "A",
            "A Manobra de Heimlich comprime o ar residual dos pulmões, criando um pulso de pressão pneumática positiva que ejeta o corpo estranho preso sobre a glote e laringe."
        ),
        (
            "Em um teste demonstrativo clássico em sala de aula, um aluno sopra repetidamente através de um canudinho dentro de um frasco contendo 'água de cal' (solução aquosa límpida e incolor de hidróxido de cálcio). Após um minuto de borbulhamento, o líquido límpido torna-se completamente esbranquiçado e leitoso. O que essa reação química prova sobre o ar que sai dos nossos pulmões?",
            [
                "Comprova que o ar exalado contém alta concentração de dióxido de carbono ($CO_2$), que reage com a cal formando carbonato de cálcio branco insolúvel.",
                "Prova que o ar dos pulmões é composto inteiramente por fumaça de cigarro e fuligem.",
                "Mostra que o canudo de plástico derreteu na água fria liberando tinta branca.",
                "Evidencia que os pulmões humanos fabricam leite de vaca durante a respiração.",
                "Demonstra que o estudante estava resfriado e com infecção bacteriana aguda."
            ],
            "A",
            "O $CO_2$ exalado reage com $Ca(OH)_2$ formando precipitado de $CaCO_3$ leitoso ($CO_2 + Ca(OH)_2 \to CaCO_3\downarrow + H_2O$), comprovando que exalamos cerca de 100 vezes mais $CO_2$ do que inalamos."
        ),
        (
            "O estômago humano produz diariamente cerca de dois litros de suco gástrico extremamente ácido e corrosivo (ácido clorídrico com pH entre 1,5 e 2,0), capaz de dissolver carnes e cartilagens duras. Por qual razão o próprio estômago não é digerido e perfurado por esse ácido tão potente em condições saudáveis?",
            [
                "As células da mucosa estomacal secretam uma espessa camada de muco alcalino protetor rico em bicarbonato que reveste e isola as paredes contra o ácido e as enzimas.",
                "O estômago é feito de aço inoxidável cirúrgico que não reage com ácidos químicos.",
                "O ácido clorídrico gástrico só queima alimentos nas terças e quintas-feiras.",
                "O estômago fica vazio durante o dia inteiro para que o ácido não toque a carne humana.",
                "A comida ingerida absorve 100% do ácido antes que ele encoste na parede do órgão."
            ],
            "A",
            "A barreira mucosa gástrica é formada por muco insolúvel e secreção contínua de bicarbonato pelas células epiteliais, neutralizando íons $H^+$ e impedindo a ação proteolítica da pepsina sobre o órgão."
        ),
        (
            "Na doença celíaca, uma reação autoimune desencadeada pela ingestão de glúten (proteína presente no trigo, aveia, centeio e cevada) provoca a inflamação crônica e a destruição das vilosidades do intestino delgado. Como consequência direta dessa alteração tecidual, o paciente celíaco não tratado apresenta:",
            [
                "Redução drástica da área superficial de absorção intestinal, acarretando desnutrição progressiva, perda de peso, anemia e carência de vitaminas.",
                "Crescimento acelerado dos dentes e unhas que se tornam indestrutíveis.",
                "Digestão triplicada de alimentos que faz a pessoa engordar 50 quilos por semana.",
                "Aumento da capacidade de oxigenação pulmonar permitindo correr maratonas sem respirar.",
                "Transformação do estômago em um pulmão artificial capaz de respirar sob a água."
            ],
            "A",
            "O aplanamento das vilosidades intestinais destrói as superfícies de contato epitelial, impedindo a absorção adequada de carboidratos, ferro, cálcio e vitaminas (síndrome de má-absorção)."
        ),
        (
            "Indivíduos com intolerância à lactose sentem dores abdominais, cólicas, gases e diarreia após ingerirem leite e laticínios. Esse distúrbio digestório decorre da deficiência de qual enzima intestinal?",
            [
                "Lactase (enzima que quebra o açúcar lactose em glicose e galactose no intestino delgado).",
                "Ptialina salivar da boca.",
                "Pepsina ácida gástrica.",
                "Lipase pancreática de gorduras.",
                "Insulina hormonal do sangue."
            ],
            "A",
            "Sem a enzima lactase nas microvilosidades do intestino delgado, a lactose não é hidrolisada nem absorvida, seguindo para o intestino grosso onde é fermentada por bactérias, gerando gases e efeito osmótico."
        ),
        (
            "O monóxido de carbono ($CO$) é um gás invisível, inodoro e extremamente venenoso liberado pelo escapamento de automóveis em locais fechados e por aquecedores a gás com defeito. A letalidade do monóxido de carbono no organismo humano deve-se ao fato de que ele:",
            [
                "Liga-se aos átomos de ferro da hemoglobina com afinidade mais de 200 vezes maior do que o oxigênio, impedindo o transporte de $O_2$ para as células e causando morte rápida por asfixia celular.",
                "Entra no estômago e quebra as paredes musculares através de explosão mecânica.",
                "Transforma a água do sangue em vinagre ácido em menos de dez segundos.",
                "Faz o coração parar de bater por emitir ondas de rádio audíveis.",
                "Congela a traqueia humana transformando a garganta em uma pedra de gelo seco."
            ],
            "A",
            "O monóxido de carbono forma carboxiemoglobina estável e irreversível, bloqueando os sítios de ligação do oxigênio e asfixiando os tecidos corporais mesmo com pulmões ventilando normalmente."
        ),
        (
            "Durante a prática de uma corrida intensa de atletismo, um estudante percebe que sua respiração acelera (hiperpneia) e os batimentos cardíacos disparam simultaneamente. Essa resposta sincronizada dos sistemas respiratório e circulatório é controlada pelo cérebro para:",
            [
                "Aumentar o aporte de oxigênio e nutrientes para as fibras musculares e acelerar a eliminação do dióxido de carbono metabólico em excesso gerado pela respiração celular.",
                "Permitir que o estudante voe sobre a pista de corrida através de propulsão a ar.",
                "Fazer com que o ácido clorídrico do estômago saia pela boca durante a corrida.",
                "Evitar que o aluno transpire suor para economizar água no corpo.",
                "A resposta cardíaca e respiratória não tem relação com o exercício, sendo uma falha mecânica."
            ],
            "A",
            "O aumento da atividade muscular consome oxigênio e glicose em taxas até vinte vezes maiores e produz acúmulo de $CO_2$; os quimiorreceptores do bulbo aceleram a ventilação e o débito cardíaco para manter a homeostase."
        ),
        (
            "A microbiota intestinal humana (composta por trilhões de bactérias comensais benéficas que habitam o cólon do intestino grosso) estabelece uma relação de mutualismo vital com o organismo. Entre os benefícios fornecidos pela microbiota para a nutrição e saúde humana, destacam-se:",
            [
                "A síntese de vitaminas essenciais (como a vitamina K, fundamental para a coagulação do sangue, e vitaminas do complexo B) e a fermentação de fibras vegetais insolúveis.",
                "A fabricação de oxigênio gasoso que substitui a necessidade dos pulmões.",
                "A transformação de água sanitária em refrigerante dentro do abdômen.",
                "A destruição total de todos os glóbulos brancos do sistema imunológico da pessoa.",
                "A produção de açúcar cristal que substitui a alimentação nas crianças."
            ],
            "A",
            "A microbiota saudável fermenta polissacarídeos não digeríveis, produz ácidos graxos de cadeia curta anti-inflamatórios, sintetiza vitaminas do complexo B e vitamina K e compete contra patógenos."
        ),
        (
            "Em dias secos e com temperaturas muito baixas no inverno, respirar continuamente pela boca em vez de pelo nariz costuma provocar ardência e inflamação na garganta (faringite e laringite). Isso ocorre porque:",
            [
                "A boca não possui o epitélio especializado com cílios, muco e vasos de aquecimento das fossas nasais, permitindo que ar frio, seco e carregado de impurezas atinja diretamente a faringe.",
                "A boca produz venenos ácidos que queimam a garganta quando abrimos os lábios no frio.",
                "O ar gelado da boca quebra as pregas vocais transformando-as em pó de osso.",
                "As bactérias do inverno comem os dentes da pessoa que respira pela boca em dois dias.",
                "A boca não possui entrada de ar, sendo a respiração bucal uma ilusão óptica."
            ],
            "A",
            "Respirar pela boca suprime a barreira do ar condicionado nasal, ressecando a mucosa faríngea desidratada e expondo o trato respiratório superior a choques térmicos e infecções oportunistas."
        ),
        (
            "Um médico cirurgião realizou a retirada da vesícula biliar (colecistectomia) de uma paciente que apresentava cálculos biliares dolorosos. Após a cirurgia, a paciente recebeu alta com a recomendação dietética de evitar refeições ricas em gorduras fritas. Essa recomendação é necessária porque:",
            [
                "Sem a vesícula para armazenar e concentrar a bile, o fígado passa a gotejar bile diluída diretamente no intestino, tornando a digestão de grandes cargas de lipídios mais lenta e incompleta.",
                "A paciente não produz mais bile em nenhum órgão do corpo para o resto da vida.",
                "A gordura ingerida se transforma em pedras de ferro dentro dos pulmões operados.",
                "A vesícula biliar era o único órgão que absorvia água potável no organismo humano.",
                "A paciente perdeu o estômago durante a cirurgia de retirada da vesícula."
            ],
            "A",
            "O fígado continua sintetizando bile normalmente, mas sem o reservatório concentrador da vesícula para descargas em bolus após refeições gordurosas, grandes cargas de lipídios causam má digestão e diarreia esteatorreica."
        ),
        (
            "Em uma pessoa saudável em repouso absoluto, os pulmões realizam em média de 12 a 16 incursões respiratórias por minuto (frequência respiratória basal). O estímulo fisiológico primário que comanda o centro respiratório no bulbo encefálico a disparar o reflexo involuntário de respirar é o:",
            [
                "Aumento da concentração de dióxido de carbono ($CO_2$) e a consequente acidificação do sangue arterial (queda de pH detectada por quimiorreceptores).",
                "Fato de a pessoa lembrar que precisa respirar para não morrer.",
                "Aumento da quantidade de glicose no sangue após a refeição do almoço.",
                "Movimento dos pés durante a caminhada na rua.",
                "Contato da pele com a luz solar da janela do quarto."
            ],
            "A",
            "O controle químico involuntário da respiração depende primariamente da pressão parcial de $CO_2$ ($P_{CO_2}$) e do pH do líquor e do sangue; a elevação de $H^+$ estimula o bulbo a aumentar a frequência ventilatória."
        ),
        (
            "A absorção da vitamina B12 (cobalamina), indispensável para a maturação dos glóbulos vermelhos no sangue e para a integridade do sistema nervoso, exige uma glicoproteína especial produzida pelas células do estômago chamada:",
            [
                "Fator intrínseco gástrico.",
                "Bile alcalina hepática.",
                "Amilase salivar neutra.",
                "Insulina endócrina pancreática.",
                "Ácido sulfúrico diluído."
            ],
            "A",
            "O fator intrínseco liga-se à vitamina B12 no estômago, protegendo-a da degradação ácida e viabilizando sua absorção por endocitose específica nos enterócitos do íleo terminal."
        ),
        (
            "Durante um mergulho recreativo em apneia (prender a respiração embaixo d'água sem cilindro de ar), a vontade incontrolável e desesperadora de subir à superfície para respirar é provocada fundamentalmente:",
            [
                "Pelo acúmulo progressivo de dióxido de carbono ($CO_2$) no sangue, que acidifica o pH e dispara alarmes neurais violentos no centro respiratório bulbar.",
                "Pela falta absoluta de oxigênio que zera em menos de três segundos no corpo.",
                "Pela água fria da piscina que aperta as costelas da pessoa por gravidade.",
                "Pelo fato de os pulmões encherem-se de terra e areia dentro da água doce.",
                "Por ímãs magnéticos da água que puxam o corpo do nadador para o fundo."
            ],
            "A",
            "O chamado 'ponto de quebra' da apneia é deflagrado pela hipercapnia (aumento de $P_{CO_2}$ acima de 50 mmHg), que estimula quimiorreceptores centrais com força irresistível antes mesmo da hipóxia crítica."
        ),
        (
            "Em pessoas que fumam cigarros tradicionais há muitos anos, as substâncias químicas da fumaça paralisam e destroem os cílios microscópicos que revestem a traqueia e os brônquios (escada mucociliar). Como consequência clínica direta dessa lesão celular, o fumante apresenta:",
            [
                "Tosse crônica constante com catarro acumulado e alta vulnerabilidade a pneumonias e bronquites bacterianas recorrentes.",
                "Capacidade pulmonar triplicada que permite mergulhar por uma hora sem respirar.",
                "Imunidade completa contra qualquer tipo de vírus ou bactéria do ar.",
                "Transformação dos pulmões em esponjas limpas que não acumulam poeira.",
                "Desaparecimento total da necessidade de aspirar oxigênio pelo nariz."
            ],
            "A",
            "Sem o batimento ciliar sincronizado para varrer o muco contaminado em direção à faringe, as secreções estagnam nas vias aéreas inferiores, exigindo tosse forçada e favorecendo infecções pulmonares graves."
        ),
        (
            "Na digestão humana, o fígado atua como uma gigantesca usina bioquímica central de processamento de nutrientes. Todos os monossacarídeos (glicose, frutose) e aminoácidos absorvidos nas paredes do intestino delgado não caem na circulação geral do coração imediatamente: eles viajam diretamente para o fígado através da:",
            [
                "Veia porta-hepática (circulação porta).",
                "Artéria aorta ascendente.",
                "Veia cava inferior pulmonar.",
                "Artéria carótida cerebral.",
                "Rede de vasos linfáticos quilíferos."
            ],
            "A",
            "O sistema porta-hepático canaliza o sangue rico em nutrientes recém-absorvidos no intestino direto aos sinusoides hepáticos para filtragem, detoxificação e armazenamento de glicogênio antes da distribuição sistêmica."
        ),
        (
            "Por qual motivo os bebês recém-nascidos prematuros extremos (nascidos antes de 34 semanas de gestação) frequentemente apresentam a Síndrome do Desconforto Respiratório do Recém-Nascido (doença da membrana hialina)?",
            [
                "Porque seus pulmões ainda não sintetizaram quantidade suficiente de surfactante pulmonar, uma substância lipoproteica que reduz a tensão superficial e impede o colapso dos alvéolos ao expirar.",
                "Porque os bebês prematuros nascem com três pulmões gigantes que não cabem no peito.",
                "Porque o oxigênio atmosférico é tóxico para crianças recém-nascidas da espécie humana.",
                "Porque a traqueia do prematuro é feita de borracha mole que derrete ao primeiro sopro.",
                "Porque as mães esquecem de ensinar o bebê a respirar antes do parto hospitalar."
            ],
            "A",
            "O surfactante pulmonar sintetizado pelos pneumócitos tipo II quebra a tensão superficial da fina película aquosa alveolar; sem ele, a força de Laplace colaba os alvéolos na expiração, causando asfixia e colapso respiratório."
        ),
        (
            "Em uma pessoa que faz uso crônico de medicamentos antiácidos potentes inibidores da bomba de prótons (como o omeprazol) sem acompanhamento médico, a redução drástica e prolongada da acidez do estômago pode favorecer:",
            [
                "A proliferação de bactérias patogênicas que antes eram esterilizadas pelo pH ácido do suco gástrico e dificuldades na absorção de ferro e vitamina B12.",
                "A cura de todas as doenças infecciosas do corpo humano em menos de uma semana.",
                "A transformação da saliva em um líquido inflamável que destrói os dentes.",
                "O aumento da acidez do sangue a níveis letais com queima do coração.",
                "O surgimento de escamas de peixe nas paredes externas do abdômen."
            ],
            "A",
            "O pH fortemente ácido gástrico ($HCl$) é uma barreira imunológica inata primária contra patógenos orais e é indispensável para clivar nutrientes como a cobalamina de proteínas e solubilizar o ferro dietético."
        ),
        (
            "Em situações de engasgo parcial em crianças conscientes que estão tossindo vigorosamente após engolirem uma pequena semente ou moeda, a recomendação pediátrica correta de primeiros socorros é:",
            [
                "Incentivar a criança a continuar tossindo com força e não bater nas costas nem tentar colocar o dedo às cegas na boca, monitorando a respiração.",
                "Colocar o dedo indicador até o fundo da garganta da criança mesmo sem enxergar o objeto.",
                "Virar a criança de cabeça para baixo e sacudi-la pelos tornozelos com violência.",
                "Obrigar a criança a engolir um pedaço de pão seco com casca dura.",
                "Dar um copo de leite fervente com canela para dissolver o metal da moeda."
            ],
            "A",
            "Se há tosse efetiva, o fluxo expiratório espontâneo da tosse é a força mais segura para desobstrução; intervenções intempestivas às cegas podem empurrar o corpo estranho para uma obstrução total da via aérea."
        ),
        (
            "A anemia ferropriva (causada pela carência de ferro no organismo) provoca fadiga crônica, palidez na pele e falta de ar aos mínimos esforços físicos. Sob a ótica da integração entre nutrição e respiração celular, qual é a explicação biológica para esses sintomas clínicos?",
            [
                "A carência de ferro reduz a síntese de hemoglobina nas hemácias, diminuindo a capacidade do sangue de transportar oxigênio dos pulmões para as mitocôndrias celulares dos tecidos.",
                "O ferro ausente faz os pulmões secarem e pararem de se expandir na caixa torácica.",
                "A falta de ferro faz o estômago parar de produzir ácido clorídrico para sempre.",
                "As células do corpo passam a queimar os ossos para fabricar oxigênio atômico.",
                "A anemia é uma doença que afeta apenas a mente da pessoa sem qualquer base física."
            ],
            "A",
            "Sem ferro como cofator prostético da hemoglobina, a capacidade de carreamento de $O_2$ desaba; sem oxigênio tecidual suficiente, a fosforilação oxidativa mitocondrial opera em déficit, gerando fadiga muscular e cansaço."
        ),
        (
            "Em viagens para cidades de altitude muito elevada (como La Paz, na Bolívia, a 3.600 metros acima do nível do mar), turistas sentem falta de ar, taquicardia e dores de cabeça nas primeiras 48 horas (o chamado 'mal da montanha' ou soroche). A causa física primária desse desconforto respiratório é:",
            [
                "A redução da pressão atmosférica total em altitudes elevadas, que diminui a pressão parcial do oxigênio ($P_{O_2}$), dificultando a difusão passiva do gás através da membrana alveolar para o sangue.",
                "O fato de o ar de montanhas altas ser composto inteiramente por fumaça vulcânica sem oxigênio.",
                "A gravidade da Terra que atua com o dobro de força puxando o ar para o chão da montanha.",
                "A ausência total de árvores no continente sul-americano que zera o oxigênio do céu.",
                "A diminuição da porcentagem de oxigênio no ar de 21% para zero porcento a 3.000 metros."
            ],
            "A",
            "A fração de oxigênio no ar atmosférico permanece em 21% em qualquer altitude; porém, com a queda da pressão barométrica na altitude, a pressão parcial do $O_2$ cai drasticamente, reduzindo o gradiente de difusão de Fick na hematose."
        )
    ]
    
    # 20 Questões Difíceis (q41-q60)
    dificeis = [
        (
            "A bioenergética humana fundamenta-se na oxidação biológica completa da molécula de glicose ($C_6H_{12}O_6$) absorvida no intestino delgado, utilizando o oxigênio ($O_2$) captado pelos pulmões na hematose. Essa via metabólica universal desdobra-se em três etapas bioquímicas coordenadas: Glicólise citoplasmática, Ciclo de Krebs na matriz mitocondrial e Fosforilação Oxidativa na membrana mitocondrial interna. Sob a ótica do balanço metabólico, qual é o papel exato do oxigênio e qual é a origem molecular do dióxido de carbono ($CO_2$) exalado pelos pulmões?",
            [
                "O $O_2$ atua como o aceptor final de elétrons e prótons na cadeia respiratória mitocondrial transformando-se em água ($H_2O$), enquanto os átomos de carbono do $CO_2$ expirado originam-se da descarboxilação sucessiva do piruvato e dos intermediários orgânicos no Ciclo de Krebs.",
                "O oxigênio inalado reage diretamente com o sangue no pulmão transformando-se instantaneamente em dióxido de carbono na traqueia.",
                "O $CO_2$ exalado é o ar atmosférico que entrou no nariz e não conseguiu entrar no coração por ser muito pesado.",
                "O oxigênio serve apenas para refrigerar as células e sai inalterado na urina misturado com a glicose.",
                "A molécula de glicose é queimada diretamente com fogo celular na cavidade bucal durante a mastigação."
            ],
            "A",
            "Mapeamento do substrato carbonoso e descarboxilação oxidativa: As seis moléculas de $CO_2$ geradas por glicose oxidada não se originam do oxigênio molecular inalado. Dois carbonos são liberados na conversão de piruvato em Acetil-CoA e quatro são descarboxilados nas etapas isocitrato e alfa-cetoglutarato do Ciclo de Krebs na matriz mitocondrial.",
            "Fosforilação oxidativa e redução do aceptor final: Os elétrons de alta energia transportados por $NADH$ e $FADH_2$ alimentam os complexos transmembranares I a IV na crista mitocondrial, criando um gradiente quimiosmótico de prótons ($H^+$) que move a ATP-sintase. No complexo IV (Citocromo c oxidase), o oxigênio molecular ($O_2$) recebe quatro elétrons e quatro prótons, reduzindo-se estequiometricamente a duas moléculas de água pura metabólica ($O_2 + 4e^- + 4H^+ \to 2H_2O$)."
        ),
        (
            "A troca gasosa nos mais de 300 milhões de alvéolos pulmonares (hematose alveolar) é descrita fisicamente pela Lei de Difusão de Fick ($V_{\text{gás}} = \frac{A \cdot D \cdot \Delta P}{T}$), onde a taxa de transferência gasosa é diretamente proporcional à área de superfície ($A$), ao coeficiente de difusão ($D$) e ao gradiente de pressão parcial ($\Delta P$), e inversamente proporcional à espessura da barreira ($T$). Em um paciente tabagista crônico com Enfisema Pulmonar severo, ocorre a destruição inflamatória irreversível dos septos interalveolares com coalescência de alvéolos em grandes bolsas enfisematosas. Explique as consequências biofísicas dessa patologia sobre a hematose.",
            [
                "A destruição dos septos alveolares reduz drasticamente a área total de troca gasosa ($A$), diminuindo a taxa de difusão de oxigênio para o sangue e provocando hipoxemia crônica severa mesmo com ventilação pulmonar máxima.",
                "O enfisema aumenta a área dos pulmões para mais de mil metros quadrados permitindo ao paciente correr sem respirar.",
                "A doença transforma os pulmões em órgãos musculares capazes de digerir carnes pesadas.",
                "A destruição dos alvéolos não tem nenhum efeito sobre o sangue porque o oxigênio entra pelos poros da pele.",
                "O paciente enfisematoso passa a produzir oxigênio líquido puro no interior do esôfago sem tossir."
            ],
            "A",
            "Biofísica alveolar e área de difusão de Fick: Os pulmões sadios de um adulto fornecem uma malha alvéolo-capilar espetacular estimada em cerca de 100 a 140 metros quadrados de área superficial efetiva ($A$), com barreira alvéolo-capilar ultrafina ($T < 0{,}5 \, \mu\text{m}$).",
            "Colapso funcional no enfisema: A liberação crônica de elastase por macrófagos alveolares induzida pela fumaça do tabaco degrada a matriz elástica e rompe as paredes septais. Alvéolos microscópicos fundem-se em grandes bolhas flácidas de baixa área superficial por volume. A redução brutal do parâmetro $A$ na equação de Fick colapsa a taxa de hematose, forçando o sangue a deixar os capilares pulmonares dessaturado e gerando insuficiência respiratória terminal."
        ),
        (
            "Em cirurgias bariátricas para tratamento de obesidade mórbida com técnica de 'Bypass Gástrico em Y de Roux', o estômago do paciente é reduzido cirurgicamente a uma pequena bolsa de cerca de 30 mL e o trânsito alimentar é desviado cirurgicamente, conectando essa bolsa gástrica diretamente ao jejuno intermediário e 'pulando' o duodeno e os primeiros centímetros de jejuno. Sob a fisiologia da nutrição, quais são os desafios de absorção de micronutrientes que exigem suplementação medicamentosa vitalícia nesses pacientes?",
            [
                "Como o duodeno e o jejuno proximal são os sítios primordiais de absorção ativa de ferro, cálcio, ácido fólico e vitaminas lipossolúveis, e a redução drástica do estômago limita a produção de ácido clorídrico e fator intrínseco (essencial para absorção de vitamina B12), o paciente desenvolverá anemias severas e osteoporose se não receber reposição contínua.",
                "O paciente bariátrico para de absorver água doce tornando-se uma pessoa desidratada imune a refrigerantes.",
                "A cirurgia em Y de Roux faz o alimento ser absorvido diretamente pelos pulmões através de respiração celular.",
                "O paciente deixa de precisar de qualquer forma de vitamina ou mineral porque a gordura corporal os produz de graça.",
                "A técnica bariátrica é proibida pela medicina porque transforma o intestino em um tubo impermeável de chumbo."
            ],
            "A",
            "Mapeamento funcional do duodeno e jejuno proximal: O duodeno é o segmento especializado onde convergem as secreções biliares e pancreáticas e onde transportadores de membrana apical específicos realizam a captação ativa de ferro ferroso ($Fe^{2+}$), cálcio iônico e folatos.",
            "Síndrome disabsortiva e deficiências em cadeia: Ao desviar o trânsito alimentar do duodeno (alça exclusa) e reduzir a câmara gástrica a uma bolsa quase anácida, a quebra de micronutrientes complexados aos alimentos é prejudicada. Sem $HCl$ e fator intrínseco, a vitamina B12 não forma o complexo de absorção ileal, deflagrando anemia megaloblástica e degeneração neurossensorial. A carência de ferro desencadeia anemia ferropriva refratária, e a má absorção de cálcio e vitamina D desmineraliza a matriz óssea, exigindo esquemas diários e permanentes de suplementação enteral ou parenteral de alta biodisponibilidade."
        ),
        (
            "A regulação fina da ventilação pulmonar no sistema nervoso central depende dos centros respiratórios localizados no bulbo encefálico e na ponte. Em situações clínicas de hiperventilação voluntária forçada (respirar muito rápido e fundo repetidamente em repouso por três minutos), um indivíduo pode sofrer tontura, formigamento nas extremidades e até desmaio transitório (síncope). Qual é a cadeia de eventos neurofisiológicos e ácido-base que explica essa reação?",
            [
                "A hiperventilação exala dióxido de carbono em excesso (hipocapnia), provocando elevação do pH sanguíneo (alcalose respiratória); essa alteração bioquímica induz intensa vasoconstrição das artérias cerebrais, reduzindo drasticamente o fluxo sanguíneo e a oxigenação do encéfalo até a perda de consciência.",
                "A respiração rápida queima todo o oxigênio do cérebro fazendo o sangue ferver na cabeça.",
                "O ar que entra em excesso empurra os olhos para fora da face desligando os nervos visuais.",
                "A hiperventilação transforma o sangue em gelo cristalino que congela os neurônios em segundos.",
                "O cérebro desmaia porque os pulmões explodem internamente quando respiramos com vigor."
            ],
            "A",
            "Dinâmica do equilíbrio ácido-base do dióxido de carbono: O $CO_2$ reage reversivelmente com a água sob catálise da anidrase carbônica nos capilares: $CO_2 + H_2O \rightleftharpoons H_2CO_3 \rightleftharpoons H^+ + HCO_3^-$. Ao hiperventilar, o indivíduo 'lava' o $CO_2$ alveolar, derrubando a $P_{CO_2}$ arterial de 40 para menos de 25 mmHg e deslocando o equilíbrio para a esquerda, consumindo prótons $H^+$ e elevando o pH sanguíneo acima de 7,55 (alcalose respiratória aguda).",
            "Vasorreatividade cerebral e redução do fluxo sanguíneo encefálico: As arteríolas cerebrais são extremamente sensíveis à concentração de $H^+$ perivascular. A queda na acidez e a hipocapnia desencadeiam potente contração da musculatura lisa vascular cerebral (vasoconstrição reflexa), reduzindo a perfusão sanguínea cerebral global em até 40% a 50%, provocando isquemia tecidual temporária, parestesias periféricas por hipocalcemia ionizada e desmaio neurológico."
        ),
        (
            "A Fibrose Cística (mucoviscidose) é uma doença genética autossômica recessiva causada por mutações no gene regulador da condutância transmembrana (CFTR), que codifica um canal de transporte de íons cloreto nas células epiteliais exócrinas. Os pacientes acometidos apresentam manifestações clínicas graves simultaneamente nos sistemas digestório e respiratório. Explique a fisiopatologia integrada que conecta ambos os sistemas nessa síndrome genética.",
            [
                "A falha no canal de cloreto desidrata as secreções mucosas corporais, tornando o muco pulmonar extremamente espesso e viscoso (o que bloqueia a escada mucociliar e deflagra infecções bacterianas crônicas) e obstruindo os ductos pancreáticos com tampões mucosos, impedindo a chegada de enzimas digestivas ao duodeno e causando grave desnutrição por má absorção.",
                "A mutação genética faz com que os pacientes nasçam sem nenhum órgão interno no abdômen.",
                "A doença transforma o suco pancreático em veneno que destrói as costelas e os dentes da criança.",
                "O muco pulmonar resseca porque as mitocôndrias param de queimar oxigênio nos pulmões.",
                "A fibrose cística é provocada exclusivamente por bactérias que comem as paredes do estômago."
            ],
            "A",
            "Defeito biofísico de hidratação epitelial pelo canal CFTR: A proteína CFTR atua bombeando cloreto ($Cl^-$) para o lúmen epitelial, arrastando sódio ($Na^+$) e água osmoticamente para manter a fluidez do muco protetor que reveste os tratos respiratório, gastrointestinal e reprodutor.",
            "Manifestações sistêmicas coordenadas no pulmão e pâncreas: No sistema respiratório, a ausência de transporte osmótico de água gera um muco hiperviscoso e desidratado que imobiliza os cílios da árvore brônquica. Bactérias oportunistas virulentas (*Pseudomonas aeruginosa*) colonizam o biofilme estagnado, provocando bronquiectasias e destruição progressiva do parênquima pulmonar. No sistema digestório, os tampões de muco estéril entopem os ductos pancreáticos microscópicos; as enzimas proteolíticas e lipases ficam retidas, digerem o próprio tecido pancreático (fibrose com insuficiência pancreática exócrina) e não chegam ao duodeno, impedindo a digestão de gorduras e proteínas e provocando diarreia esteatorreica e desnutrição grave."
        ),
        (
            "Em situações extremas de privação calórica total prolongada (inanição e jejum involuntário por mais de 72 horas), o organismo esgota completamente suas reservas hepáticas e musculares de glicogênio em menos de 24 horas. Para manter a sobrevida dos órgãos nobres (especialmente o cérebro, que consome em repouso cerca de 20% de toda a glicose e oxigênio do corpo), quais adaptações metabólicas integradas são orquestradas entre o tecido adiposo, o fígado e a respiração celular mitocondrial?",
            [
                "O tecido adiposo realiza lipólise intensa liberando ácidos graxos livres e glicerol; o fígado converte o glicerol em glicose por gliconeogênese e oxida os ácidos graxos gerando corpos cetônicos (acetoacetato e beta-hidroxibutirato), que atravessam a barreira hematoencefálica e alimentam o cérebro na respiração celular mitocondrial.",
                "O cérebro passa a consumir terra e pedras através de respiração bucal sem precisar de nutrientes químicos.",
                "O corpo humano para de respirar oxigênio e passa a viver exclusivamente de luz solar por fotossíntese.",
                "As células do coração quebram os ossos da bacia transformando o cálcio em glicose de mesa.",
                "Em jejum prolongado o sangue se transforma em vinagre e anula qualquer necessidade de ATP mitocondrial."
            ],
            "A",
            "Esgotamento do glicogênio e ativação da gliconeogênese: O glicogênio hepático (~100 g) esgota-se rapidamente nas primeiras 18 a 24 horas de jejum. Para manter a glicemia plasmática e fornecer substrato a tecidos glicodependentes obrigatórios (como as hemácias, que não possuem mitocôndrias), o fígado mobiliza precursores não glicídicos (glicerol do tecido adiposo, lactato muscular e aminoácidos proteolíticos musculares como alanina) através da via da gliconeogênese.",
            "Cetogênese hepática e nutrição energética cerebral de emergência: Com a queda contínua da insulina e ascensão do glucagon e cortisol, a quebra maciça de triglicerídeos nos adipócitos inunda o fígado de ácidos graxos livres. A oxidação mitocondrial massiva gera excesso de Acetil-CoA que ultrapassa a capacidade de escoamento do Ciclo de Krebs, sendo canalizado para a síntese hepática de corpos cetônicos (acetoacetato e $\beta$-hidroxibutirato). Os corpos cetônicos solúveis são exportados para a corrente sanguínea, transpõem a barreira hematoencefálica e são convertidos novamente em Acetil-CoA nos neurônios, sustentando até 70% da respiração celular cerebral e poupando o catabolismo muscular letal."
        ),
        (
            "A circulação portal-hepática constitui um arranjo microvascular vascular ímpar no organismo humano, intercalando dois leitos capilares consecutivos em série: o leito capilar absorvente das vilosidades intestinais e os sinusoides capilares especializados do parênquima hepático. Qual é o fundamento fisiológico e toxicológico dessa arquitetura cardiovascular conectar diretamente o sistema digestório ao fígado antes de qualquer entrega de sangue ao coração?",
            [
                "Permitir que o parênquima hepático funcione como um gigantesco laboratório de triagem metabólica e desintoxicação biológica imediata, processando os nutrientes recém-absorvidos, estocando glicogênio e neutralizando toxinas, xenobióticos e medicamentos antes de atingirem a circulação sistêmica e os tecidos nobres.",
                "O sangue viaja para o fígado apenas para que as bactérias intestinais possam ser queimadas pelo calor do coração.",
                "A veia porta existe exclusivamente para resfriar os rins com água gelada vinda da digestão alimentar.",
                "O fígado atua sugando todo o oxigênio do sangue do intestino para que o coração trabalhe sem ar.",
                "Esse arranjo microvascular é um erro congênito que não tem nenhuma função biológica real no corpo humano."
            ],
            "A",
            "Efeito de primeira passagem hepática e segurança farmacotoxicológica: Tudo o que é absorvido pelas paredes intestinais (nutrientes, aditivos alimentares, princípios ativos de remédios e toxinas microbianas) ingressa no sistema de vênulas mesentéricas convergindo na veia porta-hepática. Os hepatócitos expressam baterias extraordinárias de enzimas do citocromo P450 que metabolizam compostos apolares potencialmente tóxicos por reações de fase I e conjugação de fase II, tornando-os hidrossolúveis para excreção biliar ou renal antes que atinjam a vasculatura encefálica.",
            "Tamponamento glicêmico e anabolismo de nutrientes: Se a glicose absorvida após uma refeição pesada de carboidratos caísse diretamente na circulação arterial sistêmica, o organismo sofreria picos de hiperglicemia osmótica fulminantes. Nos sinusoides hepáticos, sob estímulo da insulina, o fígado capta até 60% da carga de glicose alimentar de uma só vez, convertendo-a em glicogênio hepático e triglicerídeos de reserva, estabilizando a glicemia e sintetizando albumina e proteínas plasmáticas essenciais."
        ),
        (
            "Em pacientes com Doença do Refluxo Gastroesofágico crônica grave e não tratada (DRGE), o refluxo repetido de ácido clorídrico ($HCl$) e pepsina estomacal para o terço inferior do esôfago induz uma transformação celular patológica adaptativa denominada 'Esôfago de Barrett'. Sob a patologia celular e a histologia digestória, explique o mecanismo e o risco clínico dessa alteração epitelial.",
            [
                "A agressão ácida constante destrói o epitélio estratificado pavimentoso original do esôfago, induzindo metaplasia celular para um epitélio colunar simples com células caliciformes semelhante ao do intestino; essa metaplasia é uma lesão pré-maligna que eleva expressivamente o risco de desenvolvimento de adenocarcinoma esofágico.",
                "O refluxo ácido faz com que o esôfago se transforme em um pulmão de metal imune a queimaduras.",
                "O esôfago de Barrett é uma alteração benéfica que permite engolir pedaços de vidro sem dor.",
                "A agressão ácida transforma o esôfago em osso calcificado curando azias para sempre.",
                "A patologia ocorre porque a pessoa comeu comida gelada demais durante tempestades noturnas."
            ],
            "A",
            "Metaplasia celular e resposta ao estresse inflamatório crônico: O esôfago normal é revestido por um epitélio estratificado pavimentoso não queratinizado, projetado para suportar o atrito mecânico da passagem de alimentos sólidos, mas altamente sensível à digestão por ácido e pepsina. Quando o esfíncter esofágico inferior (EEI/cárdia) torna-se hipotônico ou incompetente (frequentemente associado a hérnia de hiato), o refluxo ácido persistente gera esofagite erosiva crônica.",
            "Instabilidade genômica e progressão neoplásica: Como mecanismo adaptativo de defesa celular contra o pH ácido extremo, as células-tronco basais do esôfago diferenciam-se em um epitélio glandular colunar com células caliciformes produtoras de muco (metaplasia intestinal especializada), comumente denominado Esôfago de Barrett. Contudo, esse epitélio ectópico sofre estresse replicativo intenso sob o meio inflamatório, acumulando mutações em genes supressores de tumor (como o p53) que podem progredir por displasia de baixo e alto grau até o adenocarcinoma invasor de esôfago, exigindo vigilância endoscópica periódica com biópsias."
        ),
        (
            "Durante a resposta fisiológica ao estresse agudo e ameaça de sobrevivência (a clássica reação de 'Luta ou Fuga' ativada pela descarga maciça de adrenalina e noradrenalina pelo sistema nervoso autônomo simpático), como os sistemas digestório e respiratório são reciprocamente regulados em termos de perfusão vascular e atividade funcional?",
            [
                "O sistema respiratório é estimulado com dilatação bronquilar e aumento da frequência ventilatória para maximizar a captação de oxigênio, enquanto o sistema digestório é inibido, sofrendo potente vasoconstrição esplâncnica e paralisia do peristaltismo para desviar fluxo sanguíneo prioritário para os músculos esqueléticos e coração.",
                "O sistema digestório acelera a digestão ao máximo forçando a pessoa a fazer refeições pesadas durante a fuga.",
                "O sistema respiratório paralisa completamente os pulmões para economizar ar no interior do peito.",
                "Ambos os sistemas entram em hibernação profunda e a pessoa cai em sono cataléptico no chão.",
                "A adrenalina destrói a traqueia e o estômago transformando todos os órgãos internos em glicose pura."
            ],
            "A",
            "Resposta adrenérgica nos receptores beta-2 adrenérgicos das vias aéreas: A estimulação simpática aciona receptores $\beta_2$ na musculatura lisa dos brônquios e bronquíolos, promovendo vigorosa broncodilatação que reduz drasticamente a resistência das vias aéreas ao fluxo de ar. A frequência respiratória e a profundidade ventilatória são elevadas pelo estímulo central no bulbo, maximizando a hematose alveolar para oxigenar o sangue que suprirá o esforço neuromuscular extremo.",
            "Vasoconstrição esplâncnica e supressão da motilidade nos receptores alfa-1: Sob ação da adrenalina em receptores $\alpha_1$, os leitos vasculares que irrigam o estômago, pâncreas e intestinos sofrem contração estrita, desviando até 80% do fluxo sanguíneo visceral (débito esplâncnico) em direção aos leitos capilares dos músculos esqueléticos esqueléticos ativos e coronárias cardíacas. Concomitantemente, os esfíncteres digestórios se contraem e o peristaltismo cessa momentaneamente, demonstrando o perfeito redirecionamento energético para garantir a sobrevivência imediata do organismo."
        ),
        (
            "Em pacientes com Doença Pulmonar Obstrutiva Crônica (DPOC) terminal que retêm dióxido de carbono no sangue continuamente há anos (hipercapnia crônica com $P_{CO_2} > 60 \text{ mmHg}$), os quimiorreceptores bulbares centrais tornam-se dessensibilizados à acidez do sangue. Nesses pacientes graves, a ventilação passa a ser comandada quase exclusivamente pelo 'Drive Hipóxico' (quimiorreceptores periféricos sensíveis à baixa de $O_2$ nos corpos carotídeos e aórticos). O que pode acontecer com a respiração desse paciente se uma equipe médica desavisada administrar oxigênio puro a 100% em alto fluxo de forma abrupta?",
            [
                "A oferta excessiva de oxigênio eleva bruscamente a $P_{O_2}$ no sangue, 'desligando' o drive hipóxico dos quimiorreceptores carotídeos; sem o estímulo para respirar, o paciente entra em hipoventilação severa ou parada respiratória por narcose de $CO_2$.",
                "O paciente recupera a capacidade de correr maratonas em menos de dez segundos com pulmões novos.",
                "O oxigênio a 100% congela o sangue nas veias carótidas quebrando o pescoço da pessoa.",
                "A hiperóxia queima as costelas da pessoa transformando o tórax em carvão mineral sólido.",
                "Nada acontece, pois o corpo humano tolera concentrações infinitas de oxigênio sem qualquer risco fisiológico."
            ],
            "A",
            "Mecanismos de adaptação neuroquímica na hipercapnia crônica: Em indivíduos saudáveis, o estímulo primário da ventilação é a acidez liquórica mediada pelo $CO_2$ nos quimiorreceptores centrais bulbares. Na DPOC crônica avançada, os rins retêm bicarbonato ($HCO_3^-$) para compensar metabolicamente a acidose respiratória, normalizando o pH do líquor. O centro respiratório bulbar 'desiste' de tentar acelerar a respiração pelo $CO_2$, e a manutenção da ventilação espontânea passa a ser controlada prioritariamente pela hipoxemia (queda de $P_{O_2}$ detectada pelos corpos carotídeos nas artérias carótidas).",
            "Apneia induzida por hiperóxia e narcose por dióxido de carbono: Quando esse paciente recebe fluxos maciços de oxigênio a 100%, a $P_{O_2}$ arterial sobe rapidamente para níveis normais ou supranormais (> 150 mmHg). Os corpos carotídeos interpretam que não há mais hipóxia e cessam os disparos aferentes ao centro respiratório do tronco encefálico. Sem o drive hipóxico e sem sensibilidade ao $CO_2$, a frequência respiratória desaba (depressão ventilatória), o $CO_2$ acumulado atinge níveis tóxicos astronômicos (> 90 mmHg), o pH desaba para acidose respiratória profunda e o paciente entra em coma e parada cardiorrespiratória se não for prontamente intubado e ventilado mecanicamente."
        ),
        (
            r"Na intoxicação exógena aguda por monóxido de carbono ($CO$), um gás asfixiante incolor e inodoro liberado na queima incompleta de combustíveis fósseis e aquecedores a gás, a afinidade do gás pela hemoglobina chega a ser cerca de 200 a 250 vezes superior à afinidade do oxigênio ($O_2$). Sob a bioquímica do transporte de gases e da respiração celular, por que a inalação de $CO$ é tão letal mesmo quando ainda existe oxigênio disponível no ar atmosférico?",
            [
                r"O $CO$ se liga irreversivelmente ao ferro da hemoglobina formando carboxiemoglobina ($COHb$), bloqueando os sítios de ligação do $O_2$ e alterando alostericamente os demais grupos heme para que não liberem o pouco oxigênio restante nos tecidos, além de inibir diretamente o complexo IV da cadeia respiratória mitocondrial.",
                "O monóxido de carbono congela instantaneamente as hemácias transformando-as em cubos de gelo na traqueia.",
                "O gás penetra nos pulmões e faz as costelas quebrarem sob pressão de sucção de água.",
                "O $CO$ não afeta o sangue, mas impede que a pessoa consiga mastigar alimentos sólidos.",
                "A molécula de monóxido de carbono queima os brônquios com ácido clorídrico concentrado."
            ],
            "A",
            r"Formação da carboxiemoglobina e desvio da curva de dissociação: O $CO$ compete pelo mesmo sítio ativo do átomo de ferro ($Fe^{2+}$) no grupo heme que se ligaria ao $O_2$. Com afinidade mais de 200 vezes maior, mesmo baixas concentrações de $CO$ no ar ocupam grande parte da hemoglobina. Além disso, a ligação do $CO$ estabiliza o estado conformacional R (relaxado) da hemoglobina, desviando a curva de dissociação oxigênio-hemoglobina para a esquerda. Isso significa que as subunidades que ainda possuem $O_2$ ligado retêm o oxigênio com tanta força que se tornam incapazes de liberá-lo nos tecidos hipóxicos periféricos.",
            r"Inibição enzimática mitocondrial e colapso bioenergético: Além do bloqueio hematológico, cerca de 10% a 15% do $CO$ dissolvido no citoplasma penetra nas mitocôndrias e liga-se diretamente ao grupo heme a3 da Citocromo c Oxidase (Complexo IV da cadeia transportadora de elétrons). Isso paralisa imediatamente a fosforilação oxidativa mitocondrial, cessando a síntese de ATP celular por via aeróbia e forçando a célula à glicólise anaeróbia massiva, com acidose lática fulminante e morte celular necrótica encefálica e miocárdica."
        ),
        (
            r"O equilíbrio mecânico da parede torácica depende da pressão negativa do espaço intrapleural (cerca de $-4 \text{ cm}H_2O$ a $-8 \text{ cm}H_2O$), gerada pela oposição constante entre a tendência de retração elástica dos pulmões para dentro e a expansão elástica do gradil costal para fora. Em um traumatismo torácico penetrante com abertura da cavidade torácica para a atmosfera (pneumotórax aberto), qual é a consequência biofísica imediata sobre o pulmão acometido?",
            [
                "O ar atmosférico penetra no espaço intrapleural igualando a pressão pleural com a pressão barométrica ($0 \text{ cm}H_2O$), quebrando a adesão elástica por tensão superficial e fazendo o parênquima pulmonar colapsar completamente em direção ao hilo pulmonar.",
                "O pulmão traumatizado infla dez vezes mais do que o normal e sai para fora da cavidade torácica.",
                "O espaço intrapleural enche-se de oxigênio líquido tornando a respiração do paciente supersônica.",
                "A pressão intrapleural negativa atrai o estômago para dentro da traqueia bloqueando a fala.",
                "Nenhuma alteração ocorre porque os pulmões são sustentados por ossos rígidos incompressíveis."
            ],
            "A",
            r"Biofísica do acoplamento pleural mecânico: A cavidade pleural é um espaço virtual preenchido por finíssima lâmina de líquido seroso lubrificante. As forças elásticas do parênquima pulmonar puxam os pulmões para dentro (colapso elástico), enquanto a mecânica muscular e óssea do gradil costal traciona para fora. Essa distração mútua gera uma pressão intrapleural subatmosférica (negativa) que atua como uma 'ventosa' biológica, mantendo os alvéolos abertos em repouso expiratório (Capacidade Residual Funcional).",
            r"Colapso pulmonar no pneumotórax e perda de complacência: Ao ocorrer perfuração da parede torácica ou da pleura visceral, o ar atmosférico (à pressão barométrica zero relativa) é succionado para o espaço intrapleural pelo gradiente pressórico. A pressão intrapleural zera instantaneamente, desacoplando a pleura visceral da parietal. Sem o suporte mecânico de tração da parede torácica, a força elástica do tecido pulmonar encolhe o pulmão lesado até seu volume mínimo colapsado (atelectasia completa), cessando a ventilação do lobo ou pulmão afetado e provocando hipoxemia imediata."
        ),
        (
            r"O ato motor reflexo da deglutição exige uma sincronia neuromuscular milimétrica entre a orofaringe, a laringe e o esôfago. Durante a passagem do bolo alimentar mastigado pela faringe em direção ao esôfago, qual mecanismo anatômico e reflexo impede com precisão que fragmentos de alimento ou líquidos invadam a árvore respiratória?",
            [
                "A musculatura supra-hióidea eleva a cartilagem tireoide e o osso hioide para cima e para a frente, o que traciona e fecha as pregas vocais e bascula passivamente a cartilagem epiglote sobre o ádito da laringe, vedando o trato aéreo enquanto o esfíncter esofágico superior se relaxa.",
                "O ar dos pulmões sopra o alimento com força de tufão de volta para a língua sem intervenção muscular.",
                "Os alimentos são digeridos instantaneamente no ar da garganta por radiação enzimática da boca.",
                "A traqueia se fecha virando um osso maciço durante a refeição e volta a ser oca após o café.",
                "A epiglote absorve o bolo alimentar diretamente para o coração através de veias linfáticas."
            ],
            "A",
            r"Fase faríngea da deglutição e proteção das vias aéreas: A deglutição inicia-se como ato voluntário na cavidade oral, mas converte-se em reflexo involuntário complexo ao atingir os pilares amigdalianos e a orofaringe, sob comando do centro de deglutição no bulbo encefálico (nervos cranianos IX, X e XII). O palato mole eleva-se e encosta na parede posterior da faringe, vedando a nasofaringe e prevenindo o refluxo de alimento para a cavidade nasal.",
            r"Basculamento da epiglote e risco de pneumonia aspirativa: Concomitantemente, a contração dos músculos tireo-hióideos projeta a laringe para cima e sob a base da língua. Esse movimento traciona o ádito laríngeo para frente e força a cartilagem epiglote a bascular para baixo como uma tampa hidráulica protetora, enquanto as cordas vocais verdadeiras e falsas aduzem firmemente na linha média fechando a glote. O músculo cricofaríngeo (esfíncter esofágico superior) abre-se momentaneamente, canalizando o bolo para o esôfago. Em pacientes com sequelas neurológicas (como Acidente Vascular Encefálico), a disfunção desse reflexo (disfagia orofaríngea) leva à broncoaspiração de alimento para os pulmões, gerando pneumonias graves."
        ),
        (
            r"Na enteropatia inflamatória autoimune conhecida como Doença Celíaca, a ingestão de frações proteicas do glúten (especialmente a gliadina) por indivíduos geneticamente predispostos deflagra uma agressão imunológica mediada por linfócitos T contra a mucosa do intestino delgado. Quais alterações histopatológicas ocorrem no jejuno e quais são as consequências fisiológicas sobre o processo de absorção nutricional?",
            [
                "A inflamação crônica provoca atrofia severa das vilosidades intestinais e hiperplasia das criptas, destruindo a borda em escova com perda colossal da área superficial de contato, causando diarreia osmótica com esteatorreia e deficiências graves de ferro, cálcio e vitaminas.",
                "A doença celíaca calcifica o estômago transformando a digestão em moagem mineral sem enzimas.",
                "O glúten faz os rins absorverem os alimentos mastigados no lugar do intestino delgado.",
                "A patologia impede que o pulmão respire oxigênio convertendo o ar em farinha de trigo no sangue.",
                "O intestino delgado simplesmente se solta do abdômen e é eliminado inteiro nas fezes do paciente."
            ],
            "A",
            r"Fisiopatologia autoimune e lesão na mucosa jejunal: Em indivíduos com alelos HLA-DQ2 ou HLA-DQ8, peptídeos de gliadina deaminados pela enzima transglutaminase tecidual (tTG) são apresentados a linfócitos T CD4+. Isso deflagra uma tempestade de citocinas pró-inflamatórias (como interferon-gama) e ativação de linfócitos intraepiteliais citotóxicos CD8+, que destroem os enterócitos maduros diferenciados.",
            r"Colapso da absorção por perda de área de contato: A histologia clássica (classificação de Marsh) revela infiltração linfocítica intraepitelial, hiperplasia compensatória de criptas de Lieberkühn e atrofia ou achatamento total das vilosidades do duodeno e jejuno. Com a destruição da borda em escova microvilositária, a área funcional de absorção do trato gastrointestinal é reduzida em mais de 90%. Carboidratos não digeridos e gorduras permanecem na luz intestinal puxando água por osmose (diarreia volumosa e esteatorreia), e carreadores de ferro e cálcio desaparecem, provocando osteomalácia e anemia ferropriva refratária."
        ),
        (
            r"A biofísica da estabilidade alveolar pulmonar é mantida pela ação do surfactante pulmonar, um complexo lipoproteico sintetizado e secretado pelos pneumócitos tipo II. De acordo com a Lei de Laplace aplicada a esferas distensíveis ($P = \frac{2T}{r}$, onde $P$ é a pressão de colapso, $T$ é a tensão superficial e $r$ é o raio do alvéolo), o que ocorreria nos pulmões se não houvesse surfactante para reduzir a tensão superficial da interface líquida alveolar?",
            [
                "Alvéolos menores com raio menor gerariam pressões de colapso muito mais elevadas do que alvéolos maiores, esvaziando seu ar nos alvéolos vizinhos maiores e colapsando completamente (atelectasia maciça), tornando a expansão pulmonar extremamente pesada e inviável.",
                "Os pulmões flutuariam para fora do corpo como balões cheios de gás hélio puro.",
                "A ausência de surfactante faria o coração bombear ar direto para a bexiga urinária.",
                "Todos os alvéolos explodiriam simultaneamente como fogos de artifício no tórax.",
                "Nada aconteceria, pois a água dos alvéolos não exerce nenhuma tensão superficial física."
            ],
            "A",
            r"Física de Laplace e instabilidade alveolar: A interface líquida que reveste os alvéolos pulmonares gera tensão superficial intermolecular ($T$), que tende a contrair a bolha alveolar para minimizar sua área. Pela equação de Laplace ($P = 2T / r$), quanto menor for o raio ($r$) de uma bolha, maior será a pressão interna ($P$) gerada pela tensão de suas paredes. Em uma rede de alvéolos comunicantes de tamanhos distintos sem surfactante, o ar fluiria de forma instável dos pequenos para os grandes, gerando colapso generalizado dos microalvéolos.",
            r"Ação biofísica do surfactante e complacência pulmonar: O surfactante alveolar, rico em dipalmitoilfosfatidilcolina (DPPC), insere-se entre as moléculas de água da camada superficial e repele-as, diminuindo drasticamente a tensão superficial ($T$). Crucialmente, à medida que o alvéolo se contrai durante a expiração e seu raio diminui, as moléculas de surfactante tornam-se mais compactadas e concentradas, reduzindo o valor de $T$ proporcionalmente a $r$. Isso iguala as pressões entre alvéolos pequenos e grandes, previne a atelectasia ao final da expiração e diminui o esforço muscular inspiratório (aumentando a complacência pulmonar), prevenindo quadros como a Síndrome do Desconforto Respiratório do Recém-Nascido."
        ),
        (
            r"A secreção ácida gástrica é finamente coordenada por estímulos neurais e humorais, operando em fases cefálica, gástrica e intestinal. Na membrana basolateral e apical das células parietais do estômago, como atuam os receptores de histamina ($H_2$), gastrina ($CCK_B$), acetilcolina ($M_3$) e a bomba de prótons ($H^+/K^+$-ATPase) na produção luminal de ácido clorídrico ($HCl$)?",
            [
                "A acetilcolina vagal, a gastrina antral e a histamina paracrina estimulam em conjunto cascatas de sinalização intracelular que ativam e fundem a bomba $H^+/K^+$-ATPase na membrana apical, bombeando prótons $H^+$ ativamente contra gradiente em troca de íons $K^+$, enquanto íons cloreto ($Cl^-$) saem por canais iônicos específicos gerando $HCl$.",
                "O ácido clorídrico é derramado diretamente pelo fígado no estômago através de dutos de ossos.",
                "A histamina congela o estômago para impedir que as bactérias da boca respirem oxigênio.",
                "A célula parietal fabrica ácido engolindo saliva ácida produzida nos rins durante a mastigação.",
                "A bomba de prótons destrói as proteínas estomacais quebrando-as com eletricidade de choque."
            ],
            "A",
            r"Vias intracelulares de ativação parietal: Na fase cefálica e gástrica, o nervo vago libera acetilcolina que ativa receptores muscarínicos $M_3$ na célula parietal via via $G_q$ (cálcio intracelular). Concomitantemente, a distensão antral e peptídeos alimentares estimulam células G a liberar o hormônio gastrina, que atua em receptores $CCK_B$ parietais e estimula células enterocromafins-like (ECL) a liberarem histamina. A histamina liga-se aos receptores $H_2$ parietais acoplados a $G_s$, elevando o $AMP$ cíclico.",
            r"Mecanismo da bomba de prótons apical e secreção de $HCl$: A convergência de cálcio e $cAMP$ promove a translocação de vesículas tubulovesiculares citoplasmáticas para a membrana canalicular apical, inserindo milhares de bombas $H^+/K^+$-ATPase ativas. Essa enzima consome $ATP$ para expulsar íons hidrogênio ($H^+$, gerados intracelularmente pela anidrase carbônica a partir de $CO_2$ e $H_2O$) para a luz gástrica em troca de potássio ($K^+$). Simultaneamente, canais de condutância apical liberam cloreto ($Cl^-$) e potássio ($K^+$) na luz gástrica, completando a secreção de ácido clorídrico concentrado com pH de 1 a 2, que ativa pepsinogênio em pepsina e esteriliza o quimo."
        ),
        (
            r"A distribuição anatômica ideal do fluxo sanguíneo nos pulmões é regida pela relação ventilação-perfusão ($V/Q$). Em um paciente com quadro grave de pneumonia bacteriana lobar onde alvéolos de um lobo pulmonar inteiro encontram-se completamente preenchidos por exsudato inflamatório e pus (ventilação nula, $V = 0$), mas a circulação sanguínea capilar continua perfundindo a área lesada ($Q > 0$), qual distúrbio fisiopatológico de troca gasosa se estabelece?",
            [
                "Estabelece-se um efeito Shunt intrapulmonar direito-esquerdo extremo ($V/Q = 0$), no qual o sangue venoso desoxigenado atravessa o leito capilar pulmonar sem entrar em contato com o ar e mistura-se ao sangue oxigenado na veia pulmonar, deflagrando hipoxemia arterial grave e refratária à oferta de oxigênio simples.",
                "A relação ventilação-perfusão infinita queima todo o sangue transformando-o em ar puro.",
                "Os pulmões passam a enviar água purificada para os rins através da artéria pulmonar.",
                "O sangue passa a trocar oxigênio com as costelas através da medula óssea do tórax.",
                "A pneumonia faz o coração bombear oxigênio pelo esôfago sem passar pelos pulmões."
            ],
            "A",
            r"Fisiopatologia do desequilíbrio $V/Q$ e shunt alveolar: Em áreas pulmonares normais, a relação entre ventilação alveolar e perfusão sanguínea capilar ($V/Q$) é equilibrada em torno de 0,8 a 1,0. Quando alvéolos inteiros são consolidados por exsudato inflamatório purulento na pneumonia lobar, a ventilação é anulada ($V = 0$). O sangue que transita por esses capilares não recebe $O_2$ nem excreta $CO_2$.",
            r"Mistura venosa e refratariedade à oxigenoterapia: Esse sangue venoso desoxigenado que emerge do lobo consolidado retorna diretamente às veias pulmonares e ao átrio esquerdo sem ser hematosado (curto-circuito ou shunt intrapulmonar verdadeiro). Ao misturar-se com o sangue bem oxigenado vindo de lobos sadios, a saturação média da hemoglobina e a $P_{O_2}$ da aorta desabam bruscamente. Ao contrário de áreas com baixo $V/Q$ (que melhoram com enriquecimento do ar inalado), o shunt verdadeiro é refratário a altas frações de $O_2$ ($F_{iO_2}$ de 100%), pois o oxigênio administrado não consegue penetrar nos alvéolos bloqueados pelo exsudato."
        ),
        (
            r"No cólon humano, o ecossistema microbiano residente processa polissacarídeos vegetais não digeríveis pelo suco digestório humano (fibras dietéticas resistentes e prebióticos) através de fermentação anaeróbia colônica. Os principais metabólitos gerados nessa simbiose mutualística são os Ácidos Graxos de Cadeia Curta (AGCC: acetato, propionato e butirato). Qual é a relevância fisiológica primordial do butirato para a integridade intestinal e a homeostase do organismo?",
            [
                "O butirato atua como a principal fonte primária de energia metabólica celular para os colonócitos, estimula a produção de muco protetor pelas células caliciformes, fortalece as junções de oclusão epiteliais e atua como modulador anti-inflamatório prevenindo lesões na barreira intestinal.",
                "O butirato é um ácido mineral perigoso que corrói o intestino grosso exigindo lavagens diárias.",
                "Os ácidos graxos de cadeia curta servem apenas para dar coloração castanha às fezes.",
                "A fermentação bacteriana transforma as fibras em oxigênio gasoso puro que substitui a respiração pulmonar.",
                "O butirato destrói as bactérias da microbiota impedindo qualquer digestão de alimentos vegetais."
            ],
            "A",
            r"Fermentação de carboidratos complexos por anaeróbios do cólon: As enzimas humanas não clivam ligações $\beta$-glicosídicas da celulose, hemicelulose e pectina. Ao chegarem intactos ao ceco e cólon ascendente, esses substratos são fermentados por bactérias sacarolíticas estritas (*Bacteroidetes*, *Firmicutes* como *Faecalibacterium prausnitzii*), gerando os AGCC acetato (2 carbonos), propionato (3 carbonos) e butirato (4 carbonos).",
            r"Bioenergética colonocítica e integridade de barreira: Cerca de 70% a 80% do oxigênio e da demanda de ATP consumidos pelo epitélio colônico provêm da oxidação beta-mitocondrial direta do butirato absorvido na luz intestinal. Além de sustentar o metabolismo energético dos colonócitos, o butirato atua na regulação epigenética inibindo histona desacetilases (HDACs), o que estimula a expressão gênica de proteínas de oclusão (*claudinas* e *ocludinas* das *tight junctions*) e de mucina pelas células caliciformes. Essa ação preserva a barreira contra translocação bacteriana e reduz a transcrição de citocinas inflamatórias nucleares ($NF-\kappa B$)."
        ),
        (
            r"O transporte sanguíneo integrado de oxigênio e dióxido de carbono pela hemoglobina é regulado alostericamente pelas condições metabólicas teciduais através de dois mecanismos biofísicos complementares: o Efeito Bohr e o Efeito Haldane. Explique como essas propriedades bioquímicas da molécula de hemoglobina coordenam a captação e liberação de gases nos tecidos periféricos ativos versus nos capilares alveolares dos pulmões.",
            [
                "Nos tecidos ativos em exercício, o aumento de $CO_2$, acidez ($H^+$) e temperatura desvia a curva de dissociação da hemoglobina reduzindo sua afinidade pelo oxigênio e forçando sua liberação celular (Efeito Bohr); nos pulmões, a captação de oxigênio pela hemoglobina induz liberação de prótons e reduz sua afinidade pelo $CO_2$, facilitando a exalação do dióxido de carbono (Efeito Haldane).",
                "O efeito Bohr congela o sangue nos pulmões enquanto o efeito Haldane ferve as hemácias no estômago.",
                "Ambos os efeitos provocam a destruição das hemácias nos rins a cada batimento do coração.",
                "O oxigênio e o dióxido de carbono viajam colados transformando-se em gás carbônico no cérebro.",
                "Os efeitos Bohr e Haldane impedem que o oxigênio entre em contato com as células musculares humanas."
            ],
            "A",
            r"Modulação alostérica periférica e o Efeito Bohr: Nos leitos capilares dos músculos e tecidos metabolicamente ativos, a intensa respiração mitocondrial produz altas concentrações de $CO_2$ e prótons $H^+$ (queda do pH local). Os íons $H^+$ ligam-se a resíduos específicos de histidina na hemoglobina desoxigenada, estabilizando a conformação T (tensa) de baixa afinidade. Esse desvio para a direita na curva de dissociação oxigênio-hemoglobina (Efeito Bohr) assegura que o $O_2$ seja prontamente descarregado nos tecidos exatamente onde o consumo metabólico é mais crítico.",
            r"Hematose pulmonar coordenada e o Efeito Haldane: Ao chegar aos capilares alveolares dos pulmões, a alta pressão parcial de oxigênio alveolar ($P_{O_2} \approx 104 \text{ mmHg}$) força a oxigenação da hemoglobina para a conformação R (relaxada). A hemoglobina oxigenada torna-se um ácido mais forte, liberando os prótons $H^+$ que estavam ligados às histidinas. Esses prótons deslocam o equilíbrio da anidrase carbônica ($H^+ + HCO_3^- \to H_2CO_3 \to H_2O + CO_2$), permitindo que o $CO_2$ dissolvido e carreado como carbaminoemoglobina se desprenda rapidamente para os alvéolos (Efeito Haldane), otimizando a hematose pulmonar em fração de segundo."
        ),
        (
            r"Na ocorrência de coledocolitíase obstrutiva com bloqueio mecânico da ampola hepatopancreática de Vater por um cálculo biliar (colelitíase migrada), ocorre a interrupção súbita da drenagem da bile e do suco pancreático para o duodeno. Sob a óptica da digestão química e da absorção de macronutrientes, quais são as repercussões patológicas diretas sobre a digestão lipídica e o estado vitamínico do paciente?",
            [
                "A ausência de sais biliares na luz duodenal impede a emulsificação dos lipídios em micelas mistas e o bloqueio da lipase pancreática paralisa a hidrólise de triglicerídeos em ácidos graxos livres, gerando diarreia esteatorreica intensa com perda maciça de gorduras e deficiência severa das vitaminas lipossolúveis (A, D, E e K).",
                "O bloqueio da ampola de Vater impede a digestão de ar nos pulmões gerando asma instantânea.",
                "A falta de bile impede que a pessoa consiga mastigar carboidratos sólidos na boca.",
                "O paciente perde a capacidade de beber água mineral porque o estômago fica impermeável.",
                "A obstrução biliar não afeta a digestão de gorduras porque a saliva quebra todos os lipídios corporais."
            ],
            "A",
            r"Papel físico-químico da bile e da lipase pancreática: Os triglicerídeos insolúveis dos alimentos precisam ser emulsionados pela bile secretada pelo fígado. Os sais biliares anfipáticos fracionam as grandes gotas lipídicas em microgotículas de emulsão, aumentando enormemente a área superficial para a atuação da lipase pancreática e de sua colipase cofatora. A lipase cliva os triglicerídeos em monoglicerídeos e ácidos graxos livres, que são aprisionados no interior de micelas hidrossolúveis de sais biliares e fosfolipídios, capazes de se aproximar da borda em escova enterocítica para absorção passiva.",
            r"Colapso disabsortivo lipídico e avitaminoses lipossolúveis: Com a oclusão da ampola hepatopancreática, nem os sais biliares nem as proenzimas e lipases pancreáticas alcançam o duodeno. Gorduras dietéticas intactas transitam sem digestão pelo trato intestinal e são eliminadas nas fezes (esteatorreia profusa com perda de peso). Simultaneamente, como as vitaminas lipossolúveis (A, D, E e K) dependem estritamente do veículo micelar lipídico para absorção enterocítica, o indivíduo desenvolve avitaminoses severas. A carência de vitamina K paralisa a carboxilação hepática de fatores da coagulação (II, VII, IX e X), gerando risco iminente de hemorragias com tempo de protrombina alargado."
        )
    ]
    
    # Processa as 20 questões básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI06 | dificuldade: basico | objeto: nutricao-organismo-sistemas-digestorio-respiratorio -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Intermediário (Questões 21-40)")
    lines.append("")
    
    # Processa as 20 questões intermediárias
    for i, (enunciado, alts, gab, exp) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI06 | dificuldade: intermediario | objeto: nutricao-organismo-sistemas-digestorio-respiratorio -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Difícil (Questões 41-60)")
    lines.append("")
    
    # Processa as 20 questões difíceis
    for i, (enunciado, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI06 | dificuldade: dificil | objeto: nutricao-organismo-sistemas-digestorio-respiratorio -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append("- **Etapa 1:** " + et1)
        lines.append("- **Etapa 2:** " + et2)
        lines.append("")

    lines.append("## Referências")
    lines.append("- AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. Biologia das Células: Volume 1. 3. ed. São Paulo: Moderna, 2010.")
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC/SEB, 2018.")
    lines.append("- CAMPBELL, Neil A. et al. Biologia de Campbell. 10. ed. Porto Alegre: Artmed, 2014.")
    lines.append("- GUYTON, Arthur C.; HALL, John E. Tratado de Fisiologia Médica. 13. ed. Rio de Janeiro: Elsevier, 2017.")
    lines.append("- SILVERTHORN, Dee Unglaub. Fisiologia Humana: Uma Abordagem Integrada. 7. ed. Porto Alegre: Artmed, 2017.")
    lines.append("")

    conteudo = "\n".join(lines)
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho salvo em {tmp}. Executando validador...")

    cmd = [sys.executable, "validador_educamob.py", tmp, dest]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()

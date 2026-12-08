# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Ciências 8º Ano
Capítulo 11: Dimensões da Sexualidade Humana
Código BNCC: EF08CI11
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis)
"""

import os
import random
import re
import subprocess

questoes_basicas = [
    (
        "A Organização Mundial da Saúde (OMS) e a Base Nacional Comum Curricular (BNCC) definem a sexualidade humana como um aspecto central do ser humano ao longo de toda a vida. Quais são as quatro dimensões fundamentais e integradas que compõem a sexualidade humana?",
        [
            "Biológica, afetiva, sociocultural e ética.",
            "Financeira, esportiva, alimentar e atmosférica.",
            "Mecânica, geológica, robótica e mineral.",
            "Astronômica, atômica, botânica e naval.",
            "Exclusivamente reprodutiva e matemática."
        ],
        "A",
        "As quatro dimensões da sexualidade: A sexualidade transcende o mero ato biológico da reprodução; abrange a fisiologia e o corpo (biológica), as emoções e vínculos (afetiva), as normas e culturas (sociocultural) e os valores de respeito, consentimento e direitos humanos (ética)."
    ),
    (
        "Qual aspecto da sexualidade humana está diretamente relacionado à anatomia dos órgãos genitais, à produção de hormônios sexuais e aos processos de reprodução biológica?",
        [
            "A dimensão biológica.",
            "A dimensão exclusivamente jurídica.",
            "A dimensão de comércio internacional.",
            "A dimensão geográfica de relevo.",
            "A dimensão de telecomunicações."
        ],
        "A",
        "Dimensão biológica: Envolve os fatores fisiológicos, genéticos, anatômicos e hormonais que sustentam o funcionamento do corpo, a resposta física e a capacidade reprodutiva humana."
    ),
    (
        "Qual dimensão da sexualidade envolve os sentimentos, os vínculos de carinho, a intimidade emocional, a empatia e a autoestima nas relações interpessoais?",
        [
            "A dimensão afetiva.",
            "A dimensão termodinâmica.",
            "A dimensão de contabilidade bancária.",
            "A dimensão puramente muscular.",
            "A dimensão meteorológica."
        ],
        "A",
        "Dimensão afetiva: Refere-se à capacidade humana de amar, expressar afeto, construir laços de apego emocional, vivenciar a vulnerabilidade e sentir-se seguro e valorizado nas relações."
    ),
    (
        "De que forma a dimensão sociocultural influencia a vivência da sexualidade humana?",
        [
            "Por meio de normas, crenças, papéis de gênero, valores morais, leis e representações da mídia que variam de acordo com a época histórica e a sociedade.",
            "Através da quantidade de oxigênio presente no ar que respiramos em cada cidade.",
            "Pela velocidade de rotação da Terra ao redor do Sol no inverno.",
            "Pelo tipo de solo e rochas onde as casas são construídas.",
            "Por códigos de barras impressos nos alimentos industrializados."
        ],
        "A",
        "Dimensão sociocultural: Cada sociedade e período histórico constrói suas próprias expectativas sobre comportamentos masculinos e femininos, definindo tabus, rituais e padrões culturais compartilhados."
    ),
    (
        "No âmbito da dimensão ética da sexualidade, qual é o princípio fundamental e inegociável que deve nortear qualquer relação íntima entre pessoas?",
        [
            "O consentimento livre, informado, consciente e revogável a qualquer momento por qualquer das partes.",
            "A imposição da vontade da pessoa que for mais velha ou tiver maior poder aquisitivo.",
            "A exigência de aprovação formal de todos os colegas de turma da escola.",
            "A obrigação de cumprir metas estipuladas por influenciadores digitais na internet.",
            "A submissão incondicional aos desejos de terceiros sob chantagem ou ameaça."
        ],
        "A",
        "Consentimento como pilar ético: Nenhuma relação sexual ou aproximação física é legítima sem a concordância explícita, voluntária e autônoma de ambos os participantes; a ausência de consentimento configura violência e crime."
    ),
    (
        "O que estabelece a Lei Federal nº 14.786/2023 (Protocolo 'Não é Não') no Brasil em relação à proteção das mulheres?",
        [
            "Estabelece medidas obrigatórias de proteção à mulher em casas noturnas, shows e bares para prevenção e acolhimento imediato em casos de constrangimento e violência sexual.",
            "Proíbe mulheres de frequentar ambientes públicos desacompanhadas de homens da família.",
            "Obriga todas as mulheres a utilizarem uniformes padronizados durante a noite.",
            "Determina toque de recolher obrigatório para menores de trinta anos nas cidades.",
            "Exige cobrança em dinheiro para prestar atendimento médico a vítimas de agressão."
        ],
        "A",
        "Protocolo 'Não é Não': Marco protetivo que assegura o direito da mulher de ter sua recusa respeitada imediatamente ('não é não'), obrigando estabelecimentos de entretenimento a prestar apoio, preservar provas e acionar órgãos de segurança."
    ),
    (
        "Qual é a diferença conceitual entre 'sexo biológico' e 'identidade de gênero'?",
        [
            "Sexo biológico refere-se às características anatômicas, cromossômicas e genitais com as quais a pessoa nasce; identidade de gênero é a percepção íntima e individual que cada pessoa tem do seu próprio gênero.",
            "Sexo biológico é a profissão que a pessoa escolhe e identidade de gênero é sua religião.",
            "Identidade de gênero é determinada pelo tipo sanguíneo e sexo biológico pelo número de calçado.",
            "Não existe nenhuma diferença entre os conceitos, sendo palavras rigorosamente sinônimas.",
            "Sexo biológico varia a cada semana de acordo com o clima e identidade de gênero é imutável."
        ],
        "A",
        "Diferença entre sexo e identidade de gênero: O sexo biológico baseia-se em parâmetros fenotípicos/genotípicos corporais (masculino, feminino, intersexo); a identidade de gênero expressa a vivência interna de ser homem, mulher ou não binário."
    ),
    (
        "O que é a 'orientação sexual' de um indivíduo?",
        [
            "O padrão de atração afetiva, emocional e sexual duradoura que uma pessoa sente em relação a indivíduos de outro gênero, do mesmo gênero ou de mais de um gênero.",
            "A habilidade de utilizar uma bússola magnética para navegar em florestas fechadas.",
            "A escolha política de qual candidato votar em eleições para presidente da república.",
            "O horário em que a pessoa costuma acordar pela manhã para praticar esportes.",
            "A quantidade de hormônios que o cérebro consome durante a realização de uma prova escolar."
        ],
        "A",
        "Conceito de orientação sexual: Refere-se à direcionalidade da atração romântica e física (heterossexualidade, homossexualidade, bissexualidade, assexualidade), diferenciando-se da identidade de gênero e da expressão externa de gênero."
    ),
    (
        "Como a sociedade pode combater de forma eficaz estereótipos de gênero nocivos (como a ideia de que 'homem não chora' ou de que 'cuidar da casa é obrigação apenas da mulher')?",
        [
            "Promovendo a educação para a igualdade, o respeito mútuo, a divisão equilibrada das responsabilidades domésticas e a livre expressão saudável das emoções por todos os gêneros.",
            "Proibindo homens de praticar esportes coletivos e mulheres de frequentar escolas.",
            "Obrigando todas as pessoas a viverem sozinhas sem contato com a família.",
            "Criando leis que proíbam as pessoas de expressar qualquer opinião sobre sentimentos.",
            "Transferindo a criação dos filhos exclusivamente para robôs com inteligência artificial."
        ],
        "A",
        "Desconstrução de estereótipos de gênero: A igualdade de gênero e a promoção da saúde emocional valorizam a corresponsabilidade, a empatia e o rompimento de expectativas limitantes que perpetuam desigualdades e sofrimento psíquico."
    ),
    (
        "Em termos legais e de direitos humanos, o que caracteriza a prática de assédio ou importunação sexual?",
        [
            "A prática de qualquer ato de cunho sexual sem o consentimento da vítima, como toques indesejados, insinuações forçadas, beijos forçados ou coação para obter vantagem íntima.",
            "Um elogio educado entre duas pessoas que mantêm uma relação de amizade consensual.",
            "Uma conversa sobre temas científicos realizada em sala de aula com supervisão do professor.",
            "O cumprimento formal com aperto de mão no ambiente de trabalho.",
            "A distribuição de livros didáticos pelo Ministério da Educação nas escolas públicas."
        ],
        "A",
        "Crime de importunação e assédio sexual: A Lei nº 13.718/2018 tipifica a importunação sexual como a prática de ato libidinoso contra alguém e sem a sua anuência, violando a dignidade sexual e a integridade da vítima."
    ),
    (
        "Por que a comunicação clara e o diálogo aberto entre parceiros são essenciais na vivência da sexualidade saudável?",
        [
            "Porque permitem alinhar limites, expectativas, métodos de proteção contra gravidez e ISTs e garantir que todas as decisões sejam tomadas de comum acordo e com segurança.",
            "Porque conversar reduz a quantidade de cálcio absorvido pelos ossos do corpo.",
            "Porque o diálogo só é permitido caso haja a presença de um advogado em cada encontro.",
            "Porque falar sobre sentimentos impede o corpo de produzir glóbulos vermelhos.",
            "Porque o diálogo elimina a necessidade de dormir e se alimentar adequadamente."
        ],
        "A",
        "Comunicação e saúde relacional: Conversar abertamente constrói relações de confiança, previne violências, dissipa dúvidas e fortalece a tomada responsável de decisões sobre contracepção e prevenção combinada."
    ),
    (
        "Qual é o papel do autocuidado e do conhecimento do próprio corpo (anatomia e sensações) na saúde sexual?",
        [
            "Permite reconhecer alterações de saúde precocemente, identificar limites pessoais, fortalecer a autoestima e estabelecer relações baseadas no respeito mútuo.",
            "Serve apenas para que a pessoa aprenda a correr maratonas em menor tempo.",
            "Tem como única função aumentar a altura corporal em dez centímetros ao ano.",
            "Impede que a pessoa sinta cansaço físico após um dia inteiro de trabalho.",
            "Substitui a necessidade de higiene básica diária como tomar banho e escovar os dentes."
        ],
        "A",
        "Autocuidado e autoconhecimento: Compreender a própria fisiologia e respeitar o próprio ritmo corporal capacita os jovens a dizer 'não' a pressões externas e a cuidar ativamente de sua saúde física e emocional."
    ),
    (
        "A Declaração Universal dos Direitos Humanos (ONU, 1948) e a Constituição Brasileira de 1988 asseguram a igualdade de todos perante a lei. Como esse princípio se aplica ao respeito à diversidade sexual e de gênero?",
        [
            "Garantindo que todas as pessoas, independentemente de sua orientação sexual ou identidade de gênero, sejam tratadas com dignidade, tenham seus direitos civis protegidos e vivam livres de discriminação ou violência.",
            "Determinando que apenas indivíduos heterossexuais tenham direito a votar e ter empregos formais.",
            "Exigindo que pessoas que pensam diferente sejam expulsas do território nacional.",
            "Proibindo o acesso de pessoas da comunidade LGBTQIA+ ao Sistema Único de Saúde (SUS).",
            "Permitindo que ofensas verbais sejam praticadas livremente em ambientes escolares e de trabalho."
        ],
        "A",
        "Direitos humanos e diversidade: O princípio da dignidade da pessoa humana veda qualquer forma de discriminação, garantindo o direito à cidadania, à integridade física e moral e ao livre desenvolvimento da personalidade."
    ),
    (
        "O que é a 'pressão de pares' (peer pressure) durante a adolescência no contexto da sexualidade e como ela deve ser enfrentada?",
        [
            "A exigência ou cobrança feita por amigos e colegas para que o jovem inicie a vida sexual ou adote determinados comportamentos antes de estar preparado, devendo ser enfrentada com autonomia e respeito ao próprio tempo.",
            "A força exercida pela gravidade da Terra sobre os corpos dos estudantes na sala de aula.",
            "A pressão da água nos canos da escola que abastecem os bebedouros dos corredores.",
            "Uma doença genética rara que atinge exclusivamente os músculos do coração de jovens atletas.",
            "Uma técnica científica utilizada para medir a temperatura dos pulmões durante o inverno."
        ],
        "A",
        "Enfrentamento da pressão social: Sentir-se compelido a agir para 'se encaixar' em um grupo é comum, mas decisões íntimas devem decorrer do amadurecimento e do desejo autêntico individual, nunca de coação externa."
    ),
    (
        "Como a pornografia comercial e os conteúdos irrealistas veiculados na internet podem distorcer a percepção dos jovens sobre a sexualidade real?",
        [
            "Ao retratar atuações artificiais, sem afeto real, com corpos inatingíveis e muitas vezes reforçando papéis desiguais de dominação e submissão que não refletem a intimidade, o carinho e o consentimento da vida real.",
            "Ao ensinar corretamente toda a anatomia e a fisiologia celular exigida no vestibular de medicina.",
            "Ao demonstrar como funcionam os aparelhos de radiografia e tomografia computadorizada dos hospitais.",
            "Ao ensinar técnicas de culinária saudável e nutrição esportiva para atletas profissionais.",
            "Ao exigir que todos os jovens leiam livros de poesia clássica brasileira diariamente."
        ],
        "A",
        "Impacto dos mitos da pornografia: A exposição a roteiros irreais gera ansiedade de desempenho, frustração com a própria autoimagem e deseducação ética, obscurecendo a importância da comunicação, do respeito mútuo e do afeto genuíno."
    ),
    (
        "Em uma situação em que uma pessoa inicialmente concordou em ter contato íntimo, mas decide parar no meio da interação e diz expressamente 'não quero mais', qual é a ÚNICA atitude ética e legalmente aceitável do outro participante?",
        [
            "Interromper imediatamente qualquer ato físico e respeitar a decisão da pessoa, pois o consentimento pode ser revogado a qualquer instante.",
            "Insistir e forçar a continuidade alegando que a concordância inicial é irrevogável.",
            "Chantagear a pessoa emocionalmente exigindo que ela continue por obrigação contratual.",
            "Fotografar a pessoa sem autorização para publicar nas redes sociais como forma de vingança.",
            "Chamar a polícia para prender a pessoa que decidiu interromper a interação íntima."
        ],
        "A",
        "Revogabilidade do consentimento: O consentimento não é perpétuo nem irrevogável; no exato momento em que uma das partes expressa desconforto ou manifesta o desejo de parar, qualquer insistência caracteriza coação e violência sexual."
    ),
    (
        "Qual é o objetivo das campanhas de combate ao assédio e à 'cultura do estupro' desenvolvidas nas escolas e na sociedade?",
        [
            "Conscientizar sobre a responsabilidade de quem pratica a agressão, eliminar a culpabilização da vítima (victim blaming) e construir uma cultura baseada na empatia, dignidade e respeito aos limites corporais.",
            "Ensinar que as vítimas de violência são sempre as únicas responsáveis pelas agressões sofridas.",
            "Proibir o diálogo sobre temas de cidadania e ética nos ambientes universitários e escolares.",
            "Incentivar piadas machistas e humilhações públicas de pessoas vulneráveis.",
            "Determinar que crimes contra a dignidade sexual não devam ser investigados pelas autoridades."
        ],
        "A",
        "Combate à culpabilização da vítima: Roupas, horários ou locais nunca justificam violência; a culpa pelo assédio ou agressão recai 100% sobre o agressor, cabendo à sociedade garantir acolhimento, justiça e desconstrução da violência estrutural."
    ),
    (
        "O que representa a 'expressão de gênero' de uma pessoa?",
        [
            "A forma exterior como o indivíduo manifesta socialmente seu gênero por meio do vestuário, corte de cabelo, comportamento, voz e estética corporal, que pode ou não coincidir com as normas tradicionais de sua cultura.",
            "A quantidade de calorias consumidas durante o café da manhã em comparação com o almoço.",
            "A velocidade com que a pessoa consegue digitar textos no teclado do computador.",
            "O número de idiomas estrangeiros que o indivíduo consegue falar com fluência.",
            "O tipo de remédio prescrito pelo médico para curar uma gripe comum de inverno."
        ],
        "A",
        "Expressão de gênero: Manifestação pública e estética da identidade pessoal; independe do sexo biológico e da orientação sexual, refletindo a pluralidade das linguagens e estilos da subjetividade humana."
    ),
    (
        "Qual é a importância da empatia nas relações amorosas e interpessoais?",
        [
            "Permite colocar-se no lugar do outro, compreender seus sentimentos, validar seus limites emocionais e físicos e agir com consideração e respeito às suas necessidades.",
            "Garante que uma das pessoas consiga controlar todos os pensamentos e o dinheiro da outra.",
            "Serve para calcular a quantidade exata de água que deve ser ingerida a cada hora do dia.",
            "Impede o coração de bater com rapidez durante atividades físicas vigorosas.",
            "Elimina a necessidade de respeitar as leis de trânsito ao dirigir veículos automotores."
        ],
        "A",
        "Empatia como sustentáculo afetivo: Relações saudáveis e sustentáveis exigem escuta ativa, reconhecimento do sofrimento ou alegria do parceiro e compromisso com o bem-estar mútuo."
    ),
    (
        "De acordo com o Estatuto da Criança e do Adolescente (ECA - Lei nº 8.069/1990), qual princípio garante proteção absoluta a crianças e adolescentes contra qualquer forma de abuso, exploração sexual ou negligência?",
        [
            "O princípio da Prioridade Absoluta e da Doutrina da Proteção Integral.",
            "O princípio da indiferença estatal perante violências domésticas.",
            "O princípio do retorno obrigatório aos castigos físicos nas salas de aula.",
            "O princípio da redução da maioridade penal para crianças recém-nascidas.",
            "O princípio de que os jovens não possuem nenhum direito civil assegurado por lei."
        ],
        "A",
        "Doutrina da Proteção Integral do ECA: Consagra que crianças e adolescentes são sujeitos de direitos em estágio peculiar de desenvolvimento, devendo a família, a sociedade e o Estado protegê-los com prioridade absoluta contra toda violência e exploração."
    )
]

questoes_intermediarias = [
    (
        "A resposta sexual humana foi descrita biologicamente pelos pesquisadores William Masters e Virginia Johnson, sendo posteriormente aperfeiçoada por Helen Singer Kaplan. Quais são as quatro fases sequenciais do ciclo de resposta sexual no modelo clássico integrado?",
        [
            "Desejo (apetite sexual), excitação (vasocongestão genital e lubrificação), platô/orgasmo (contração muscular rítmica involuntária) e resolução (retorno ao estado fisiológico basal com período refratário nos homens).",
            "Digestão, absorção intestinal, transporte hepático e excreção renal.",
            "Inspiração pulmonar, hematose alveolar, oxigenação tecidual e expiração celular.",
            "Fase lútea, folicular, ovulatória e menstrual contínua durante doze meses.",
            "Sono profundo REM, vigília matutina, fome extrema e hipotermia vespertina."
        ],
        "A",
        "Ciclo da resposta sexual humana: A resposta envolve interação neuroendócrina complexa entre sistema nervoso autônomo (simpático e parassimpático), óxido nítrico e circulação pélvica, alternando fases de vasocongestão tecidual, miotonia e clímax orgásmico com subsequente resolução reflexa."
    ),
    (
        "O conceito de 'gênero' como categoria analítica foi introduzido pelas ciências humanas e sociais na segunda metade do século XX. O que a célebre formulação filosófica de Simone de Beauvoir ('Não se nasce mulher: torna-se mulher') evidencia a respeito da dimensão sociocultural da sexualidade?",
        [
            "Que a feminilidade e os papéis sociais de gênero não são meros destinos biológicos naturais ou imutáveis, mas construções sociais, históricas e culturais aprendidas ao longo da socialização.",
            "Que as mulheres nascem como peixes marinhos e se transformam em seres humanos na idade adulta.",
            "Que a biologia não tem nenhuma influência na anatomia do corpo humano em nenhuma espécie animal.",
            "Que o gênero de uma pessoa é determinado exclusivamente pelo governo militar de cada país.",
            "Que as crianças devem ser proibidas de aprender línguas humanas até completarem dezoito anos."
        ],
        "A",
        "Construção social do gênero: Beauvoir demonstrou que as expectativas, restrições e normas impostas às mulheres não decorrem de determinismos biológicos da fêmea humana, mas de estruturas patriarcais e culturais edificadas pela sociedade."
    ),
    (
        "A saúde sexual e reprodutiva não se limita à ausência de doenças ou enfermidades orgânicas. Qual é a definição ampla de Saúde Sexual adotada formalmente pela Organização Mundial da Saúde (OMS)?",
        [
            "Um estado de bem-estar físico, emocional, mental e social em relação à sexualidade, que requer uma abordagem positiva e respeitosa da sexualidade e das relações sexuais, com a possibilidade de experiências prazerosas e seguras, livres de coerção, discriminação e violência.",
            "A capacidade biológica de gerar pelo menos cinco filhos vivos em um período de dez anos.",
            "O consumo diário de medicamentos hormonais sintéticos para suprimir a produção de espermatozoides.",
            "A ausência total de qualquer contato físico ou social entre indivíduos de gêneros diferentes.",
            "A obrigatoriedade de realizar exames de sangue diários em laboratórios credenciados pelo governo."
        ],
        "A",
        "Conceito holístico de saúde sexual da OMS: Integra o prazer, o bem-estar biopsicossocial e o exercício dos direitos sexuais com autonomia e segurança, distanciando-se do modelo biomédico tradicional puramente focado na patologia e na reprodução mecânica."
    ),
    (
        "O neurobiólogo Robert Sapolsky e outros pesquisadores têm investigado os correlatos neuroendócrinos do apego, da confiança e da intimidade humana. Quais substâncias neuroquímicas atuam de maneira decisiva na mediação dos vínculos afetivos, no apego de longo prazo e na empatia interpessoal?",
        [
            "Ocitocina e vasopressina, que atuam no sistema de recompensa e nas vias límbicas reforçando a vinculação afetiva, a confiança mútua e a proximidade socioafetiva.",
            "Ácido clorídrico e pepsina gástrica, que regulam a contração dos músculos voluntários das pernas.",
            "Ureia e ácido úrico, que estimulam o crescimento dos ossos cranianos durante o sono.",
            "Insulina e glucagon, que coordenam a capacidade de memorização de poesias clássicas.",
            "Hormônio tireoidiano T3 e T4, que controlam exclusivamente a capacidade visual noturna."
        ],
        "A",
        "Neurobiologia do apego e da afetividade: A ocitocina (liberada pelo hipotálamo posterior em momentos de toque, abraço, parto, amamentação e orgasmo) e a vasopressina modulam áreas límbicas como amígdala e núcleo accumbens, atenuando respostas ao estresse e consolidando a fidelidade social e o vínculo interpessoal."
    ),
    (
        "Nas relações abusivas ou tóxicas, a violência psicológica frequentemente precede e acompanha agressões físicas ou sexuais. Qual prática manipuladora consiste em distorcer a realidade, mentir e fazer com que a vítima duvide de sua própria memória, percepção ou sanidade mental?",
        [
            "Gaslighting (manipulação psicológica).",
            "Feedback positivo biológico.",
            "Consentimento entusiástico.",
            "Acolhimento humanizado multiprofissional.",
            "Diálogo assertivo não violento."
        ],
        "A",
        "Mecanismo do gaslighting: Forma insidiosa de abuso emocional em que o agressor nega fatos evidentes, ridiculariza os sentimentos da vítima e descredibiliza seus relatos, minando progressivamente sua autoconfiança e tornando-a dependente e vulnerável."
    ),
    (
        "Em relação aos direitos das pessoas intersexo (indivíduos que nascem com variações congênitas nas características sexuais corporais que não se encaixam nas definições típicas de corpos masculinos ou femininos), qual diretriz bioética tem sido defendida por conselhos de medicina e órgãos de direitos humanos?",
        [
            "Postergar cirurgias genitais estéticas e intervenções hormonais não urgentes até que a própria pessoa tenha idade e discernimento suficientes para participar ativamente da decisão sobre seu corpo e identidade.",
            "Realizar cirurgias mutiladoras imediatas no primeiro dia de vida sem autorização ou necessidade clínica.",
            "Manter as crianças intersexo em isolamento hospitalar permanente sem acesso ao convívio comunitário.",
            "Proibir o registro de nascimento de pessoas intersexo nos cartórios públicos brasileiros.",
            "Obrigar a criança a trocar de nome civil e de escola a cada dois anos."
        ],
        "A",
        "Bioética e integridade corporal em pessoas intersexo: Procedimentos cirúrgicos puramente estéticos e precoces em genitálias atípicas foram historicamente realizados sem consentimento, gerando dor crônica, perda de sensibilidade e disforia futura; hoje, prioriza-se a autonomia corporal do indivíduo."
    ),
    (
        "O conceito de 'masculinidade tóxica' ou 'hegemônica' designa um conjunto de padrões socioculturais que pressionam homens a suprimir emoções, demonstrar agressividade e rejeitar qualquer demonstração de vulnerabilidade. Qual é uma das consequências dessa pressão cultural para a saúde dos próprios homens?",
        [
            "Menor procura por serviços de saúde preventivos, maior incidência de mortes por causas violentas, acidentes, alcoolismo e taxas significativamente mais elevadas de suicídio.",
            "Aumento instantâneo da expectativa de vida média dos homens em vinte anos.",
            "Eliminação total do risco de infartos do miocárdio e acidentes vasculares cerebrais.",
            "Desenvolvimento de ossos três vezes mais resistentes que o aço da construção civil.",
            "Imunidade genética absoluta contra qualquer vírus respiratório ou bacteriano."
        ],
        "A",
        "Impacto da masculinidade hegemônica na saúde masculina: O estigma de que 'homem não adoece' afasta homens do rastreamento preventivo (como cardiologia e urologia) e reprime o sofrimento psíquico, culminando em pior prognóstico médico e alta morbimortalidade por suicídio e violência interpessoal."
    ),
    (
        "Como a educação integral em sexualidade (alinhada às diretrizes da UNESCO e da OMS) impacta comprovadamente a vida e o comportamento dos adolescentes?",
        [
            "Adia o início da atividade sexual, aumenta o uso consistente de métodos contraceptivos e preservativos quando a vida sexual se inicia, reduz as taxas de gravidez não planejada e previne casos de violência e abuso sexual.",
            "Obriga todas as crianças a iniciarem a vida sexual antes dos dez anos de idade.",
            "Provoca a desistência de todos os estudantes de cursar o ensino médio e a faculdade.",
            "Destrói os laços de respeito e afeto existentes entre filhos e pais de família.",
            "Impede as pessoas de praticarem suas crenças religiosas e costumes familiares."
        ],
        "A",
        "Evidências da Educação Integral em Sexualidade: Estudos científicos globais demonstram que acesso a informações cientificamente embasadas desmistifica tabus, fortalece o discernimento crítico dos jovens e estimula práticas de autoproteção e respeito mútuo, desmentindo boatos sobre erotização precoce."
    ),
    (
        "A Lei Maria da Penha (Lei Federal nº 11.340/2006) tipifica cinco formas de violência doméstica e familiar contra a mulher. Dentre elas, o que configura a 'violência sexual' no contexto doméstico e conjugal?",
        [
            "Qualquer conduta que constranja a mulher a presenciar, a manter ou a participar de relação sexual não desejada mediante intimidação, ameaça, coação ou uso da força, inclusive entre pessoas casadas.",
            "A recusa da mulher em cozinhar as refeições nos horários pré-determinados pelo marido.",
            "A discordância pacífica de opiniões políticas em conversas de final de semana.",
            "O hábito de ler livros de ficção literária durante os momentos de folga em casa.",
            "O compartilhamento das despesas da residência de forma igualitária entre o casal."
        ],
        "A",
        "Violência sexual no casamento: Não existe 'débito conjugal'; o casamento ou união estável não outorga posse sobre o corpo do parceiro. Exigir ou forçar atos sexuais sem consentimento dentro do matrimônio configura crime inafiançável de estupro e violência doméstica."
    ),
    (
        "Qual é o impacto da 'dupla jornada' de trabalho e da sobrecarga de cuidados domésticos atribuída historicamente às mulheres sobre sua autonomia e vivência plena da sexualidade?",
        [
            "Gera exaustão física e mental crônica, reduz o tempo de lazer e autocuidado e compromete o bem-estar psicológico e o desejo sexual, perpetuando assimetrias de poder nas relações afetivas.",
            "Aumenta a flexibilidade muscular tornando as mulheres atletas de ponta sem treino esportivo.",
            "Elimina a necessidade de repouso noturno fazendo com que as mulheres não precisem dormir.",
            "Transforma a mulher em líder executiva de empresas multinacionais automaticamente.",
            "Neutraliza a produção de hormônios do estresse como o cortisol e a adrenalina."
        ],
        "A",
        "Sobrecarga de trabalho não remunerado e sexualidade: A desigualdade na divisão do trabalho reprodutivo (cuidado com filhos, idosos e tarefas domésticas) produz estresse crônico e fadiga neuroendócrina, afetando diretamente a resposta sexual, o humor e a equidade nas relações amorosas."
    ),
    (
        "Em relação à diversidade da orientação sexual humana, a Organização Mundial da Saúde (OMS) retirou formalmente a homossexualidade da Classificação Internacional de Doenças (CID) em 17 de maio de 1990. Qual foi o significado científico e ético dessa decisão?",
        [
            "O reconhecimento oficial de que as orientações homossexual e bissexual constituem variações naturais e saudáveis da sexualidade humana, e não transtornos mentais, desvios ou patologias que exijam 'cura'.",
            "A determinação de que todas as pessoas no mundo deveriam se tornar médicos psiquiatras.",
            "A proibição do tratamento de qualquer doença infecciosa em hospitais gerais.",
            "O fechamento de todas as faculdades de psicologia e psiquiatria no território europeu.",
            "A declaração de que a reprodução humana deveria ser suspensa por tempo indeterminado."
        ],
        "A",
        "Despatologização da orientação sexual: A homossexualidade e a bissexualidade são expressões legítimas da diversidade humana; tentativas de reversão sexual ('cura gay') são rechaçadas pelo Conselho Federal de Psicologia (Resolução CFP nº 01/99) por causarem danos psíquicos severos e violarem direitos humanos."
    ),
    (
        "No ciclo da resposta sexual feminina, qual estrutura anatômica exclusiva e densamente inervada do sistema reprodutor tem como função biológica primordial a sensação e a mediação do prazer sexual?",
        [
            "O clitóris (com sua glande externa e extensa rede interna de corpos cavernosos, bulbos do vestíbulo e ramos profundos).",
            "O colo do útero e suas glândulas secretoras de muco espesso.",
            "As fímbrias das tubas uterinas que captam o ovócito na ovulação.",
            "A camada funcional do endométrio que descama durante o fluxo menstrual.",
            "O canal inguinal por onde passam os vasos sanguíneos da coxa."
        ],
        "A",
        "Anatomia funcional do clitóris: Estrutura embriologicamente homóloga ao pênis, formada por mais de 8.000 a 10.000 terminações nervosas sensoriais em sua glande e uma rede erétil tridimensional profunda de até 10 cm que abraça a uretra e a parede vaginal anterior."
    ),
    (
        "O fenômeno do 'cyberbullying' de teor sexual e o vazamento não consensual de fotos ou vídeos íntimos (conhecido pelo termo jurídico de 'divulgação não consentida de conteúdo íntimo' ou 'pornografia de vingança') causam danos devastadores à integridade psíquica de adolescentes. Qual é o enquadramento penal brasileiro para quem pratica essa conduta?",
        [
            "Crime tipificado no Código Penal (Artigo 218-C), com pena de prisão aumentada se o crime for cometido por pessoa que manteve relação íntima de afeto com a vítima ou com o fim de vingança ou humilhação.",
            "Uma infração de trânsito leve punida apenas com advertência verbal sem registro.",
            "Um comportamento elogiável incentivado por órgãos de comunicação social.",
            "Um ato protegido pela liberdade de expressão constitucional que não pode ser julgado.",
            "Uma contravenção penal menor punida exclusivamente com prestação de serviços de jardinagem."
        ],
        "A",
        "Criminalização da divulgação não consensual de intimidade (Art. 218-C do CP): Compartilhar, publicar ou disponibilizar imagens ou vídeos íntimos sem autorização da vítima constitui crime grave contra a dignidade sexual, com causas de aumento de pena quando há quebra de confiança amorosa e contra menores."
    ),
    (
        "A disfunção erétil psicogênica em homens jovens frequentemente decorre da chamada 'ansiedade de desempenho'. Qual mecanismo neurovegetativo explica a falha de ereção peniana quando o indivíduo está sob intenso estresse ou medo de falhar?",
        [
            "A hiperativação do sistema nervoso simpático e a liberação maciça de adrenalina/noradrenalina promovem vasoconstrição das artérias cavernosas e contração do músculo liso trabecular, impedindo o influxo de sangue que depende da via parassimpática e do óxido nítrico.",
            "A falta de oxigênio no cérebro provocada pela digestão acelerada de alimentos gordurosos.",
            "O congelamento imediato do sangue nas artérias coronárias do coração.",
            "A destruição total dos túbulos seminíferos por excesso de glóbulos brancos de defesa.",
            "A produção de insulina pancreática que digere os neurônios motores da coluna espinhal."
        ],
        "A",
        "Fisiologia da ereção e tônus autonômico: A tumescência peniana exige ativação do parassimpático sacral (S2-S4), que libera óxido nítrico (NO) e ativa a guanilato ciclase gerando GMPc e vasodilatação dos sinusoides; o estresse ativa o simpático adrenérgico, colapsando a resposta erétil."
    ),
    (
        "Em adolescentes com dúvidas sobre desenvolvimento corporal, afetividade ou sexualidade, qual é o papel preconizado para os serviços de Atenção Primária à Saúde (Unidades Básicas de Saúde - UBS)?",
        [
            "Oferecer escuta acolhedora, orientações clínicas baseadas em evidências, sigilo médico resguardado, acesso a insumos preventivos e apoio multiprofissional sem constrangimento ou preconceito.",
            "Expulsar os adolescentes do ambiente de saúde e comunicar a polícia sobre suas perguntas.",
            "Obrigar todos os jovens a realizar exames cirúrgicos invasivos antes de responder qualquer dúvida.",
            "Fornecer panfletos punitivos que associem a sexualidade exclusivamente a castigos ou doenças.",
            "Encaminhar os jovens diretamente para internação compulsória em hospitais psiquiátricos."
        ],
        "A",
        "Acolhimento da saúde do adolescente na Atenção Básica: Diretrizes da hebiatria e do Ministério da Saúde orientam a criação de vínculos de confiança e espaços de diálogo livre de tabus, fortalecendo a autonomia, a prevenção de agravos e a saúde integral dos jovens."
    ),
    (
        "Qual é a relação entre a 'autonomia reprodutiva' e a equidade de gênero no desenvolvimento socioeconômico de um país?",
        [
            "Garantir às mulheres o controle sobre seu próprio corpo e fertilidade permite que completem seus estudos, ingressem no mercado de trabalho formal, alcancem independência financeira e reduzam a pobreza geracional.",
            "A autonomia reprodutiva diminui a riqueza das nações por reduzir o número de trabalhadores fabris.",
            "A igualdade de gênero impede o desenvolvimento de indústrias de tecnologia e computação.",
            "O empoderamento feminino é desnecessário porque o Estado deve decidir a quantidade de filhos de cada cidadão.",
            "A liberdade reprodutiva só deve ser concedida a mulheres que possuem diplomas universitários de doutorado."
        ],
        "A",
        "Autonomia corporal e desenvolvimento humano: Relatórios do Fundo de População das Nações Unidas (UNFPA) comprovam que o acesso universal ao planejamento reprodutivo e à igualdade de direitos é motor decisivo para a erradicação da pobreza e o crescimento sustentável."
    ),
    (
        "No campo da bioética, o que significa o conceito de 'vulnerabilidade' no contexto das relações afetivas e sexuais de adolescentes?",
        [
            "Condições individuais, sociais ou relacionais (como imaturidade emocional, dependência econômica, diferenças de idade ou discriminação) que diminuem a capacidade de autodefesa e consentimento pleno, exigindo maior proteção legal.",
            "A facilidade biológica que o corpo dos jovens possui de quebrar ossos durante aulas de educação física.",
            "A incapacidade total dos adolescentes de sentir qualquer tipo de afeto ou carinho pelos pais.",
            "Uma falha no sistema imunológico que atinge exclusivamente estudantes que não tiram notas dez na escola.",
            "A dependência absoluta de aparelhos de ar condicionado para manter a temperatura do corpo estável."
        ],
        "A",
        "Vulnerabilidade e assimetria relacional: A vulnerabilidade decorre de relações assimétricas de poder (como relações entre adultos e menores de idade ou coações institucionais), justificando tipos penais específicos como o estupro de vulnerável (Art. 217-A do CP para menores de 14 anos)."
    ),
    (
        "O que estabelece a Resolução do Conselho Nacional dos Direitos das Crianças e do Adolescente (CONANDA) sobre o enfrentamento da violência sexual contra crianças e adolescentes?",
        [
            "Determina a criação de redes articuladas de proteção integral, escuta especializada e depoimento especial para evitar a revitimização institucional da vítima em processos jurídicos.",
            "Exige que as vítimas de violência sexual prestem depoimentos públicos na televisão todas as semanas.",
            "Determina que os casos de abuso sexual não devam ser investigados para preservar a honra da família do agressor.",
            "Transfere a responsabilidade de investigar os abusos para os próprios estudantes da escola da vítima.",
            "Proíbe médicos e psicólogos de fornecer atendimento terapêutico a crianças vítimas de violência."
        ],
        "A",
        "Depoimento especial e não revitimização (Lei nº 13.431/2017): Garante que a criança ou adolescente relate a violência apenas uma vez, em ambiente acolhedor com profissional capacitado (psicólogo/assistente social), evitando que reviva o trauma em sucessivas audiências."
    ),
    (
        "Como a vivência saudável da afetividade e da sexualidade atua no desenvolvimento psicossocial de um indivíduo ao longo da vida?",
        [
            "Fortalece a autoaceitação, a segurança emocional, a habilidade de estabelecer pactos de cuidado recíproco e a expressão de prazer e ternura, promovendo saúde mental e qualidade de vida integral.",
            "Impede o indivíduo de envelhecer e garante imunidade permanente contra todas as bactérias conhecidas.",
            "Transforma as pessoas em seres puramente racionais incapazes de experimentar tristezas ou alegrias.",
            "Gera a obrigação de viver em silêncio absoluto sem se comunicar com outras pessoas da sociedade.",
            "Aumenta a velocidade de regeneração dos tecidos corporais após queimaduras de terceiro grau."
        ],
        "A",
        "Sexualidade como dimensão da realização humana: A integração harmoniosa entre desejos, limites éticos, afeto e corporeidade sustenta a saúde integral e a capacidade de construir vínculos estáveis e enriquecedores na sociedade."
    ),
    (
        "Por que a 'cultura do cancelamento' e o julgamento moral nas redes sociais sobre escolhas afetivas e comportamentos sexuais privados de pessoas públicas ou anônimas podem ser danosos à saúde coletiva?",
        [
            "Porque estimulam a humilhação pública, o linchamento virtual, o isolamento social e crises de ansiedade/depressão, em vez de fomentar o diálogo educativo, a reflexão ética e a reparação justa.",
            "Porque quebram as fibras de fibra óptica que conduzem o sinal de internet para os computadores.",
            "Porque provocam o derretimento das geleiras polares e aumentam a poluição dos rios urbanos.",
            "Porque eliminam a necessidade de utilizar senhas eletrônicas de segurança nos aparelhos telefônicos.",
            "Porque são ações coordenadas e aprovadas oficialmente pela Organização das Nações Unidas."
        ],
        "A",
        "Danos psíquicos do linchamento virtual: O julgamento inquisitório digital e a desumanização de indivíduos geram sofrimento psicológico extremo, tentativas de autoextermínio e retrocesso no debate público humanizado sobre cidadania e respeito."
    )
]

questoes_dificeis = [
    (
        "Considere a integração neuroendócrina e a neurobiologia da resposta sexual humana. Durante a transição da fase de excitação para o orgasmo, ocorrem alterações dramáticas no balanço autonômico e no circuito de recompensa mesocorticolímbico. Qual padrão de modulação neural central e periférica caracteriza o clímax orgásmico e o período refratário imediatamente subsequente no sistema nervoso humano?",
        [
            "O clímax envolve a ativação coordenada de motoneurônios simpáticos do plexo hipogástrico (T11-L2) e de motoneurônios somáticos do nervo pudendo (S2-S4), disparando contrações rítmicas e sincrônicas da musculatura do assoalho pélvico (isquiocavernoso e bulboesponjoso), acompanhadas de liberação maciça de dopamina e ocitocina no núcleo accumbens; a fase subsequente é marcada pela elevação abrupta de prolactina central e aumento do tônus simpático, mediando a saciedade e o período refratário masculino.",
            "O orgasmo é provocado por uma paralisia completa do córtex pré-frontal gerada pelo acúmulo de glicogênio na retina dos olhos.",
            "A musculatura do assoalho pélvico relaxa permanentemente e o coração para de bater por trinta segundos durante o clímax.",
            "A fase refratária decorre da exaustão total de oxigênio nos alvéolos pulmonares e da queima de todo o sangue circulante.",
            "O sistema nervoso parassimpático destrói todos os receptores de dopamina impedindo novas sinapses por até trinta anos."
        ],
        "A",
        "Neuroanatomia do clímax e reflexo ejaculatório: O clímax depende de aferências sensitivas que ativam o gerador de padrão espinhal lombossacral; a emissão seminal e as contrações musculares rítmicas pélvicas (a cada 0,8 segundos) são coordenadas pelo efluxo simpático e somático pudendo.",
        "Mecanismo da saciedade e refratariedade pós-orgásmica: A desativação transitória da amígdala e do córtex orbitofrontal e a descarga paroxística de dopamina no estriado ventral culminam na secreção hipofisária pulsátil de prolactina; a prolactina exerce feedback negativo central suprimindo o drive dopaminérgico e a receptividade sexual imediata no período de resolução."
    ),
    (
        "A análise sociológica de Michel Foucault em 'História da Sexualidade' (Vontade de Saber) desconstrói a chamada 'hipótese repressiva', demonstrando que, a partir do século XVIII, a sexualidade ocidental não foi simplesmente silenciada, mas submetida a uma 'explosão discursiva' regulatória. Qual é o conceito foucaultiano que descreve os mecanismos de poder disciplinar e estatal exercidos sobre os corpos individuais e a gestão populacional através da sexualidade?",
        [
            "Biopoder (e Biopolítica), no qual o controle social se articula pela anatomopolítica do corpo humano (disciplinarização e vigilância dos corpos individuais) e pela biopolítica da população (gestão da natalidade, morbidade, higiene e reprodução biológica da espécie).",
            "Alienação da mais-valia econômica fabril, onde os trabalhadores trocam suas roupas por horas de descanso no trabalho.",
            "Materialismo dialético das espécies marítimas, no qual os oceanos determinam as leis morais das sociedades industriais.",
            "Solidariedade mecânica das religiões monoteístas, em que os pecados são pesados em balanças de cobre puro.",
            "Teoria do contrato social hobbesiano de submissão do Estado soberano à tirania dos reis feudais medievais."
        ],
        "A",
        "Aparelhos de biopoder e sexualidade em Foucault: O filósofo demonstrou que a sexualidade tornou-se uma engrenagem primária do biopoder no século XIX, dividida entre técnicas disciplinares centradas no corpo individual (anatomopolítica: masturbação infantil, histérica feminina) e regulação de massas populacionais (biopolítica: demografia, controle de DSTs e eugenia).",
        "Dispositivo da sexualidade como produção de verdade: Em vez de mera repressão, a sociedade burguesa exigiu que os indivíduos confessassem seus desejos a médicos, psiquiatras e educadores, convertendo a sexualidade na chave hermenêutica da própria identidade subjetiva moderna."
    ),
    (
        "No âmbito da bioética médica e dos direitos fundamentais da infância, a abordagem clínica de recém-nascidos com anomalias de diferenciação sexual (Diferenças do Desenvolvimento Sexual - DDS / Intersexualidade) sofreu uma profunda reformulação ética a partir do Consenso de Chicago (2006). Qual princípio bioético internacional fundamenta o abandono de cirurgias genitais de redesignação precoce puramente estéticas?",
        [
            "O princípio da Autonomia Progressiva e do Consentimento Futuro (direito à integridade corporal e à identidade sexual aberta), priorizando a preservação da sensibilidade nervosa erétil dos tecidos genitais e o adiamento de cirurgias cosméticas irreversíveis até que o próprio indivíduo possa expressar sua identidade de gênero e consentir.",
            "O princípio do determinismo estético do cirurgião chefe do hospital, que possui o dever de definir o sexo da criança baseado exclusivamente na aparência externa dos tecidos moles.",
            "A exigência de sorteio público nos cartórios de registro civil para decidir qual gênero a criança adotará.",
            "O dever bioético de realizar esterilização química imediata de qualquer recém-nascido com cromossomos sexuais atípicos.",
            "A regra de que apenas juízes de varas criminais federais podem decidir quem tem direito à preservação da vida."
        ],
        "A",
        "Evolução bioética do Consenso de Chicago sobre DDS: Historicamente, o 'protocolo de Money' preconizava a reconstrução genital cirúrgica precoce (< 18 meses) para normalizar a genitália externa e educar a criança de acordo com o sexo atribuído; estudos longitudinais demonstraram altíssimas taxas de dor crônica, insensibilidade sexual, incontinência e incompatibilidade com a identidade de gênero autopercebida.",
        "Preservação do futuro aberto do menor: O modelo atual foca no suporte psicológico multiprofissional, acompanhamento endócrino e manutenção estrita da integridade física; cirurgias precoces são reservadas exclusivamente para emergências médicas funcionais reais (como obstruções urinárias ou risco de perda de sal na hiperplasia adrenal congênita clássica)."
    ),
    (
        "A evolução das teorias sociológicas de gênero encontrou na obra 'Problemas de Gênero' (Gender Trouble), de Judith Butler, um marco revolucionário que reformulou a distinção clássica entre sexo biológico e gênero. Qual é o fundamento central da teoria da 'performatividade de gênero' proposta por Butler?",
        [
            "O gênero não é uma essência interior estável preexistente, mas um efeito produzido pela repetição estilizada e ritualizada de atos corporais, gestos e discursos socialmente sancionados que criam a ilusão retrospectiva de uma substância de gênero natural ou de um sexo biológico puramente objetivo anterior à linguagem.",
            "O gênero é determinado exclusivamente por uma mutação genética no cromossomo 21 que atinge apenas homens cisgênero.",
            "O gênero de uma pessoa é um contrato bancário assinado perante testemunhas que precisa ser renovado anualmente.",
            "Todas as pessoas devem atuar obrigatoriamente como atores de teatro profissional durante o horário de trabalho.",
            "A identidade humana é formada pela absorção de minerais pesados dissolvidos na água potável encanada das cidades."
        ],
        "A",
        "Performatividade como repetição iterativa de normas: Butler demonstra que o gênero não é um 'papel' que se veste conscientemente nem um destino biológico pré-discursivo; ele é continuamente fabricado através de atos normativos repetidos sob coerção social.",
        "Desnaturalização da matriz heteronormativa: A teoria evidencia que a própria categorização do 'sexo biológico' em duas caixas estanques e discretas é filtrada por construções culturais regulatórias prévias, desafiando essencialismos e abrindo espaço para a pluralidade das expressões da condição humana."
    ),
    (
        "O enquadramento jurídico e bioético da dignidade sexual no Brasil sofreu transformações cruciais com a promulgação da Lei nº 12.015/2009 e decisões históricas do Supremo Tribunal Federal (STF). Em relação ao crime de estupro de vulnerável (Artigo 217-A do Código Penal brasileiro), qual é o entendimento consolidado na Súmula 593 do Superior Tribunal de Justiça (STJ)?",
        [
            "O crime de estupro de vulnerável configura-se com a conjunção carnal ou prática de ato libidinoso com menor de 14 anos, sendo irrelevante o consentimento da vítima, sua eventual experiência sexual anterior ou a existência de relacionamento amoroso com o autor da conduta.",
            "O crime só existe se a vítima tiver mais de vinte e cinco anos de idade e for agredida em plena luz do dia em via pública.",
            "O agressor é isento de qualquer penalidade caso afirme que a vítima concordou verbalmente com a relação íntima.",
            "A lei protege exclusivamente menores de três anos de idade, considerando qualquer outra pessoa plenamente responsável.",
            "O consentimento dos pais do agressor anula completamente a tipicidade penal de qualquer crime sexual no Brasil."
        ],
        "A",
        "Presunção absoluta de vulnerabilidade (Súmula 593/STJ): A jurisprudência consolidada dos tribunais superiores estabelece presunção absoluta de incapacidade de consentimento para indivíduos menores de 14 anos; a proteção à integridade e formação biopsicossocial do menor sobrepõe-se a qualquer alegação fática de consentimento ou relacionamento prévio.",
        "Proteção objetiva e indeclinável: Esse rigor legislativo visa blindar crianças e adolescentes contra a exploração, a assimetria geracional de poder e abusos intrafamiliares ou interpessoais, vedando interpretações jurídicas que relativizem a violência sob o argumento de maturidade precoce."
    ),
    (
        "A neurobiologia da vinculação e da empatia humana depende de redes neurais complexas que integram o córtex cerebral e estruturas subcorticais. Qual circuito neural, envolvendo o sistema de neurônios-espelho e a ínsula anterior/córtex cingulado anterior (ACC), permite a uma pessoa experimentar a 'ressonância afetiva' ao perceber o sofrimento ou a vulnerabilidade emocional de outro ser humano?",
        [
            "O circuito fronto-insular-cingulado de empatia (rede de saliência e simulação corporificada), onde neurônios espelho parietais e pré-motores codificam ações observadas, enquanto a ínsula anterior e o ACC mapeiam os estados viscerais e nociceptivos alheios em representações autonômicas corporais próprias.",
            "O córtex visual primário no lobo occipital, que queima calorias para emitir ondas eletromagnéticas de cor verde pelos olhos.",
            "O cerebelo medial, cuja única função é coordenar o cálculo mental de fórmulas trigonométricas durante o sono profundo.",
            "A glândula pineal superior, que secreta insulina para dissolver os ossos da coluna vertebral em momentos de tristeza.",
            "O bulbo raquidiano posterior, que paralisa a circulação sanguínea de todo o corpo para impedir qualquer emoção humana."
        ],
        "A",
        "Bases neurobiológicas da simulação corporificada da empatia: A percepção da dor ou angústia do outro ativa na ínsula anterior e no ACC redes homólogas às ativadas durante a experiência da dor física pessoal (componente afetivo da dor), sustentando a compaixão e a motivação pró-social altruísta.",
        "Regulação inibitória e mentalização (Theory of Mind): Circuitos adicionais no córtex pré-frontal medial e na junção temporoparietal modulam essa ressonância primária, permitindo diferenciar o self do outro e impedindo que o indivíduo seja sobrecarregado por contágio emocional indiferenciado, consolidando o cuidado afetivo maduro."
    ),
    (
        "A Convenção Interamericana para Prevenir, Punir e Erradicar a Violência contra a Mulher (Convenção de Belém do Pará, 1994) e a Convenção da ONU sobre a Eliminação de Todas as Formas de Discriminação contra a Mulher (CEDAW, 1979) constituem os pilares normativos globais de direitos humanos femininos. Qual preceito central dessas convenções vincula a violência de gênero diretamente às relações de desigualdade estrutural de poder entre homens e mulheres?",
        [
            "A violência contra a mulher não é um desvio individual ou patologia biológica isolada de agressores individuais, mas uma manifestação de relações de poder historicamente desiguais entre homens e mulheres, operando como mecanismo social crucial pelo qual as mulheres são forçadas a uma posição subordinada.",
            "A agressão contra mulheres decorre exclusivamente de distúrbios na digestão de proteínas animais nos agressores.",
            "A discriminação de gênero é um fenômeno benéfico que acelera o crescimento econômico e a produtividade nas fábricas.",
            "As convenções internacionais autorizam a aplicação de castigos corporais dentro dos lares desde que não haja testemunhas.",
            "A subordinação das mulheres é um princípio biológico compartilhado por todas as espécies de aves e répteis do planeta."
        ],
        "A",
        "Fundamento estrutural da violência de gênero no direito internacional: A Convenção de Belém do Pará consagrou que a violência física, sexual e psicológica contra mulheres reflete padrões culturais patriarcais arraigados que violam os direitos humanos fundamentais e a dignidade inalienável.",
        "Dever de devida diligência dos Estados signatários: Os Estados têm a obrigação internacional positiva de prevenir, investigar, punir agressores e prestar reparação integral às vítimas, desmantelando a impunidade e garantindo políticas públicas afirmativas de equidade de gênero."
    ),
    (
        "A teoria do apego, desenvolvida inicialmente por John Bowlby e expandida para relacionamentos amorosos adultos por Hazan e Shaver, descreve como os 'modelos operacionais internos' (working models) influenciam a vivência afetiva e a intimidade sexual. Como indivíduos com estilo de 'apego inseguro-evitativo' tipicamente lidam com a intimidade emocional e a vulnerabilidade nas relações íntimas?",
        [
            "Suprimem a expressão de necessidades emocionais, mantêm distância psicológica e hiperautonomia defensiva, e tendem a desvincular o contato sexual do envolvimento afetivo profundo por desconforto com a dependência mútua e medo da perda de controle.",
            "Exigem casamento civil formal no primeiro dia de namoro e passam 24 horas por dia abraçados ao parceiro sem se alimentar.",
            "Apresentam perda total da memória de curto prazo e esquecem o próprio nome após cada conversa íntima.",
            "Tornam-se imediatamente incapazes de andar ou falar e necessitam de internação em UTI hospitalar.",
            "Reagem exclusivamente com alegria radiante e dedicação incondicional aos desejos de qualquer pessoa desconhecida."
        ],
        "A",
        "Dinâmica relacional do apego evitativo adulto: Estruturado na infância diante de cuidadores frios ou rejeitadores, o indivíduo desenvolve a crença nuclear de que os outros são indignos de confiança e de que a vulnerabilidade gera humilhação ou dor.",
        "Repercussões na intimidade e sexualidade: Na vida afetiva madura, adotam estratégias desativadoras do apego, evitando compromissos profundos ou utilizando o sexo puramente recreativo e instrumental para saciar necessidades fisiológicas sem expor seus sentimentos mais autênticos."
    ),
    (
        "Em 2011, o Supremo Tribunal Federal (STF) brasileiro julgou a Ação Direta de Inconstitucionalidade (ADI) 4277 e a Arguição de Descumprimento de Preceito Fundamental (ADPF) 132, reconhecendo a união estável para casais do mesmo sexo. Qual argumento hermenêutico-constitucional central foi utilizado pela Suprema Corte para fundamentar a igualdade plena de direitos civis entre uniões homoafetivas e heteroafetivas?",
        [
            "A interpretação conforme à Constituição do Artigo 226, § 3º, à luz dos princípios fundamentais da dignidade da pessoa humana, da igualdade formal e material, da liberdade de autodeterminação e da proibição constitucional de qualquer discriminação por motivo de sexo ou orientação sexual.",
            "A determinação de que todas as pessoas deveriam obrigatoriamente se casar no prazo máximo de seis meses sob pena de prisão.",
            "O argumento de que o Estado brasileiro não reconhece nenhuma forma de família humana dentro de seu território.",
            "A exigência de que os casais apresentassem testes genéticos de compatibilidade sanguínea antes do casamento.",
            "A consideração de que as uniões civis não possuem nenhum valor patrimonial ou previdenciário perante a legislação."
        ],
        "A",
        "Hermenêutica constitucional na ADI 4277/ADPF 132: O relator Min. Ayres Britto e o plenário do STF firmaram que o conceito de entidade familiar deve ser inclusivo e plural, não podendo o texto constitucional ('união entre homem e mulher') ser interpretado como norma proibitiva ou excludente de outras configurações familiares legítimas.",
        "Consolidação de direitos patrimoniais e sucessórios: A decisão estendeu às uniões homoafetivas os mesmos regimes jurídicos de herança, partilha de bens, previdência social, dependência em planos de saúde e direito à adoção compartilhada, constituindo um marco histórico da cidadania LGBTQIA+ no Brasil."
    ),
    (
        "A fisiopatologia do Transtorno do Desejo Sexual Hipoativo (TDSH) e dos transtornos de excitação envolve o delicado balanço entre os sistemas centrais de excitação e inibição sexual descritos no 'Modelo do Controle Duplo' (Dual Control Model) de Bancroff e Janssen. Qual neuroquímica cerebral medeia, respectivamente, a ativação do Sistema de Excitação Sexual (SES) e a dominância do Sistema de Inibição Sexual (SIS)?",
        [
            "O SES é primariamente impulsionado pela liberação central de dopamina, melanocortinas, noradrenalina e ocitocina no hipotálamo medial e estriado ventral; enquanto o SIS é predominantemente ativado por serotonina (via receptores 5-HT2), opioides endógenos e endocanabinoides, atuando como freio regulador.",
            "O SES depende exclusivamente da ingestão de sódio em excesso e o SIS depende da eliminação total de cálcio pela urina.",
            "O SES é regulado pelo ácido sulfúrico do estômago e o SIS é mediado pelo suor secretado pelas axilas.",
            "Ambos os sistemas são controlados exclusivamente pelo oxigênio expirado durante a respiração ofegante.",
            "O SES não existe no cérebro humano, sendo uma invenção literária de autores de peças de teatro gregas."
        ],
        "A",
        "Fundamentos do Modelo de Controle Duplo: O desejo e a resposta erótica dependem do balanço dinâmico entre estímulos ativadores e mecanismos inibitórios; o excesso de inibição (SIS) gera hipoatividade sexual e aversão, enquanto o déficit inibitório pode propiciar comportamentos de hipersexualidade ou exposição a riscos graves.",
        "Farmacologia clínica associada: Explica por que inibidores seletivos da recaptação de serotonina (ISRSs, como fluoxetina e sertralina) causam com frequência retardo ejaculatório, anorgasmia e perda de libido: o aumento tônico da serotonina na fenda sináptica estimula receptores 5-HT2 centrais que suprimem cronicamente a neurotransmissão dopaminérgica pró-erótica."
    ),
    (
        "A mutilação genital feminina (MGF) é uma violação grave dos direitos humanos de meninas e mulheres que ainda persiste como prática sociocultural tradicional em determinadas regiões do mundo. No tipo III da classificação da OMS (Infibulação), qual intervenção corporal destrutiva é executada e quais são suas sequelas clínicas a longo prazo?",
        [
            "Estreitamento cirúrgico do orifício vaginal pela criação de um selo de cobertura através do corte e aposição dos pequenos e/ou grandes lábios, com ou sem excisão clitoridiana; acarretando infecções urinárias e pélvicas crônicas, retenção menstrual dolorosa (hematocolpo), disfunção sexual severa, fístulas obstétricas e alto risco de morte no parto.",
            "Uma massagem suave realizada nas costas do bebê utilizando óleos essenciais de rosas silvestres.",
            "Um corte de cabelo cerimonial que retira apenas as pontas duplas dos fios durante o aniversário da jovem.",
            "A aplicação de um adesivo plástico colorido sobre a testa da menina para protegê-la do calor do sol.",
            "Uma vacina bacteriana intramuscular aplicada no braço que impede o surgimento de cólicas estomacais."
        ],
        "A",
        "Anatomia e atrocidade da infibulação (Tipo III): Prática de violência de gênero extrema e controle patriarcal da sexualidade que remove tecidos eréteis vitais e cicatriza o introito vaginal em um orifício minúsculo (apenas para passagem lenta de urina e fluxo menstrual).",
        "Tratados internacionais de erradicação: Condenada expressamente pela OMS, UNICEF e tribunais internacionais como tortura e atentado à integridade física, a MGF viola o direito à saúde, à integridade corporal e à vida, exigindo esforços diplomáticos e educacionais globais para sua abolição irrevogável."
    ),
    (
        "A síndrome do estresse pós-traumático (TEPT) desencadeada por violência sexual apresenta particularidades neurobiológicas complexas, marcadas por disfunção no eixo hipotálamo-hipófise-adrenal (HHA) e alterações morfofuncionais em estruturas encefálicas límbicas. Quais modificações volumétricas e funcionais clássicas são documentadas em neuroimagem funcional em vítimas crônicas de trauma sexual?",
        [
            "Hiper-reatividade da amígdala cerebral (gerando hipervigilância e flashbacks intrusivos desregulados), atrofia volumétrica e hipofunção do hipocampo (comprometendo a contextualização e consolidação das memórias) e hipoativação do córtex pré-frontal medial/cíngulo anterior (incapaz de exercer controle inibitório de extinção do medo).",
            "Crescimento excessivo dos ossos do crânio que comprimem o cerebelo contra o palato da boca.",
            "Calcificação total dos nervos ópticos com transformação das células da retina em tecido cartilaginoso.",
            "Desaparecimento completo do estômago por dissolução de sua mucosa protetora através de enzimas biliares.",
            "Paralisia permanente de todos os músculos voluntários dos membros inferiores sem lesão medular."
        ],
        "A",
        "Neurobiologia do trauma sexual: A inundação aguda por glicocorticoides e catecolaminas durante o estupro causa neurotoxicidade por glutamato nos neurônios piramidais hipocampais (reduzindo a neurogênese e o volume hipocampal), fragmentando o arquivamento temporal da memória traumática.",
        "Hiperatividade amigdalar desinibida: Com o hipocampo e o córtex pré-frontal medial hipofuncionais, a amígdala responde a gatilhos sensoriais neutros como ameaças de morte iminente, disparando taquicardia paroxística, dissociação e terror pânico característicos do TEPT crônico."
    ),
    (
        "A Lei nº 13.718/2018 alterou substancialmente o Código Penal brasileiro no tocante aos crimes contra a dignidade sexual. Uma das inovações mais relevantes foi a transformação de todos os crimes contra a dignidade sexual em crimes de ação penal pública incondicionada. Qual é o efeito jurídico prático dessa modificação na proteção às vítimas de violência sexual?",
        [
            "O Ministério Público tem a obrigação legal de instaurar a ação penal e processar o agressor independentemente da representação formal ou do pedido da vítima, impedindo que a vítima sofra pressões familiares ou coações do agressor para desistir da denúncia.",
            "A vítima é obrigada a pagar todos os honorários advocatícios do agressor caso o processo seja julgado procedente.",
            "O processo deve ser julgado obrigatoriamente por um conselho de vizinhos do condomínio onde o crime ocorreu.",
            "O juiz é proibido de ouvir testemunhas ou analisar exames periciais realizados pelo Instituto Médico Legal.",
            "O agressor tem o direito automático de ser perdoado caso realize uma doação em dinheiro para a paróquia local."
        ],
        "A",
        "Ação penal pública incondicionada nos crimes sexuais: Historicamente, a dependência de representação formal da vítima ou de queixa-crime impunha à mulher agredida o peso solitário do processo, propiciando chantagens, violências secundárias e acordos espúrios de impunidade.",
        "Interesse estatal inderrogável na punição: Com a alteração legal de 2018, o Estado assume a titularidade inderrogável da persecução penal perante a gravidade da violação aos direitos humanos, garantindo que o processo penal siga seu curso mesmo diante de tentativas de intimidação do réu contra a vítima."
    ),
    (
        "Em estudos epidemiológicos sobre sexualidade e juventude, o conceito de 'interseccionalidade', formulado originariamente pela jurista Kimberlé Crenshaw, é indispensável para compreender a distribuição desigual de vulnerabilidades. Como a perspectiva interseccional analisa as vivências de violência e acesso à saúde sexual de uma jovem negra e periférica?",
        [
            "Compreende que os marcadores sociais de opressão (como raça, gênero, classe social, orientação sexual e território) não atuam como fatores isolados ou meramente somados, mas interconectam-se de forma estrutural, criando vulnerabilidades singulares e multiplicadas perante a violência e a desassistência pública.",
            "Considera que o único fator determinante na vida humana é o signo astrológico em que a pessoa nasceu no horóscopo.",
            "Afirma que raça e classe social são conceitos puramente imaginários que não produzem nenhum impacto estatístico na saúde.",
            "Determina que pessoas de periferias são naturalmente mais resistentes a infecções virais devido à imunidade genética.",
            "Exclui a influência da história e da economia nas decisões íntimas e na expectativa de vida dos cidadãos."
        ],
        "A",
        "Matriz da interseccionalidade na saúde coletiva: Mulheres negras e periféricas enfrentam concomitantemente o sexismo, o racismo institucional e a carência de equipamentos públicos de saneamento e saúde, resultando em taxas desproporcionalmente maiores de mortalidade materna, violência obstétrica e estupro.",
        "Superação da homogeneização das demandas: Políticas públicas eficientes exigem abandonar o olhar universalizante sobre 'as mulheres' ou 'os jovens', desenvolvendo intervenções equitativas focadas nas populações sob maior sobreposição de opressões estruturais."
    ),
    (
        "O consentimento sexual informado e autônomo requer o preenchimento de critérios bioéticos e cognitivos específicos para ser considerado válido. Qual das seguintes situações anula a validade ética e jurídica do consentimento, tornando o ato sexual uma violação criminosa da dignidade sexual?",
        [
            "O estado de embriaguez profunda ou intoxicação estupefaciente induzida por álcool ou substâncias psicoativas (como no golpe 'boa noite, Cinderela'), em que a pessoa se encontra em estado de sonolência, confusão mental ou incapacidade total de discernimento e resistência física.",
            "O fato de uma pessoa ter mais de trinta anos e possuir diploma de graduação em curso superior reconhecido pelo MEC.",
            "O fato de o ato sexual ser praticado em um quarto de hotel devidamente alugado e pago pelos participantes.",
            "A troca recíproca de mensagens de carinho entre duas pessoas adultas durante as semanas que antecederam o encontro.",
            "A realização voluntária de testes rápidos de HIV e sífilis antes de qualquer aproximação íntima."
        ],
        "A",
        "Vulnerabilidade transitória por intoxicação (Art. 217-A, § 1º do CP): Indivíduos que, por enfermidade, deficiência mental ou ingestão de substâncias (voluntária ou forçada), não possuem a capacidade de oferecer resistência ou de consentir criticamente são considerados vulneráveis perante a lei.",
        "Imperativo do consentimento entusiástico e lúcido: O consentimento real exige lucidez mental, discernimento e capacidade de autogoverno; aproveitar-se da embriaguez ou rebaixamento da consciência do parceiro para praticar atos libidinosos configura crime inafiançável de estupro de vulnerável."
    ),
    (
        "A terapia hormonal cruzada (hormonioterapia de afirmação de gênero) em pessoas transgênero requer acompanhamento médico endocrinológico rigoroso para monitorar a supressão do eixo hormonal endógeno e a indução dos caracteres do gênero afirmativo. No caso de mulheres trans que utilizam terapia estrogênica combinada com antiandrogênios (como valerato de estradiol e ciproterona ou espironolactona), qual parâmetro laboratorial e vascular exige monitoramento constante pelo risco de efeitos adversos graves?",
        [
            "Avaliação periódica do perfil lipídico, função hepática, prolactinemia (risco de prolactinoma) e monitoramento rigoroso de sinais clínicos e laboratoriais de tromboembolismo venoso (TEV), especialmente se houver fatores de risco associados como tabagismo.",
            "Contagem diária de dentes na arcada dentária superior e medição da espessura do esmalte dos molares.",
            "Dosagem exclusiva de cloro na lágrima dos olhos e monitoramento do crescimento dos cabelos das sobrancelhas.",
            "Biópsia cirúrgica semanal do baço para avaliar a concentração de ferro inorgânico livre no sangue.",
            "Exame de densidade dos ossos do ouvido médio através de punção com agulha fina sob anestesia."
        ],
        "A",
        "Farmacodinâmica e riscos da terapia estrogênica afirmativa: O uso de estrogênios em doses terapêuticas estimula a proliferação lactotrófica na adeno-hipófise (podendo induzir hiperprolactinemia e adenomas hipofisários) e altera o perfil hepático de fatores de coagulação.",
        "Manejo seguro com base nas diretrizes da WPATH e Endocrine Society: A via transdérmica de estradiol é preferencial em mulheres trans com comorbidades por contornar a primeira passagem hepática, reduzindo expressivamente o risco trombótico quando comparada ao etinilestradiol (que é proscrito na afirmação de gênero)."
    ),
    (
        "A chamada 'violência obstétrica' constitui uma manifestação grave de violência institucional de gênero praticada no contexto do parto, abortamento ou puerpério. Qual das seguintes práticas médicas ou institucionais é considerada violência obstétrica desnecessária e prejudicial segundo as diretrizes da OMS e do Ministério da Saúde?",
        [
            "A realização rotineira e indiscriminada de episiotomia (corte cirúrgico do períneo sem indicação clínica real), a manobra de Kristeller (pressão forte sobre o fundo uterino) e o isolamento forçado da parturiente sem o direito a acompanhante de sua livre escolha.",
            "A oferta de métodos não farmacológicos de alívio da dor (como banho morno, bola de pilates e massagem lombar).",
            "A garantia do contato pele a pele imediato e ininterrupto entre a mãe e o recém-nascido saudável na primeira hora de vida.",
            "O incentivo à liberdade de posição (deambulação e parto vertical) escolhida pela própria mulher durante o trabalho de parto.",
            "A escuta atenta dos desejos da gestante expressos previamente em seu Plano de Parto individualizado."
        ],
        "A",
        "Desumanização e intervenções iatrogênicas no parto: Procedimentos como a episiotomia de rotina e a manobra de Kristeller foram formalmente proscritos por diretrizes científicas contemporâneas por aumentarem o risco de lacerações perineais severas de 3º e 4º graus, dor crônica, prolapsos pélvicos e traumas psicológicos graves.",
        "Garantia legal do acompanhante (Lei Federal nº 11.108/2005): A presença de acompanhante de escolha da parturiente durante todo o trabalho de parto, parto e pós-parto é direito inegociável, reduzindo intervenções desnecessárias, tempo de internação e índices de depressão pós-parto."
    ),
    (
        "A teoria do 'Duplo Padrão Moral' (Sexual Double Standard) na sociologia analisa a disparidade com que comportamentos sexuais idênticos são julgados socialmente com base no gênero do praticante. Como esse padrão assimétrico tradicionalmente opera na avaliação social da vivência sexual de homens e mulheres?",
        [
            "Recompensa e celebra a multiplicidade de parceiros e a iniciativa sexual masculina como sinal de virilidade, masculinidade e sucesso, enquanto pune, estigmatiza e rotula pejorativamente mulheres com condutas semelhantes como moralmente desvalorizadas ou promíscuas.",
            "Exige que todos os homens permaneçam solteiros até os cinquenta anos e que as mulheres governem as forças armadas.",
            "Determina que homens e mulheres sejam submetidos rigorosamente aos mesmos julgamentos morais sem nenhuma distinção histórica.",
            "Proíbe homens de manterem amizades íntimas e autoriza mulheres a viajarem para outros países sem passaporte.",
            "Elimina a influência da cultura familiar e da religião sobre a conduta individual em todas as nações ocidentais."
        ],
        "A",
        "Dinâmica do Duplo Padrão Moral: Esse mecanismo sociocultural ancora-se na histórica divisão patriarcal entre mulheres 'para casar' e mulheres 'para diversão', estabelecendo uma moralidade hipócrita que confere prestígio à atividade sexual masculina enquanto controla e pune a autonomia corporal e o desejo feminino.",
        "Desconstrução e emancipação: O enfrentamento desse duplo padrão é fundamental para promover a justiça de gênero, superar a culpabilização de vítimas de violência e assegurar que mulheres e homens usufruam de sua sexualidade com idêntica dignidade e sem estigmas punitivos."
    ),
    (
        "A Declaração dos Direitos Sexuais formulada pela Associação Mundial para a Saúde Sexual (WAS - World Association for Sexual Health) em 2014 estabelece 16 direitos sexuais universais. Dentre eles, o 'Direito à Informação Baseada em Evidências Científicas' e o 'Direito ao Prazer Sexual' fundamentam qual diretriz ética para as políticas públicas de saúde e educação?",
        [
            "Que as pessoas têm o direito humano fundamental de receber informações sobre sexualidade que sejam cientificamente precisas e isentas de dogmas morais, e que o prazer sexual (incluindo o autoerotismo e o bem-estar erótico) é uma fonte legítima de realização física e psicológica que deve ser respeitada e promovida.",
            "Que o prazer sexual deve ser proibido por lei em todos os países membros da Organização Mundial da Saúde.",
            "Que todas as pessoas devem ser obrigadas a relatar seus sonhos eróticos aos órgãos do governo federal.",
            "Que a informação científica deve ser substituída exclusivamente por lendas populares transmitidas verbalmente.",
            "Que as políticas de saúde devem tratar a sexualidade exclusivamente como uma falha mecânica do organismo humano."
        ],
        "A",
        "Marco ético da Declaração da WAS: Consagra que o acesso ao conhecimento biológico e relacional embasado na ciência é um direito humano inalienável, combatendo obscurantismos e desinformações que geram discriminação e sofrimento.",
        "Reconhecimento do prazer como dimensão de bem-estar: A superação de visões puramente procriativas ou patologizantes reconhece o prazer e a satisfação sexual como componentes integrantes da qualidade de vida, da saúde mental e dos direitos fundamentais da personalidade."
    ),
    (
        "No desenvolvimento moral humano, o psicólogo Lawrence Kohlberg descreveu três níveis sequenciais (Pré-Convencional, Convencional e Pós-Convencional). De acordo com a teoria de Kohlberg, como um indivíduo que atingiu o nível 'Pós-Convencional' de desenvolvimento moral toma decisões no âmbito da ética sexual e afetiva?",
        [
            "Baseia suas escolhas em princípios éticos universais autônomos, como a dignidade intrínseca da pessoa humana, a equidade, a não maleficência e o consentimento esclarecido, reconhecendo que normas ou convenções sociais vigentes devem ser questionadas e reformuladas se perpetuarem opressão ou sofrimento injusto.",
            "Decide suas atitudes exclusivamente pelo medo imediato de sofrer castigo físico dos pais ou prisão pela polícia.",
            "Obedece cegamente a todas as tradições culturais locais mesmo quando exigem a humilhação pública de minorias indefesas.",
            "Busca apenas satisfazer impulsos biológicos egoístas instantâneos sem considerar nenhuma consequência sobre a vida do outro.",
            "Delega suas decisões íntimas para sorteios de moedas ao ar sem nenhum tipo de reflexão crítica ou racional."
        ],
        "A",
        "Nível Pós-Convencional de raciocínio moral: O indivíduo transcende a moralidade da obediência cega (nível pré-convencional) e a moralidade do conformismo social acrítico à lei e à ordem do grupo (nível convencional), ancorando seu julgamento em princípios de justiça universais e direitos humanos inalienáveis.",
        "Aplicação à ética das relações afetivas: Permite romper com mandatos culturais homofóbicos, machistas ou coercitivos, orientando a vivência interpessoal pelo respeito mútuo incondicional, pelo diálogo empático e pela proteção prioritária à integridade e à dignidade do outro."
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
    q_dificeis = embaralhar_alternativas(questoes_dificeis)

    caminho_final = "content/fundamental-2/8-ano/ciencias/cap-11-dimensoes-sexualidade-humana/ebooks/ef08ci11-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "8º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Vida e evolução"')
    linhas.append('objeto_de_conhecimento: "Dimensões da sexualidade humana"')
    linhas.append("habilidades:")
    linhas.append('  - "EF08CI11"')
    linhas.append('ebook_fonte: "content/fundamental-2/8-ano/ciencias/cap-11-dimensoes-sexualidade-humana/ebooks/ef08ci11.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "sexualidade humana"')
    linhas.append('  - "dimensão biológica"')
    linhas.append('  - "dimensão afetiva"')
    linhas.append('  - "dimensão sociocultural"')
    linhas.append('  - "dimensão ética"')
    linhas.append('  - "consentimento"')
    linhas.append('  - "direitos humanos"')
    linhas.append('  - "diversidade e cidadania"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (BNCC), Ministério da Saúde e OMS"')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: As Dimensões da Sexualidade Humana: Biologia, Ética, Afetividade e Cidadania\n")

    # Básicas (1 a 20)
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for idx, q in enumerate(q_basicas, start=1):
        i = idx
        enunciado, alts, gab, resolucao = q
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI11 | dificuldade: basico | objeto: Dimensões da sexualidade humana -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        for letra, alt in zip(["A", "B", "C", "D", "E"], alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Intermediárias (21 a 40)
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for idx, q in enumerate(q_intermediarias, start=21):
        i = idx
        enunciado, alts, gab, resolucao = q
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI11 | dificuldade: intermediario | objeto: Dimensões da sexualidade humana -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        for letra, alt in zip(["A", "B", "C", "D", "E"], alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Difíceis (41 a 60)
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for idx, q in enumerate(q_dificeis, start=41):
        i = idx
        enunciado, alts, gab, etapa1, etapa2 = q
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI11 | dificuldade: dificil | objeto: Dimensões da sexualidade humana -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        for letra, alt in zip(["A", "B", "C", "D", "E"], alts):
            linhas.append(f"- ({letra}) {alt}")
        
        etapa1_fmt = re.sub(r'^\*{0,2}Etapa 1:?\*{0,2}\s*', '', etapa1).strip()
        etapa2_fmt = re.sub(r'^\*{0,2}Etapa 2:?\*{0,2}\s*', '', etapa2).strip()
        
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}).\n>\n> - **Etapa 1:** {etapa1_fmt}\n>\n> - **Etapa 2:** {etapa2_fmt}\n")

    linhas.append("## Referências\n")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- BRASIL. Estatuto da Criança e do Adolescente (ECA). Lei nº 8.069, de 13 de julho de 1990.")
    linhas.append("- FOUCAULT, Michel. História da Sexualidade I: A Vontade de Saber. Rio de Janeiro: Graal, 1988.")
    linhas.append("- ORGANIZAÇÃO MUNDIAL DA SAÚDE (OMS). Defining Sexual Health: Report of a Technical Consultation on Sexual Health. Genebra: OMS, 2006.")
    linhas.append("- UNESCO. International Technical Guidance on Sexuality Education: An Evidence-Informed Approach. Paris: UNESCO, 2018.\n")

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

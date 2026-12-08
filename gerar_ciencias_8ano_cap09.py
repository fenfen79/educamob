# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Ciências 8º Ano
Capítulo 09: Métodos Contraceptivos, Eficiência e Responsabilidade Compartilhada
Código BNCC: EF08CI09
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis)
"""

import os
import random
import re
import subprocess

questoes_basicas = [
    (
        "Qual é o principal objetivo dos métodos contraceptivos no âmbito da saúde sexual e reprodutiva?",
        [
            "Evitar uma gravidez não planejada através de mecanismos físicos, hormonais, químicos ou cirúrgicos que impedem a fecundação ou a ovulação.",
            "Eliminar completamente a produção de hormônios no corpo masculino e feminino.",
            "Substituir a necessidade de alimentação equilibrada durante a adolescência.",
            "Garantir a cura imediata de qualquer infecção viral ou bacteriana preexistente.",
            "Acelerar o processo de envelhecimento celular das gônadas reprodutivas."
        ],
        "A",
        "Objetivo da contracepção: Os métodos contraceptivos atuam impedindo que o espermatozoide fecunde o ovócito secundário, prevenindo gestações não planejadas e assegurando o livre planejamento reprodutivo."
    ),
    (
        "Dentre os métodos contraceptivos disponíveis, qual é o ÚNICO que oferece simultaneamente prevenção contra a gravidez e proteção eficaz contra Infecções Sexualmente Transmissíveis (ISTs)?",
        [
            "Preservativo (camisinha masculina ou feminina).",
            "Pílula anticoncepcional combinada de uso diário.",
            "Dispositivo Intrauterino (DIU) de cobre.",
            "Implante hormonal subdérmico.",
            "Laqueadura tubária bilateral."
        ],
        "A",
        "Métodos de barreira e prevenção de ISTs: Apenas os preservativos masculino e feminino formam barreira física impermeável contra patógenos (como HIV, HPV, sífilis, herpes e gonorreia), caracterizando o pilar da dupla proteção."
    ),
    (
        "Como funciona basicamente a pílula anticoncepcional oral hormonal combinada?",
        [
            "Fornece doses contínuas de estrogênio e progesterona sintéticos que inibem a liberação de LH e FSH pela hipófise, bloqueando a ovulação.",
            "Destrói fisicamente as paredes internas do útero a cada dose tomada diariamente.",
            "Impede a passagem dos espermatozoides por criar uma tampa de cera sólida no colo uterino.",
            "Aumenta a temperatura corporal para cem graus Celsius neutralizando os gametas.",
            "Faz com que o ovário libere apenas óvulos sem núcleo e sem material genético."
        ],
        "A",
        "Ação dos contraceptivos hormonais combinados: Mantêm níveis hormonais estáveis que exercem feedback negativo sobre o hipotálamo e hipófise, impedindo o pico ovulatório de LH e FSH e inibindo o amadurecimento folicular."
    ),
    (
        "O que representa o 'Índice de Pearl' na avaliação científica dos métodos contraceptivos?",
        [
            "O número de gestações que ocorrem em 100 mulheres que utilizam determinado método durante um ano de exposição.",
            "O valor financeiro em reais cobrado pelas farmácias para cada tipo de anticoncepcional.",
            "O tempo em minutos que um espermatozoide leva para atravessar a vagina.",
            "O percentual de hormônio absorvido pelo estômago durante a digestão da pílula.",
            "O peso em gramas do feto gerado caso ocorra falha contraceptiva."
        ],
        "A",
        "Índice de Pearl: Medida epidemiológica padrão que expressa a taxa de falha de um método contraceptivo (quanto menor o índice de Pearl, maior a eficácia contraceptiva do método)."
    ),
    (
        "Qual é o mecanismo físico e biológico do Dispositivo Intrauterino (DIU) de Cobre?",
        [
            "Libera íons de cobre no ambiente uterino que provocam uma reação inflamatória estéril, tornando o meio tóxico e imobilizante para os espermatozoides.",
            "Libera grandes quantidades de insulina que digerem os gametas masculinos.",
            "Emite pulsos de eletricidade estática que desintegram os óvulos recém-saídos do ovário.",
            "Fecha hermeticamente a vagina impedindo completamente a penetração.",
            "Transforma as tubas uterinas em osso sólido para barrar a fecundação."
        ],
        "A",
        "Ação do DIU de cobre: É um método não hormonal de longa duração (LARC); o cobre gera alterações enzimáticas e inflamatórias locais no endométrio e muco que inviabilizam a motilidade e a sobrevivência dos espermatozoides."
    ),
    (
        "A vasectomia é um procedimento cirúrgico contraceptivo realizado no homem. O que é feito durante essa cirurgia?",
        [
            "Os ductos (ou canais) deferentes são seccionados e bloqueados, impedindo que os espermatozoides cheguem ao líquido seminal ejaculado.",
            "Os testículos são completamente removidos cirurgicamente do saco escrotal.",
            "A uretra e a bexiga são fechadas permanentemente para evitar a saída de qualquer fluido.",
            "O pênis perde a capacidade de ter ereção e de produzir urina normal.",
            "A glândula próstata é retirada para interromper a produção de testosterona."
        ],
        "A",
        "Vasectomia: Consiste no corte e ligadura dos ductos deferentes; o homem continua ejaculando o sêmen (produzido pelas vesículas seminais e próstata) normalmente e mantendo a testosterona, porém o líquido torna-se isento de espermatozoides."
    ),
    (
        "Em que consiste a laqueadura (ligadura) tubária no sistema reprodutor feminino?",
        [
            "Secção e amarração das tubas uterinas, impedindo que o ovócito e os espermatozoides se encontrem para a fecundação.",
            "Extração cirúrgica de ambos os ovários e de toda a vagina.",
            "Costura das paredes do colo do útero impedindo a saída da urina.",
            "Remoção completa dos ossos da bacia para impedir o parto.",
            "Aplicação de um laser que queima todas as glândulas mamárias."
        ],
        "A",
        "Laqueadura tubária: Interrupção mecânica das tubas uterinas (ovidutos); a mulher continua ovulando e mantendo seus ciclos hormonais e menstruações, mas o gameta feminino não tem passagem física para encontrar o espermatozoide."
    ),
    (
        "Por que o método comportamental conhecido como 'tabelinha' (método do calendário) apresenta alta taxa de falha em adolescentes?",
        [
            "Porque os ciclos menstruais na adolescência são frequentemente irregulares devido à imaturidade do eixo hipotálamo-hipófise-ovariano, tornando a previsão da ovulação imprecisa.",
            "Porque as adolescentes não sabem ler calendários nem contar os dias da semana.",
            "Porque a tabelinha exige a ingestão de comprimidos de açúcar altamente tóxicos.",
            "Porque os dias do mês mudam de duração dependendo da temperatura externa do ambiente.",
            "Porque os espermatozoides ganham asas e sobrevoam o sistema reprodutor feminino."
        ],
        "A",
        "Incerteza da tabelinha na adolescência: As variações na duração da fase folicular tornam imprevisível o momento exato da ovulação, expondo a jovem a relações sexuais desprotegidas no período fértil."
    ),
    (
        "O que caracteriza o conceito de 'dupla proteção' preconizado pelo Ministério da Saúde e OMS?",
        [
            "O uso simultâneo de um preservativo (para prevenir ISTs) associado a outro método contraceptivo de alta eficácia (para prevenir gravidez não planejada).",
            "O uso de duas camisinhas masculinas colocadas uma por cima da outra na mesma relação sexual.",
            "A ingestão simultânea de duas pílulas anticoncepcionais de marcas diferentes todos os dias.",
            "A realização de laqueadura combinada com a retirada dos dentes do siso.",
            "O banho duplo com sabonete bactericida antes e depois de cada relação sexual."
        ],
        "A",
        "Dupla proteção: Estratégia de saúde pública que combina a barreira contra patógenos oferecida pelo preservativo com a alta eficácia contraceptiva de métodos como DIUs, implantes ou pílulas."
    ),
    (
        "Qual é a função e o uso correto da 'pílula do dia seguinte' (contracepção oral de emergência)?",
        [
            "Deve ser utilizada exclusivamente em situações de emergência (como falha ou rompimento do preservativo ou violência sexual) para adiar ou inibir a ovulação antes que ela aconteça.",
            "Serve como método contraceptivo rotineiro a ser tomado todos os dias após o café da manhã.",
            "Provoca o aborto de embriões já implantados na parede uterina há vários meses.",
            "Garante proteção total e permanente contra gravidez pelos próximos dez anos.",
            "Funciona como vacina contra o vírus HIV e contra bactérias da gonorreia."
        ],
        "A",
        "Contracepção de emergência: Utiliza dose concentrada de levonorgestrel para retardar o pico de LH e a liberação do ovócito; não possui efeito abortivo caso a implantação já tenha ocorrido e não previne ISTs."
    ),
    (
        "Por que o uso de dois preservativos masculinos sobrepostos (um sobre o outro) NÃO é recomendado pelos profissionais de saúde?",
        [
            "O atrito gerado entre as camadas de látex pode rasgar ou romper ambos os preservativos, anulando sua eficácia protetora.",
            "Porque a borracha dupla sufoca a circulação sanguínea de todo o corpo até a parada cardíaca.",
            "Porque a mistura de dois látex cria gases tóxicos inflamáveis instantâneos.",
            "Porque o Ministério da Saúde proíbe a compra de mais de um preservativo por pessoa.",
            "Porque a segunda camisinha se transforma em hormônio feminino dentro do organismo."
        ],
        "A",
        "Risco de atrito na sobreposição: O atrito direto látex-com-látex durante o ato sexual aumenta exponencialmente o estresse de cisalhamento, provocando ruptura de ambos os preservativos."
    ),
    (
        "O que é o preservativo interno (comumente chamado de camisinha feminina)?",
        [
            "Uma bolsa flexível de nitrilo ou poliuretano introduzida na vagina antes da relação sexual, com um anel interno móvel de fixação e um anel externo que cobre a vulva.",
            "Uma pílula que se dissolve e cria uma película plástica permanente dentro do estômago.",
            "Um anel de metal maciço que fecha o útero por meio de parafusos cirúrgicos.",
            "Um curativo adesivo colado na virilha para atrair os espermatozoides por magnetismo.",
            "Um tubo de vidro que deve ser aquecido a altas temperaturas antes da introdução."
        ],
        "A",
        "Preservativo interno: Método de barreira colocado no canal vaginal que confere autonomia à mulher na prevenção da gravidez e de infecções transmitidas por fluidos ou contato vulvovaginal."
    ),
    (
        "Qual é a principal via de administração e a duração do implante contraceptivo subdérmico?",
        [
            "É inserido sob a pele do braço por profissional capacitado e libera continuamente etonogestrel por até três anos.",
            "É engolido como comprimido efervescente e tem ação durante exatamente vinte e quatro horas.",
            "É injetado na veia jugular a cada semana pelo próprio usuário em casa.",
            "É colado na sola do pé e precisa ser trocado todas as noites antes de dormir.",
            "É inalado por spray nasal durante as refeições principais por cinco dias."
        ],
        "A",
        "Implante subdérmico: Método reversível de longa ação (LARC) altamente eficaz, que inibe a ovulação e espessa o muco cervical de maneira contínua e sem depender da memória diária da usuária."
    ),
    (
        "O que é o coito interrompido e por que ele NÃO é considerado um método contraceptivo seguro?",
        [
            "Consiste na retirada do pênis da vagina antes da ejaculação, sendo falho porque o fluido pré-ejaculatório liberado pelas glândulas bulbouretrais pode conter espermatozoides viáveis.",
            "Consiste em tomar água gelada logo após o sexo, o que congela os gametas masculinos.",
            "Consiste em urinar antes da relação para destruir completamente o sistema reprodutor masculino.",
            "É um método cirúrgico infalível realizado em ambiente hospitalar especializado.",
            "É o método mais recomendado pela OMS por ter taxa de falha rigorosamente igual a zero."
        ],
        "A",
        "Falha do coito interrompido: Além de exigir controle comportamental extremo (difícil no clímax), o líquido pré-ejaculatório das glândulas bulbouretrais pode carrear espermatozoides funcionais residuais presentes na uretra."
    ),
    (
        "Como atua o preservativo masculino na prevenção de gravidez e ISTs?",
        [
            "Retém mecanicamente o sêmen ejaculado em seu reservatório distal, impedindo qualquer contato dos fluidos e espermatozoides com a mucosa vaginal.",
            "Libera antibióticos fortes que matam todas as bactérias do trato gastrointestinal da parceira.",
            "Altera geneticamente os espermatozoides transformando-os em glóbulos brancos de defesa.",
            "Aumenta a absorção de vitaminas lipossolúveis pela pele do pênis durante o ato sexual.",
            "Bloqueia a ovulação da parceira por emissão de calor térmico infravermelho."
        ],
        "A",
        "Mecanismo do preservativo externo: Barreira física impermeável de látex ou poliuretano que impede a troca de secreções genitais e o trânsito de gametas e microrganismos patogênicos."
    ),
    (
        "Por que a responsabilidade sobre a contracepção deve ser compartilhada entre todos os parceiros envolvidos na relação?",
        [
            "Porque a reprodução e as consequências emocionais, sociais e de saúde de uma gravidez ou infecção afetam ambos os envolvidos, superando a visão ultrapassada de que o cuidado cabe apenas à mulher.",
            "Porque as leis brasileiras determinam que apenas os homens podem comprar medicamentos em farmácias.",
            "Porque as mulheres são biologicamente imunes a qualquer complicação reprodutiva ou financeira.",
            "Porque o custo dos métodos contraceptivos deve ser obrigatoriamente pago pelo governo através de impostos sobre automóveis.",
            "Porque somente os homens possuem capacidade cognitiva para calcular os dias férteis do mês."
        ],
        "A",
        "Responsabilidade compartilhada: Princípio ético e social que promove o diálogo, a divisão equitativa dos cuidados com a fertilidade e o respeito à autonomia corporal de cada indivíduo."
    ),
    (
        "Qual é a diferença entre contraceptivos orais combinados e minipílulas?",
        [
            "As pílulas combinadas contêm estrogênio e progestagênio, enquanto as minipílulas contêm exclusivamente progestagênio, sendo indicadas para lactantes e pessoas com contraindicação ao estrogênio.",
            "As combinadas são tomadas por homens e as minipílulas são aplicadas nos olhos das mulheres.",
            "As minipílulas são cem vezes mais fortes que as combinadas e provocam menopausa imediata.",
            "As combinadas só funcionam se engolidas com suco de laranja ácido em jejum absoluto.",
            "A minipílula contém apenas vitaminas minerais sem nenhuma molécula hormonal ativa."
        ],
        "A",
        "Diferença entre pílula combinada e minipílula: A minipílula (apenas progestina) não contém estrogênio, evitando riscos tromboembólicos associados a este último e preservando a produção láctea na amamentação."
    ),
    (
        "O que é o diafragma e como ele deve ser utilizado corretamente?",
        [
            "Uma cúpula flexível de silicone introduzida na vagina antes da relação para cobrir o colo do útero, devendo ser associada a espermicida e mantida por pelo menos 6 horas após o coito.",
            "Um anel plástico colocado no braço que libera antibióticos durante as refeições diárias.",
            "Uma esponja que deve ser engolida duas horas antes de qualquer contato íntimo.",
            "Um dispositivo cirúrgico soldado nas costelas para monitorar a respiração pulmonar.",
            "Um tecido adesivo colado no abdômen para impedir a circulação de sangue no útero."
        ],
        "A",
        "Uso do diafragma: Método de barreira reutilizável que requer medição ginecológica e aplicação de geleia espermicida; deve permanecer no colo uterino por 6 a 8 horas após o ato para garantir a imobilização dos espermatozoides vaginais residuais."
    ),
    (
        "O que acontece com os espermatozoides produzidos nos testículos de um homem que realizou a vasectomia?",
        [
            "Continuam sendo produzidos nos túbulos seminíferos, mas, sem caminho para sair, são reabsorvidos e degradados naturalmente pelo organismo no epidídimo.",
            "Acumulam-se indefinidamente nos testículos até explodirem o saco escrotal após alguns meses.",
            "São desviados diretamente para o estômago através dos vasos linfáticos da coxa.",
            "Transformam-se em urina concentrada que é expelida instantaneamente pela bexiga.",
            "Causam intoxicação grave no cérebro por excesso de material genético masculino."
        ],
        "A",
        "Destino dos espermatozoides pós-vasectomia: O processo de espermatogênese continua; os espermatozoides estagnados nos túbulos epididimários sofrem fagocitose por macrófagos e reabsorção fisiológica natural."
    ),
    (
        "Qual direito é garantido pelo Sistema Único de Saúde (SUS) no Brasil em relação aos métodos contraceptivos?",
        [
            "Acesso gratuito e universal a consultas de planejamento familiar, preservativos masculinos e femininos, pílulas, injetáveis, DIU de cobre e cirurgias de esterilização voluntária.",
            "Distribuição de pílulas apenas para pessoas casadas que possuam mais de três filhos comprovados em cartório.",
            "Cobrança obrigatória de taxas em dinheiro para qualquer fornecimento de preservativos em postos de saúde.",
            "Proibição absoluta de atendimento a jovens e adolescentes sem autorização formal assinada por um juiz.",
            "Obrigatoriedade de realizar cirurgias de laqueadura em todas as mulheres aos vinte anos de idade."
        ],
        "A",
        "Planejamento reprodutivo no SUS: A Lei Federal nº 9.263/1996 e as diretrizes do SUS asseguram a assistência integral à concepção e contracepção com gratuidade de insumos e respeito aos direitos reprodutivos."
    )
]

questoes_intermediarias = [
    (
        "O Índice de Pearl diferencia a 'eficácia com uso perfeito' da 'eficácia com uso típico' de um método contraceptivo. Qual fator explica a discrepância acentuada entre esses dois índices no caso dos anticoncepcionais orais?",
        [
            "Erros humanos na rotina de administração, como esquecimento de tomada do comprimido no horário correto, interações medicamentosas (antibióticos e anticonvulsivantes) e episódios de vômito ou diarreia.",
            "A variação na composição química do plástico do blister onde as pílulas são embaladas.",
            "A mudança nas fases da lua que altera a digestão das proteínas hormonais no estômago.",
            "O fato de a água utilizada para engolir o comprimido neutralizar os esteroides sintéticos.",
            "A perda espontânea da potência do remédio quando exposto ao oxigênio do ar ambiente."
        ],
        "A",
        "Uso perfeito versus uso típico: Em condições ideais de laboratório/ensaio clínico (uso perfeito), a pílula tem taxa de falha inferior a 0,3%; no uso típico diário na vida real, esquecimentos e diarreias elevam a falha para cerca de 7% a 9% ao ano."
    ),
    (
        "Qual é a ação biológica dos progestagênios presentes nos contraceptivos hormonais sobre o muco cervical produzido no colo do útero?",
        [
            "Tornam o muco cervical espesso, viscoso e escasso, criando uma barreira físico-química que bloqueia a ascensão dos espermatozoides em direção à cavidade uterina.",
            "Fluidificam o muco cervical ao ponto de evaporar toda a água do trato reprodutor feminino.",
            "Transformam o muco em uma substância ácida que dissolve os ossos da pelve.",
            "Convertem o muco em alimento hipercalórico que atrai os espermatozoides para o intestino.",
            "Fazem o muco desaparecer completamente, deixando as paredes vaginais totalmente secas e rígidas."
        ],
        "A",
        "Ação progestagênica no muco cervical: O progestagênio mimetiza a fase lútea, impedindo a formação do muco filante e aquoso (típico do pico estrogênico) e estabelecendo uma malha densa de glicoproteínas impenetrável aos espermatozoides."
    ),
    (
        "Em caso de esquecimento da tomada de uma pílula anticoncepcional combinada por mais de 12 horas em relação ao horário habitual, qual é a orientação farmacológica correta segundo os protocolos médicos?",
        [
            "Tomar a pílula esquecida assim que lembrar (mesmo que signifique tomar duas juntas), continuar a cartela normalmente e utilizar preservativo como proteção adicional nos 7 dias subsequentes.",
            "Parar imediatamente de tomar a cartela e aguardar seis meses para iniciar uma nova caixa.",
            "Tomar todas as pílulas restantes da cartela de uma única vez para compensar o erro.",
            "Submeter-se imediatamente a uma cirurgia de lavagem estomacal de emergência em pronto-socorro.",
            "Ingerir dez litros de leite para forçar a absorção acelerada dos hormônios atrasados."
        ],
        "A",
        "Conduta no esquecimento da pílula: O atraso superior a 12 horas pode permitir o escape folicular e ovulação; por isso, toma-se o comprimido imediatamente, segue-se a rotina e adota-se método de barreira por 7 dias contínuos."
    ),
    (
        "Um casal decide utilizar o preservativo masculino como método preventivo. Qual das seguintes condutas representa um ERRO GRAVE de utilização que compromete a integridade do preservativo?",
        [
            "Utilizar lubrificantes à base de vaselina, óleos minerais ou hidratantes corporais oleosos com preservativos de látex.",
            "Apertar a ponta do preservativo (reservatório) ao desenrolá-lo para retirar o ar acumulado.",
            "Colocar o preservativo antes de qualquer contato entre o pênis ereto e a genitália da parceira.",
            "Utilizar lubrificantes aquosos ou à base de silicone próprios para uso íntimo.",
            "Segurar a base do preservativo ao retirar o pênis ainda ereto após a ejaculação."
        ],
        "A",
        "Incompatibilidade de óleos com látex: Derivados de petróleo e óleos quebram as cadeias poliméricas do látex em segundos, causando microperfurações e rupturas mecânicas imediatas durante o coito."
    ),
    (
        "Qual é a diferença funcional fundamental entre o Dispositivo Intrauterino de Cobre e o Sistema Intrauterino (SIU) liberador de Levonorgestrel?",
        [
            "O DIU de cobre atua por citotoxicidade inflamatória local sem liberar hormônios na circulação, enquanto o SIU de levonorgestrel libera progestina localmente, inibindo a proliferação endometrial e espessando o muco.",
            "O DIU de cobre precisa ser trocado a cada semana e o SIU dura cem anos sem necessidade de remoção.",
            "O DIU de cobre impede a ovulação em 100% dos ciclos e o SIU de levonorgestrel funciona apenas como método cirúrgico.",
            "O DIU de cobre destrói os ovários e o SIU de levonorgestrel faz crescer pelos no coração.",
            "O SIU de levonorgestrel é administrado por via oral em comprimidos efervescentes."
        ],
        "A",
        "Comparação entre DIU de cobre e SIU hormonal: O DIU de cobre não afeta o perfil endócrino ovariano sistêmico; já o SIU de levonorgestrel reduz drasticamente o fluxo menstrual por atrofia do endométrio e espessa o muco cervical via ação hormonal local."
    ),
    (
        "Por que a eficácia da contracepção de emergência ('pílula do dia seguinte') diminui significativamente à medida que o tempo após a relação desprotegida aumenta?",
        [
            "Porque se a relação ocorreu próxima à ovulação e o pico de LH já tiver ocorrido ou a fecundação já tiver se consumado, o medicamento não tem capacidade de interromper o processo reprodutivo já iniciado.",
            "Porque as moléculas do remédio evaporam dentro da embalagem plástica se não forem engolidas em cinco minutos.",
            "Porque o estômago cria imunidade contra os hormônios após vinte e quatro horas do coito.",
            "Porque o ovócito engole a pílula e utiliza seus nutrientes para crescer mais rápido.",
            "Porque a gravidez se torna irreversível exatamente três segundos após o término do ato sexual."
        ],
        "A",
        "Janela de ação da contracepção de emergência: O levonorgestrel age atrasando ou inibindo a ruptura folicular; se a ovulação já tiver acontecido e os espermatozoides fecundarem o ovócito na ampola tubária, a pílula não impede a fertilização nem a nidação."
    ),
    (
        "Por que um homem vasectomizado NÃO é considerado imediatamente estéril logo após a conclusão da cirurgia?",
        [
            "Porque ainda existem espermatozoides viáveis armazenados nas porções dos ductos deferentes e nas ampolas distais além do ponto de secção cirúrgica, exigindo espermograma confirmatório com azoospermia.",
            "Porque os testículos continuam enviando espermatozoides através do sangue para a bexiga por vários anos.",
            "Porque a cirurgia só passa a ter efeito biológico após a cicatrização completa da pele das costas.",
            "Porque o homem precisa tomar antibióticos durante três anos para que os canais se fechem.",
            "Porque os ductos deferentes se reconstroem espontaneamente todas as noites durante o sono."
        ],
        "A",
        "Necessidade de espermograma pós-vasectomia: É necessário um intervalo de cerca de 20 a 30 ejaculações (ou cerca de 3 meses) e um espermograma demonstrando azoospermia para assegurar a eliminação completa dos espermatozoides residuais."
    ),
    (
        "A Lei Federal nº 14.443/2022 trouxe importantes alterações na legislação brasileira sobre planejamento familiar e esterilização voluntária (laqueadura e vasectomia). Qual foi uma das principais conquistas dessa nova legislação?",
        [
            "A revogação da exigência de consentimento expresso do cônjuge para a realização da esterilização voluntária e a redução da idade mínima para 21 anos (ou em qualquer idade para quem tem pelo menos dois filhos vivos).",
            "A obrigatoriedade de todas as pessoas realizarem laqueadura aos 18 anos de idade sob pena de prisão.",
            "A proibição definitiva da realização de vasectomias no território brasileiro.",
            "A exigência de autorização formal por escrito de todos os vizinhos do bairro para aprovar a cirurgia.",
            "A exigência de que apenas mulheres com mais de 50 anos possam ter acesso a métodos contraceptivos."
        ],
        "A",
        "Marco legal da Lei nº 14.443/2022: Consolidou a autonomia individual e os direitos reprodutivos, eliminando a dependência de autorização matrimonial para laqueadura ou vasectomia e ampliando o acesso seguro aos procedimentos."
    ),
    (
        "Qual é o impacto do uso de antibióticos de amplo espectro (como rifampicina) e de certos anticonvulsivantes (como carbamazepina e fenitoína) em usuárias de contraceptivos orais combinados?",
        [
            "Induzem a atividade das enzimas do citocromo P450 no fígado, acelerando a degradação metabólica dos hormônios contraceptivos e reduzindo sua concentração sérica, o que pode causar falha contraceptiva.",
            "Aumentam em dez vezes a potência do anticoncepcional, impedindo a mulher de menstruar para sempre.",
            "Transformam o estrogênio em vitamina C solúvel que é eliminada pelo suor.",
            "Paralisam a circulação do sangue no útero provocando necrose estéril dos ovários.",
            "Não exercem qualquer interação farmacológica com nenhum tipo de medicamento no organismo."
        ],
        "A",
        "Interações medicamentosas com anticoncepcionais: Fármacos indutores enzimáticos hepáticos aceleram o clareamento plasmático do etinilestradiol e progestinas, quebrando o feedback inibitório e propiciando escape ovulatório."
    ),
    (
        "Em relação aos métodos de barreira, qual é a principal vantagem do preservativo interno (feminino) em comparação com o preservativo externo (masculino)?",
        [
            "Proporciona maior autonomia à mulher, pode ser colocado com antecedência à relação sexual (não dependendo da ereção peniana) e cobre parte dos órgãos genitais externos (vulva).",
            "Pode ser lavado na máquina de lavar roupas e reutilizado por até dez anos consecutivos.",
            "Elimina a necessidade de fazer exames preventivos de colo uterino para o resto da vida.",
            "É feito de vidro temperado à prova de qualquer tipo de perfuração ou atrito.",
            "Libera doses maciças de testosterona que aumentam a força muscular feminina durante o ato."
        ],
        "A",
        "Vantagens do preservativo interno: Garante protagonismo feminino na autoproteção, dispensa a exigência de colocação imediata no momento da ereção e protege adicionalmente a região perineal e vulvar externa."
    ),
    (
        "Por que o método da temperatura basal corporal não é considerado altamente confiável para evitar a gravidez quando utilizado isoladamente?",
        [
            "Porque o aumento térmico de 0,3 °C a 0,5 °C decorre da elevação de progesterona após a ovulação ter ocorrido, indicando que a janela fértil já se abriu, além de poder ser mascarado por resfriados, estresse ou insônia.",
            "Porque o corpo humano não possui variação de temperatura durante nenhuma fase da vida.",
            "Porque os termômetros clínicos emitem radiação atômica que neutraliza os hormônios da tireoide.",
            "Porque a mulher só tem febre quando está grávida de gêmeos univitelinos.",
            "Porque a temperatura da boca é exatamente idêntica à temperatura do congelador doméstico."
        ],
        "A",
        "Limitações da temperatura basal: O nadir e subsequente elevação térmica são eventos pós-ovulatórios reflexos da ação termogênica da progesterona; como os espermatozoides sobrevivem até 3-5 dias no trato reprodutor feminino, relações antes da subida térmica podem resultar em fecundação."
    ),
    (
        "O anel vaginal contraceptivo é um método hormonal combinado. Como ele é utilizado pela usuária ao longo de um ciclo mensal?",
        [
            "É inserido na vagina e permanece posicionado por 3 semanas consecutivas liberando hormônios; é retirado na quarta semana para a pausa menstrual e substituído por um novo anel após 7 dias.",
            "Deve ser retirado e engolido com água a cada três horas durante o dia.",
            "É costurado cirurgicamente nas paredes do útero em procedimento com anestesia geral.",
            "Deve ser colocado na orelha esquerda como um brinco durante os períodos de ovulação.",
            "Permanece na vagina por dez anos ininterruptos sem necessidade de qualquer pausa ou troca."
        ],
        "A",
        "Manejo do anel vaginal: Feito de copolímero flexível (EVA), libera continuamente etinilestradiol e etonogestrel diretamente pela mucosa vaginal; segue o regime de 21 dias de uso com 7 dias de pausa."
    ),
    (
        "Qual é a conduta preventiva imediata recomendada em caso de violência sexual ou acidente ocupacional com material biológico desprotegido?",
        [
            "Buscar imediatamente um serviço de saúde de emergência do SUS para início da Profilaxia Pós-Exposição (PEP) contra o HIV em até 72 horas, além de contracepção de emergência e profilaxia para outras infecções.",
            "Aguardar trinta dias em casa para verificar se algum sintoma clínico se manifesta espontaneamente.",
            "Fazer uma compressa de água morna na testa e tomar analgésicos comuns sem procurar atendimento.",
            "Realizar exercícios físicos vigorosos para eliminar qualquer vírus pelo suor em vinte minutos.",
            "Tomar banho com vinagre concentrado e não relatar o acontecido aos profissionais de saúde."
        ],
        "A",
        "Protocolo da PEP e contracepção pós-violência: A Profilaxia Pós-Exposição deve ser iniciada idealmente nas primeiras 2 horas e no máximo até 72 horas após a exposição de risco, associada à testagem rápida, vacina/imunoglobulina contra hepatite B, antibióticos preventivos e contracepção de emergência."
    ),
    (
        "Qual das seguintes situações clínicas representa uma contraindicação absoluta (Categoria 4 da OMS) ao uso de contraceptivos hormonais combinados que contenham etinilestradiol?",
        [
            "Histórico pessoal de trombose venosa profunda (TVP), embolia pulmonar ativa ou presença de enxaqueca com aura neurológica focal.",
            "Ter histórico familiar de miopia ou astigmatismo nos olhos.",
            "Praticar caminhadas ao ar livre duas vezes por semana.",
            "Possuir unhas fracas ou cabelos secos causados pelo uso de secador térmico.",
            "Ter tido catapora na infância há mais de dez anos."
        ],
        "A",
        "Contraindicações absolutas aos estrogênios: O etinilestradiol aumenta a síntese hepática de fatores de coagulação (fatores VII, X e fibrinogênio) e reduz a proteína S, elevando drasticamente o risco de trombose em pacientes suscetíveis ou com enxaqueca com aura (risco de AVC isquêmico)."
    ),
    (
        "Os métodos contraceptivos conhecidos como LARCs (Long-Acting Reversible Contraceptives) têm sido fortemente incentivados pela Sociedade Brasileira de Pediatria e pela FEBRASGO para adolescentes. Por que eles são considerados vantajosos para essa faixa etária?",
        [
            "Porque apresentam altíssima eficácia clínica por não dependerem da disciplina diária ou da memória do usuário (evitando esquecimentos comuns de pílulas), além de serem reversíveis e de longa duração.",
            "Porque são os únicos métodos que podem ser comprados em supermercados sem receita médica.",
            "Porque substituem a necessidade de utilizar preservativos em 100% das situações sociais.",
            "Porque transformam a pessoa em estéril permanente sem nenhuma possibilidade de reverter a fertilidade.",
            "Porque são feitos inteiramente de açúcar e carboidratos que melhoram a imunidade celular."
        ],
        "A",
        "Vantagens dos LARCs na adolescência: Incluem o implante subdérmico e os DIUs (cobre e levonorgestrel); como sua eficácia é independente da adesão cotidiana, possuem índices de falha inferiores a 1%, superando o uso imperfeito das pílulas orais."
    ),
    (
        "Como atua a injeção anticoncepcional trimestral no organismo feminino?",
        [
            "Contém acetato de medroxiprogesterona de depósito (DMPA), que é liberado lentamente a partir do músculo, bloqueando a ovulação e mantendo o endométrio atrófico por 3 meses.",
            "Contém células musculares de bovinos que reconstroem as tubas uterinas a cada 90 dias.",
            "Provoca a expulsão instantânea de todos os óvulos já existentes nos ovários.",
            "Injeta água mineral pura que dilui os hormônios da tireoide impedindo a circulação sanguínea.",
            "Elimina a capacidade do estômago de digerir gorduras e açúcares complexos."
        ],
        "A",
        "Mecanismo do injetável trimestral: Dose intramuscular profunda de progestina pura (150 mg de DMPA) que suprime os pulsos de GnRH e o pico de LH, inibindo a foliculogênese por cerca de 12 a 14 semanas."
    ),
    (
        "Qual é o impacto do uso isolado do preservativo masculino no planejamento reprodutivo quando comparado a métodos como o implante ou o DIU, considerando o 'uso típico'?",
        [
            "O preservativo apresenta taxa de falha anual no uso típico de cerca de 13% a 18% devido a rupturas, deslizamentos ou uso inconsistente, motivo pelo qual sua associação com um LARC constitui a melhor prática preventiva.",
            "O preservativo tem índice de falha cem vezes menor que o implante hormonal em qualquer circunstância.",
            "O preservativo é infalível e nunca rompe, independentemente de como é manuseado ou lubrificado.",
            "O uso típico do preservativo masculino nunca resulta em gravidez porque o látex neutraliza o DNA celular.",
            "O implante e o DIU falham em mais de 80% das mulheres devido ao consumo diário de sal de cozinha."
        ],
        "A",
        "Uso típico do preservativo e eficácia combinada: Erros como colocação após o início da penetração, tamanho inadequado, falta de espaço no reservatório ou uso de óleos elevam a falha típica do preservativo a 13-18%, justificando a dupla proteção."
    ),
    (
        "Por que a lavagem vaginal (ducha íntima) com água, sabão ou refrigerante logo após a ejaculação NÃO previne a gravidez e pode ser prejudicial à saúde?",
        [
            "Porque os espermatozoides mais rápidos alcançam o canal cervical e o útero em questão de segundos a poucos minutos após a ejaculação, e as duchas desregulam a microbiota protetora vaginal aumentando o risco de infecções.",
            "Porque os refrigerantes contêm gás que fertiliza os óvulos instantaneamente dentro do útero.",
            "Porque o sabão se transforma em espermatozoides adicionais ao entrar em contato com o sangue.",
            "Porque a água morna congela os tecidos do colo do útero impedindo o fluxo menstrual normal.",
            "Porque a ducha vaginal é um método aprovado pela OMS apenas para mulheres que já tiveram filhos."
        ],
        "A",
        "Ineficácia e riscos das duchas vaginais: A velocidade de progressão dos espermatozoides através do muco cervical ultrapassa a velocidade de qualquer tentativa de lavagem externa; além disso, a pressão da ducha pode empurrar microrganismos para o útero e destruir os lactobacilos protetores (flora de Döderlein)."
    ),
    (
        "O adesivo transdérmico contraceptivo libera estrogênio e progestagênio diretamente através da pele. Como deve ser feita a sua troca periódica?",
        [
            "Aplica-se um novo adesivo a cada semana durante 3 semanas consecutivas (totalizando 21 dias), seguido de uma semana de pausa livre de adesivo para ocorrer a menstruação.",
            "Deve ser colado na testa e trocado a cada trinta minutos durante as aulas escolares.",
            "Coloca-se dez adesivos simultâneos no primeiro dia do ano e nunca mais se retira.",
            "O adesivo deve ser colocado debaixo da língua e dissolvido durante a mastigação dos alimentos.",
            "Aplica-se apenas sobre a sola do pé durante as noites de lua cheia."
        ],
        "A",
        "Regime de troca do adesivo transdérmico: O adesivo libera norelgestromina e etinilestradiol através da derme e capilares; a usuária troca o selo semanalmente por 3 semanas e descansa 7 dias sem adesivo."
    ),
    (
        "O que estabelece o conceito de 'direitos sexuais e direitos reprodutivos' reconhecido internacionalmente em conferências da ONU (como Cairo 1994 e Pequim 1995)?",
        [
            "O direito de todas as pessoas tomarem decisões livres e informadas sobre sua própria sexualidade e reprodução, com acesso universal a métodos contraceptivos, sem discriminação, coerção ou violência.",
            "A obrigação legal de cada família ter exatamente um filho biológico sob pena de sanções econômicas.",
            "A proibição de debater temas relacionados à saúde reprodutiva em escolas e universidades.",
            "A transferência da posse do corpo de cada cidadão para o controle do estado militar.",
            "A determinação de que somente médicos chefes de hospitais podem autorizar o matrimônio civil."
        ],
        "A",
        "Marco dos direitos sexuais e reprodutivos: Consagrados na Conferência do Cairo (1994), asseguram que a decisão de ter ou não filhos, o momento e o espaçamento entre eles constituem direitos humanos fundamentais baseados na autonomia e na igualdade de gênero."
    )
]

questoes_dificeis = [
    (
        "Considere a farmacodinâmica dos contraceptivos hormonais orais combinados (etinilestradiol + levonorgestrel) na regulação do eixo hipotálamo-hipófise-gonadal (HHG). Uma jovem de 19 anos em uso regular do fármaco realiza exames laboratoriais no 14º dia de sua cartela de 21 dias. Quais alterações endócrinas no sangue e no trato reprodutor refletem com exatidão a supressão fisiológica imposta pelo contraceptivo hormonal combinado?",
        [
            "Níveis séricos basais e suprimidos de gonadotrofinas (LH e FSH sem o pico pré-ovulatório), concentração plasmática baixa de estradiol endógeno e de progesterona luteal, acompanhados de endométrio hipotrófico e muco cervical escasso e altamente viscoso.",
            "Picos diários de LH e FSH 10 vezes superiores ao fisiológico, acompanhados de superovulação de múltiplos folículos e espessamento extremo do endométrio.",
            "Ausência total de estrogênio sintético circulante, com hipertrofia folicular bilateral e ovulação espontânea a cada 48 horas.",
            "Conversão do útero em tecido ósseo calcificado sob efeito da inibição da secreção de paratormônio.",
            "Aumento maciço da secreção de prolactina que transforma o muco cervical em leite materno puro."
        ],
        "A",
        "Feedback negativo sobre o eixo HHG: O etinilestradiol suprime predominantemente a secreção hipofisária de FSH, inibindo a seleção e maturação folicular; o progestagênio bloqueia o surto pré-ovulatório de LH disparado pelo hipotálamo, impedindo a ovulação.",
        "Alterações teciduais periféricas: Na ausência do corpo lúteo, a progesterona endógena permanece em níveis residuais; localmente, a exposição contínua ao progestagênio antagoniza o efeito proliferativo estrogênico no endométrio (tornando-o atrófico/não receptivo) e impede a filância do muco cervical, vedando o óstio externo do útero."
    ),
    (
        "A análise biofísica e epidemiológica da taxa de falha dos métodos contraceptivos baseia-se no cálculo do Índice de Pearl, definido matematicamente pela fórmula: IP = (Nº de gestações acidentais x 1200) / (Nº de mulheres no estudo x meses de exposição). Em um ensaio clínico multicêntrico envolvendo 2.000 mulheres que utilizaram determinado método de barreira durante 12 meses completos, foram registradas 60 gestações não planejadas. Qual é o Índice de Pearl desse método e como a OMS classifica essa eficácia?",
        [
            "IP = 3,0 (ou seja, 3 gestações a cada 100 mulheres ao ano), enquadrando o método em eficácia intermediária a boa, necessitando de aconselhamento sobre uso correto e consistente.",
            "IP = 60,0 (ou seja, 60 gestações a cada 100 mulheres ao ano), classificando o método como completamente ineficaz e perigoso.",
            "IP = 0,05 (ou seja, 5 gestações a cada 10.000 mulheres ao ano), superando a eficácia da esterilização cirúrgica definitiva.",
            "IP = 12,0 (ou seja, 12 gestações a cada 100 mulheres ao ano), tornando o método equivalente ao coito interrompido.",
            "IP = 0,00 (isenção absoluta de falhas), indicando perfeição mecânica sem nenhuma vulnerabilidade biológica."
        ],
        "A",
        "Cálculo matemático do Índice de Pearl: IP = (60 x 1200) / (2000 x 12) = 72.000 / 24.000 = 3,0 gestações por 100 mulheres-ano de uso.",
        "Interpretação clínica e epidemiológica: Métodos com IP entre 2 e 5 (como diafragmas ou preservativos com excelente adesão) apresentam boa eficácia teórica, porém inferior aos LARCs (que possuem IP < 1,0); exigem adesão rigorosa a cada relação para mitigar o gap entre uso perfeito e uso típico."
    ),
    (
        "O mecanismo de ação molecular do levonorgestrel administrado na dose de 1,5 mg em tomada única como contracepção de emergência (CE) tem sido objeto de rigorosos estudos farmacológicos e debates bioéticos. Qual é o mecanismo de ação primário comprovado experimentalmente e qual evidência molecular refuta a hipótese de que o levonorgestrel atue como abortivo?",
        [
            "O fármaco bloqueia ou atrasa a onda pré-ovulatória de LH se administrado antes de seu pico, impedindo a ruptura folicular; caso a ovulação já tenha ocorrido e a fecundação acontecido, o levonorgestrel não altera a taxa de implantação embrionária nem afeta o desenvolvimento do blastocisto no endométrio, descartando efeito abortivo.",
            "O medicamento atua ligando-se aos receptores de ocitocina e contraindo o miométrio para expelir mecanicamente o concepto já implantado.",
            "O levonorgestrel destrói as mitocôndrias do embrião recém-implantado através da ativação direta de anticorpos citotóxicos maternos.",
            "A droga dissolve quimicamente a mucosa uterina profunda gerando necrose hemorrágica total e irreversível de toda a pelve.",
            "O composto viaja pelo sangue e quebra o DNA do zigoto já formado através de radicais livres de cloro molecular."
        ],
        "A",
        "Farmacodinâmica da contracepção de emergência pré-ovulatória: A administração do levonorgestrel perturba a pulsatilidade hipotalâmica de GnRH e neutraliza a liberação adeno-hipofisária do surto de LH, impedindo a síntese de prostaglandinas e metaloproteinases necessárias à rotura da parede folicular ovariana.",
        "Refutação científica da ação pós-fertilização: Estudos controlados (in vitro e in vivo pela OMS e FIGO) demonstraram que o levonorgestrel pós-ovulatório não modifica os marcadores moleculares de receptividade endometrial (integrinas αvβ3, mucina-1) nem interrompe a gestação pré ou pós-implantação, não preenchendo critérios farmacológicos de substância abortiva."
    ),
    (
        "O Dispositivo Intrauterino liberador de Levonorgestrel (SIU-LNG) é classificado como um dos métodos contraceptivos mais eficazes da medicina moderna (Índice de Pearl < 0,2). Ao contrário dos contraceptivos orais combinados, a maior parte das usuárias do SIU-LNG mantém seus ciclos ovulatórios normais após o primeiro ano de uso. Qual é a base fisiológica celular que confere altíssima eficácia contraceptiva ao SIU-LNG mesmo com a persistência de ovulações?",
        [
            "A liberação contínua intrauterina de levonorgestrel atua primariamente no microambiente local, induzindo atrofia estromal e epitelial profunda do endométrio (impedindo a nidação) e espessamento impenetrável do muco cervical, associados à inibição da motilidade dos espermatozoides nas tubas uterinas.",
            "O levonorgestrel intrauterino transforma-se em gás cloro que calcifica as tubas uterinas impedindo a respiração celular.",
            "O dispositivo emite vibrações mecânicas constantes que expulsam qualquer célula móvel de dentro do trato reprodutor.",
            "O SIU-LNG atrofia os neurônios do córtex motor cerebral impedindo o ato físico do coito sexual.",
            "O dispositivo causa a produção contínua de pus bacteriano infeccioso que digere quimicamente os gametas masculinos."
        ],
        "A",
        "Efeito parácrino local do levonorgestrel: O SIU libera pequenas doses diárias de LNG diretamente na cavidade endometrial, atingindo concentrações endometriais até 1000 vezes maiores que as plasmáticas, com absorção sistêmica mínima (mantendo a função do eixo HHG e ovulações em até 85% dos ciclos).",
        "Tríade contraceptiva periférica: Provoca decidualização estromal precoce seguida de atrofia glandular endometrial sustentada (endométrio refratário), espessamento imediato do muco cervical com diminuição drástica dos canais de filância e alteração da função ciliar e do fluido tubário, bloqueando a capacitação espermática."
    ),
    (
        "A hemostasia e a coagulação sanguínea sofrem influências expressivas sob o uso de contraceptivos hormonais combinados orais devido aos efeitos hepáticos do etinilestradiol. Qual é o perfil de alterações hemostáticas desencadeado pelo etinilestradiol que eleva o risco relativo de tromboembolismo venoso (TEV) em pacientes predispostas?",
        [
            "Aumento da síntese hepática dos fatores de coagulação II, VII, VIII, X e fibrinogênio, associado à redução dos níveis plasmáticos de anticoagulantes naturais (antitrombina III e proteína S) e resistência adquirida à proteína C ativada.",
            "Destruição imediata de todas as plaquetas circulantes, provocando sangramentos contínuos e hemorragia generalizada.",
            "Diminuição drástica de todos os fatores de coagulação, transformando o sangue em uma solução exclusivamente aquosa.",
            "Bloqueio da produção de hemácias pela medula óssea, reduzindo a viscosidade do sangue a níveis nulos.",
            "Elevação patológica dos níveis de oxigênio dissolvido no plasma que evapora o endotélio vascular."
        ],
        "A",
        "Metabolismo de primeira passagem hepática: O etinilestradiol oral passa pelo sistema porta e atua nos receptores estrogênicos hepáticos, desregulando o balanço hemostático fisiológico.",
        "Mecanismo protrombótico: Ocorre upregulation na transcrição dos fatores pró-coagulantes e downregulation dos inibidores naturais da trombogênese; esse estado de hipercoagulabilidade multiplica o risco de trombose em presença de fatores de risco adicionais como tabagismo, obesidade, mutação do Fator V de Leiden ou idade avançada."
    ),
    (
        "Um paciente do sexo masculino de 34 anos foi submetido a uma vasectomia eletiva bilateral sem intercorrências cirúrgicas. Duas semanas após a cirurgia, ele procura o consultório afirmando que deseja dispensar o uso de preservativo com sua companheira, pois 'a cirurgia já foi concluída e não sente mais dores'. Qual é a orientação médica fundamentada na cinética espermática e na fisiologia do trato reprodutor masculino?",
        [
            "O paciente deve manter o uso consistente de preservativo ou outro método eficaz, pois milhares de espermatozoides viáveis permanecem estocados nas ampolas dos ductos deferentes e vesículas seminais; a liberação para relações desprotegidas requer a realização de espermograma após 3 meses e pelo menos 20 ejaculações, comprovando azoospermia.",
            "O paciente pode dispensar o preservativo imediatamente, pois o corte cirúrgico esteriliza instantaneamente todo o trato genital e desintegra os espermatozoides residuais em 24 horas.",
            "O paciente deve tomar doses diárias de estrogênio para matar os espermatozoides restantes antes de qualquer contato íntimo.",
            "A vasectomia só tem efeito contraceptivo se o homem for submetido a dez sessões de radioterapia escrotal subsequente.",
            "Os espermatozoides residuais saem espontaneamente pela respiração pulmonar após quinze dias da cirurgia."
        ],
        "A",
        "Cinética dos reservatórios espermáticos pós-secção: A ligadura dos ductos deferentes impede apenas o aporte de novos gametas provenientes do epidídimo; o segmento ductal ampular e os fluidos das glândulas anexas ainda abrigam espermatozoides funcionais por semanas.",
        "Critérios laboratoriais de liberação: A ausência total de gametas móveis ou imóveis (azoospermia completa) deve ser atestada laboratorialmente por exame de espermograma centrifugado após um período mínimo de clareamento mecânico por ejaculações repetidas."
    ),
    (
        "Em adolescentes com suspeita de gravidez ou buscando aconselhamento contraceptivo desacompanhados de pais ou responsáveis, como a equipe de saúde deve se posicionar conforme o Código de Ética Médica e o Estatuto da Criança e do Adolescente (ECA)?",
        [
            "O atendimento deve ser prestado de forma integral, humanizada e sob estrito sigilo profissional, garantindo-se a prescrição de métodos contraceptivos adequados caso o adolescente demonstre discernimento, quebrando-se o sigilo estritamente se houver risco iminente de morte, incapacidade total de julgamento ou indícios de violência/abuso sexual.",
            "O profissional de saúde deve expulsar o adolescente do consultório e exigir a presença física dos pais sob ameaça de denúncia judicial.",
            "O sigilo médico não se aplica a menores de 21 anos em nenhuma hipótese na legislação brasileira.",
            "O médico é obrigado por lei a notificar a direção da escola do adolescente antes de prescrever qualquer método contraceptivo.",
            "O adolescente desacompanhado deve ser imediatamente recolhido em abrigo compulsório pelo Conselho Tutelar."
        ],
        "A",
        "Princípios de confidencialidade e autonomia na hebiatria: O Parecer CFM nº 25/2013 e o Artigo 74 do Código de Ética Médica consagram que menores de idade com capacidade de discernimento e juízo crítico têm direito à consulta confidencial e à prescrição contraceptiva.",
        "Exceções legais à quebra de sigilo: A revelação de dados sigilosos aos responsáveis legais só é autorizada quando a não revelação acarretar prejuízo ou risco irreparável à vida e integridade física do próprio adolescente ou de terceiros (como automutilação, risco de suicídio ou vitimização por estupro de vulnerável)."
    ),
    (
        "A interação medicamentosa entre a rifampicina (antibiótico bactericida utilizado no tratamento da tuberculose e hanseníase) e os contraceptivos orais combinados de baixa dosagem constitui um clássico desafio na farmacologia clínica. Qual é o mecanismo enzimático hepático que justifica o uso mandatório de método não hormonal adicional durante o tratamento com rifampicina?",
        [
            "A rifampicina atua como potente agonista do receptor nuclear pregnano X (PXR), induzindo a transcrição hepática da isoenzima CYP3A4 e da glicoproteína-P, acelerando dramaticamente a hidroxilação e a eliminação biliar e renal dos hormônios contraceptivos, reduzindo sua concentração a níveis subterapêuticos.",
            "A rifampicina reage quimicamente no estômago com as pílulas transformando o etinilestradiol em uma molécula de veneno cianídrico.",
            "A rifampicina destrói as vilosidades do intestino delgado impedindo a absorção de qualquer proteína ou água por seis meses.",
            "O antibiótico bloqueia os receptores de estrogênio do cérebro, fazendo com que o hipotálamo libere prolactina pura continuamente.",
            "A rifampicina se liga diretamente às plaquetas no baço e causa dissolução das hemoglobinas sanguíneas."
        ],
        "A",
        "Indução transcricional do complexo citocromo P450: A ligação da rifampicina ao receptor nuclear PXR desencadeia hiperprodução da enzima CYP3A4 nos hepatócitos e enterócitos, elevando a depuração do etinilestradiol e progestagênios.",
        "Falha do feedback negativo: Com a queda abrupta da concentração plasmática dos esteroides abaixo da janela de eficácia, o eixo HHG é desinibido, disparando pulsos de gonadotrofinas e ovulação de escape; recomenda-se método não hormonal (como DIU de cobre ou preservativo)."
    ),
    (
        "No mecanismo molecular da fertilização humana, a capacitação espermática no trato reprodutor feminino e a subsequente reação acrossômica são etapas biofísicas indispensáveis. De que forma o ambiente intrauterino promovido pelo DIU de Cobre atua nesses mecanismos para impedir a concepção?",
        [
            "Os íons Cu²⁺ liberados geram estresse oxidativo severo por espécies reativas de oxigênio (ROS), peroxidando os lipídios polinsaturados da membrana plasmática do espermatozoide, inibindo a fosforilação de tirosinas necessária à hiperativação motora e desregulando o influxo de cálcio exigido na reação acrossômica.",
            "O cobre aquece a cavidade uterina até duzentos graus Celsius, evaporando os espermatozoides antes de chegarem ao endométrio.",
            "Os íons de cobre ligam-se aos flagelos dos espermatozoides convertendo-os em hélices metálicas rígidas que perfuram a bexiga.",
            "O DIU de cobre estimula a produção excessiva de ácido clorídrico pelo endométrio, dissolvendo os ossos do útero.",
            "O metal atrai os espermatozoides por magnetismo permanente, aprisionando-os dentro da estrutura de polietileno do fio guia."
        ],
        "A",
        "Bioquímica da toxicidade do cobre aos gametas: Os íons Cu²⁺ atuam como espermicida direto e mediador inflamatório estéril na cavidade uterina e tubária, induzindo influxo leucocitário e produção de citocinas (TNF-α, interleucinas).",
        "Interferência na função espermática: A peroxidação lipídica induzida pelos íons metálicos compromete a fluidez da membrana acrosomal, depleta os reservatórios de ATP intracelular e bloqueia a fosforilação de proteínas dependente de AMPc, suprimindo o padrão de motilidade hiperativada e impedindo a ligação na zona pelúcida."
    ),
    (
        "Considere a fisiopatologia da síndrome de hiperestimulação ovariana (SHO) e a farmacologia dos agonistas e antagonistas de GnRH no contexto das técnicas de reprodução assistida versus uso de contracepção hormonal de emergência com acetato de ulipristal (AUP). Como o acetato de ulipristal se diferencia farmacologicamente do levonorgestrel na contracepção de emergência?",
        [
            "O ulipristal é um modulador seletivo dos receptores de progesterona (SPRM) com atividade primariamente antagonista; tem a capacidade de inibir a ruptura folicular mesmo após o início da ascensão da onda de LH (janela mais ampla de eficácia até 120 horas), enquanto o levonorgestrel perde sua eficácia uma vez iniciada a elevação do LH.",
            "O ulipristal é um hormônio da tireoide que destrói os ovários de forma cirúrgica e definitiva.",
            "O ulipristal atua apenas nos homens, paralisando a próstata durante o coito sexual desprotegido.",
            "O levonorgestrel age exclusivamente por indução de sangramento menstrual maciço após trinta dias da relação.",
            "Ambas as substâncias são idênticas em fórmula química, tempo de ação, posologia e mecanismo de ação molecular."
        ],
        "A",
        "Mecanismo do Modulador Seletivo de Progesterona (SPRM): O acetato de ulipristal liga-se com alta afinidade ao receptor de progesterona humano, atrasando a maturação folicular e inibindo a ruptura mesmo quando os níveis basais de LH já começaram a subir.",
        "Superioridade cronológica na emergência: Enquanto o levonorgestrel precisa ser administrado antes do início da subida do LH (janela estreita de ~72 horas), o ulipristal mantém capacidade anovulatória até o limiar do pico de LH, sustentando eficácia clínica estável por até 120 horas (5 dias) após a relação desprotegida."
    ),
    (
        "A ocorrência de gravidez ectópica (geralmente tubária) representa uma emergência ginecológica potencialmente fatal. Como os diferentes métodos contraceptivos impactam a taxa absoluta e a proporção relativa de gravidez ectópica caso ocorra falha do método?",
        [
            "Os métodos de alta eficácia (como DIUs e implantes) reduzem drasticamente o risco ABSOLUTO de gravidez ectópica em comparação com mulheres não usuárias; contudo, se ocorrer uma falha rara de concepção na presença de um DIU ou método só de progestina, a proporção RELATIVA de que essa gestação seja ectópica é maior do que na população geral.",
            "O uso de preservativo de látex causa gravidez ectópica em 100% das vezes em que o método falha.",
            "O DIU de cobre desloca cirurgicamente o embrião para o fígado por atração eletrostática.",
            "Mulheres que utilizam pílulas orais combinadas nunca podem desenvolver gestação intra nem extrauterina sob nenhuma condição.",
            "A vasectomia masculina é a principal causa isolada de implantação tubária em mulheres adultas."
        ],
        "A",
        "Risco absoluto versus risco relativo de ectópica: Ao prevenir com quase 100% de sucesso qualquer gestação, métodos altamente eficazes reduzem o número total (absoluto) de gestações ectópicas por milhar de mulheres.",
        "Efeito da progestina e do DIU na motilidade tubária: Progestágenos em microdoses e a presença de inflamação intrauterina local diminuem o peristaltismo das tubas uterinas e a atividade ciliar; se ocorrer fecundação acidental, o trânsito do blastocisto até a cavidade endometrial pode ser lentificado, aumentando a chance relativa de nidação tubária."
    ),
    (
        "Em pacientes do sexo feminino tabagistas com mais de 35 anos de idade, o uso de métodos contraceptivos contendo estrogênio sintético é formalmente contraindicado (Critério de Elegibilidade Médica Categoria 4 da OMS). Qual alteração vascular e metabólica decorre do sinergismo nocivo entre a nicotina/monóxido de carbono e o etinilestradiol?",
        [
            "Disfunção endotelial severa com diminuição da liberação de óxido nítrico, aumento do tônus vascular coronariano e sistêmico, hiperagregação plaquetária e amplificação do estado pró-trombótico hepático, culminando em risco exponencial de infarto agudo do miocárdio e acidente vascular cerebral isquêmico.",
            "Proliferação de bactérias anaeróbias nas artérias carótidas que digerem os glóbulos vermelhos.",
            "Calcificação instantânea dos alvéolos pulmonares tornando impossível a troca de oxigênio pelo sangue.",
            "Aumento da taxa de eliminação de insulina pelos rins, gerando diabetes tipo 1 fulminante em menos de vinte minutos.",
            "Crescimento acelerado de cartilagem nas pálpebras dos olhos provocando fechamento permanente da visão."
        ],
        "A",
        "Patogenia endotelial do tabagismo com estrogênio: Os subprodutos da fumaça do cigarro causam lesão oxidativa direta nas células endoteliais e reduzem a prostaciclina (vasodilatadora e antiagregante), enquanto o etinilestradiol estimula a síntese de fibrinogênio e fatores pró-trombóticos hepáticos.",
        "Risco cardiovascular sinérgico: Essa associação não é meramente aditiva, mas multiplicativa; mulheres >35 anos fumantes em uso de contraceptivo combinado apresentam risco relativo de eventos aterotrombóticos catastróficos até 20 a 40 vezes superior ao de não usuárias não fumantes."
    ),
    (
        "A composição do fluido pré-ejaculatório liberado pelas glândulas bulbouretrais (glândulas de Cowper) durante a excitação sexual masculina e sua relação com a falha do coito interrompido envolvem aspectos anatômicos e miccionais cruciais. Qual dinâmica fisiológica explica o potencial fertilizante desse fluido pré-ejaculatório?",
        [
            "Embora as glândulas bulbouretrais não produzam espermatozoides, a secreção mucosa alcalina que limpa a uretra pode carrear espermatozoides viáveis remanescentes de ejaculações prévias retidos na uretra esponjosa, ou ocorrer escape espermático prévio ao orgasmo durante espasmos musculares involuntários.",
            "As glândulas bulbouretrais são minitestículos acessórios que sintetizam milhões de espermatozoides maduros a cada batimento cardíaco.",
            "O fluido pré-ejaculatório atua digerindo a vagina por meio de enzimas corrosivas que perfuram o peritônio.",
            "A urina alcalina estimula os espermatozoides a realizarem fotossíntese dentro do canal uretral masculino.",
            "Não existe possibilidade biológica de encontrar espermatozoides na uretra após o indivíduo ter urinado."
        ],
        "A",
        "Origem e função da secreção das glândulas de Cowper: O fluido é uma secreção mucosa e transparente rica em glicoproteínas que neutraliza a acidez da urina residual na uretra peniana e lubrifica a glande antes da passagem do sêmen.",
        "Mecanismo de contaminação gamética: Amostras laboratoriais demonstram que em até 30% a 40% dos homens o líquido pré-ejaculatório contém espermatozoides móveis; resíduos viáveis de ejaculações anteriores aderidos às criptas uretrais são carreados pelo fluxo mucoso, desmistificando a suposta segurança do coito interrompido."
    ),
    (
        "O monitoramento do retorno da fertilidade após a suspensão de diferentes métodos contraceptivos reversíveis é um aspecto fundamental no planejamento reprodutivo. Qual método contraceptivo reversível exibe o maior tempo médio documentado para o restabelecimento completo dos ciclos ovulatórios normais e da fertilidade basal após a sua interrupção?",
        [
            "Injetável trimestral de acetato de medroxiprogesterona de depósito (DMPA), cujo retorno da fertilidade pode levar de 9 a 18 meses após a última aplicação devido à depuração lenta dos microcristais armazenados no tecido muscular.",
            "DIU de cobre, que impede a gravidez permanentemente por até quarenta anos após a remoção física do dispositivo.",
            "Preservativo masculino, cujos resíduos de látex permanecem na corrente sanguínea da mulher por doze anos inibindo a hipófise.",
            "Implante subdérmico de etonogestrel, que exige cirurgia de transplante ovariano para restabelecer a fertilidade.",
            "Pílula anticoncepcional combinada de dose ultra-baixa, que bloqueia o DNA ovariano por tempo indeterminado."
        ],
        "A",
        "Farmacocinética do DMPA de depósito: A medroxiprogesterona injetável forma um depósito intramuscular de liberação sustentada; após cessar as aplicações, os níveis séricos decaem de forma lenta e errática, demorando muitos meses para atingir níveis indetectáveis.",
        "Retorno à fertilidade nos demais métodos: Métodos como DIUs (cobre e LNG), pílulas orais e implantes subdérmicos exibem retorno quase imediato da fertilidade (1 a 3 meses após a remoção/suspensão), diferenciando-se nitidamente do atraso prolongado característico do injetável trimestral."
    ),
    (
        "A barreira físico-química do muco cervical sofre variações ultraestruturais dramáticas ao longo do ciclo menstrual normal sob a influência dos esteroides sexuais. Na fase ovulatória típica de um ciclo sem contracepção, quais características biofísicas do muco cervical (avaliadas no teste de Spinnbarkeit e cristalização) facilitam a penetração dos espermatozoides e como os contraceptivos progestogênicos suprimem essa dinâmica?",
        [
            "O pico de estradiol induz produção de muco tipo E (filante, transparente, aquoso, com cristalização em folha de samambaia e canais paralelos de mucina); os progestagênios convertem esse ambiente em muco tipo G (denso, túrgido, opaco, sem cristalização e com rede tridimensional entrecruzada de mucina que bloqueia a ascensão espermática).",
            "O estradiol transforma o muco em uma camada de gordura sólida e o progestagênio converte o muco em vapor d'água puro.",
            "O muco ovulatório é formado exclusivamente por glóbulos vermelhos que alimentam os espermatozoides na cavidade uterina.",
            "Os progestagênios aumentam a temperatura do muco cervical para cem graus Celsius matando os espermatozoides por choque térmico.",
            "O muco cervical só existe durante a menopausa, sendo totalmente ausente em mulheres em idade fértil."
        ],
        "A",
        "Biofísica do muco estrogênico (tipo E): A alta concentração de 17β-estradiol pré-ovulatório hidrata intensamente a mucina cervical (água > 98%), alinhando as micelas de glicoproteínas em canais longitudinais que funcionam como trilhos orientadores para os espermatozoides capacitados.",
        "Modificação induzida por progestina (muco tipo G): O estímulo progestacional (endógeno ou exógeno) contrai as redes de mucina, reduz a hidratação e diminui os íons de sódio e cloreto (impedindo a cristalização arbórea em samambaia); a matriz filamentosa densa retém mecanicamente os espermatozoides no canal endocervical distal."
    ),
    (
        "A eficácia contraceptiva e as repercussões metabólicas dos contraceptivos hormonais combinados podem ser influenciadas pelo peso corporal e pelo índice de massa corporal (IMC) da usuária. No caso do adesivo transdérmico combinado (norelgestromina + etinilestradiol), qual restrição técnica consta nas diretrizes regulatórias e farmacológicas internacionais?",
        [
            "Evidências clínicas demonstraram redução significativa da eficácia contraceptiva e maior índice de falha em mulheres com peso corporal igual ou superior a 90 kg (ou IMC ≥ 30 kg/m²), devido à alteração na biodisponibilidade e distribuição lipídica dos hormônios através do tecido adiposo subcutâneo.",
            "O adesivo é contraindicado em mulheres com peso abaixo de 40 kg por causar obesidade mórbida instantânea.",
            "Mulheres com sobrepeso absorvem cem vezes mais hormônio, o que provoca paralisia das pernas.",
            "O adesivo solta faíscas elétricas quando em contato com peles que possuem mais de 10% de gordura corporal.",
            "A eficácia do adesivo duplica a cada 10 quilos de peso que a usuária ganha durante o uso."
        ],
        "A",
        "Farmacocinética do adesivo e adiposidade: Como as moléculas esteroides são altamente lipofílicas, o excesso de tecido adiposo subcutâneo sequestra e altera a taxa de absorção dérmica contínua dos princípios ativos.",
        "Alerta terapêutico da FDA e EMA: Ensaios clínicos de fase III documentaram que uma proporção substancial das gestações acidentais registradas com o adesivo transdérmico ocorreu em mulheres com peso ≥ 90 kg, recomendando-se métodos de ação prolongada alternativos (como DIU ou implante) para essa população."
    ),
    (
        "A Síndrome do Choque Tóxico (SCT) associada ao uso de métodos de barreira intravaginais (como diafragma, esponja contraceptiva ou capas cervicais) deixados na vagina por tempo excessivo é uma complicação infecciosa grave. Qual é o agente etiológico e a fisiopatologia que desencadeia essa condição quando a barreira permanece além do período recomendado?",
        [
            "Proliferação excessiva de cepas de Staphylococcus aureus produtoras da toxina TSST-1 (Toxin Shock Syndrome Toxin-1), que atua como um superantígeno ligando-se simultaneamente a receptores de linfócitos T e moléculas de MHC de classe II, deflagrando uma tempestade massiva de citocinas inflamatórias (IL-1, TNF-α, IFN-γ) e colapso circulatório.",
            "Infecção por vírus da poliomielite que perfura a mucosa vaginal e destrói as mitocôndrias da medula espinhal.",
            "Multiplicação descontrolada de fungos saprófitas que cristalizam o sangue no interior da veia porta hepática.",
            "Degradação da borracha de silicone do diafragma por vermes intestinais que migram pela corrente sanguínea.",
            "Acúmulo de gás metano produzido pela digestão estomacal que se condensa no colo uterino."
        ],
        "A",
        "Mecanismo do superantígeno estafilocócico: O uso prolongado (> 24 horas contínuas) de barreiras intravaginais propicia estase de fluidos, sangue residual e calor, favorecendo a proliferação aeróbia de S. aureus e síntese da toxina TSST-1.",
        "Tempestade de citocinas e falência multiorgânica: A TSST-1 contorna o processamento antigênico convencional e ativa diretamente até 20% de todos os clones de linfócitos T circulantes, disparando liberação descontrolada de pirógenos e mediadores vasodilatadores, resultando em hipotensão refratária, febre alta, exantema descamativo e choque séptico."
    ),
    (
        "No pós-parto imediato e durante a lactação exclusiva (amamentação), a seleção de métodos contraceptivos requer cuidados fisiológicos específicos para não prejudicar a produção de leite materno nem expor o lactente a esteroides inadequados. Qual das seguintes opções contraceptivas é classificada pela OMS como Categoria 1 (sem restrição de uso) desde as primeiras 48 horas pós-parto, inclusive em lactantes?",
        [
            "Dispositivo Intrauterino (DIU) de cobre ou DIU liberador de levonorgestrel inserido no pós-parto imediato (até 48 horas pós-dequitação) ou métodos com progestina isolada.",
            "Anticoncepcional oral combinado contendo alta dosagem de etinilestradiol iniciado no dia do parto.",
            "Adesivo transdérmico de estrogênio combinado aplicado diretamente sobre o mamilo da mama lactante.",
            "Anel vaginal de estrogênio trocado diariamente durante a primeira semana de amamentação.",
            "Uso exclusivo do método da tabelinha por ser o método de maior confiabilidade na vigência de amenorreia lactacional."
        ],
        "A",
        "Critérios de elegibilidade no puerpério: Os estrogênios sintéticos (etinilestradiol) são contraindicados nas primeiras 6 semanas pós-parto (Categoria 4/3 da OMS) devido à supressão da prolactina e consequente redução do volume de leite, além do alto risco basal de tromboembolismo puerperal.",
        "Segurança dos LARCs e progestagênios: O DIU de cobre não interfere na lactação nem na coagulação; o DIU de LNG e as minipílulas de progestina isolada (desogestrel) não afetam a composição láctea nem o desenvolvimento neonatal, sendo opções de primeira linha no puerpério."
    ),
    (
        "A eficácia do método comportamental da Amenorreia Lactacional (LAM) baseia-se na neuroendocrinologia da amamentação. Para que a LAM seja considerada um método contraceptivo clinicamente confiável (com taxa de eficácia aproximada de 98%), quais são os três critérios rigorosos que devem ser atendidos SIMULTANEAMENTE?",
        [
            "A mulher deve estar em amenorreia pós-parto completa (sem menstruar), em aleitamento materno exclusivo ou predominante em livre demanda (dia e noite, sem intervalos prolongados) e o bebê deve ter menos de 6 meses de vida.",
            "A mãe deve estar amamentando pelo menos uma vez por semana, o bebê deve comer alimentos sólidos e ter menos de 2 anos.",
            "A mulher deve tomar pílulas de açúcar diariamente, não praticar exercícios e usar preservativo apenas aos domingos.",
            "O bebê deve dormir a noite inteira sem mamar durante pelo menos dez horas consecutivas e a mãe ter menstruado normalmente.",
            "A mãe precisa estar consumindo dez litros de café por dia e ter realizado cirurgia de laqueadura previamente."
        ],
        "A",
        "Neuroendocrinologia da LAM: A sucção frequente e vigorosa do mamilo pelo lactente estimula mecano-receptores neurais que ascendem pela medula até o hipotálamo, inibindo a secreção pulsátil de GnRH e elevando a prolactina.",
        "Tríade de critérios obrigatórios da OMS: Se a menstruação retornar, se a frequência de mamadas cair (introdução de mamadeiras/chupetas/papinhas) ou se o bebê ultrapassar os 6 meses de idade, o ritmo pulsátil de GnRH/LH é reativado e a ovulação pode preceder a primeira menstruação em até 50% dos casos."
    ),
    (
        "A esterilização cirúrgica feminina por laqueadura tubária bilateral pode ser executada por diferentes técnicas operatórias (como a técnica de Pomeroy, salpingectomia total bilateral ou aplicação de clipes de Filshie). Em termos de redução do risco oncológico reprodutivo futuro, qual benefício adicional foi evidenciado pela literatura ginecológica contemporânea ao se optar pela salpingectomia bilateral profilática em vez da simples ligadura parcial?",
        [
            "A salpingectomia total bilateral (remoção completa de ambas as tubas uterinas) reduz drasticamente a incidência futura de adenocarcinoma seroso de alto grau de ovário, uma vez que a maioria dessas neoplasias ovarianas tem origem em lesões precursoras originadas nas fímbrias tubárias.",
            "A retirada das tubas impede completamente a formação de qualquer tipo de câncer de pele ou de estômago.",
            "A salpingectomia transforma a mulher em imune a todas as infecções virais respiratórias como gripe e sarampo.",
            "A remoção das tubas faz com que os ovários produzam hormônios masculinos que eliminam o risco de osteoporose na velhice.",
            "A técnica de Pomeroy é obrigatória por lei porque a remoção completa das tubas faz com que o útero pare de receber sangue."
        ],
        "A",
        "Origem fimbrial do carcinoma seroso de alto grau (HGSC): Evidências histopatológicas e moleculares comprovaram que precursores malignos (STIC - Carcinoma Intraepitelial Tubário Seroso) iniciam-se no epitélio das fímbrias distais da tuba uterina e esfoliam para a superfície ovariana.",
        "Salpingectomia profilática com esterilização cirúrgica: A ressecção completa das tubas durante procedimentos de esterilização voluntária não apenas anula a possibilidade de recanalização tubária acidental (reduzindo falha contraceptiva a zero), como também confere redução de até 60% a 80% no risco futuro de câncer de ovário."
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

    caminho_final = "content/fundamental-2/8-ano/ciencias/cap-09-metodos-contraceptivos-prevencao-gravidez/ebooks/ef08ci09-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "8º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Vida e evolução"')
    linhas.append('objeto_de_conhecimento: "Métodos contraceptivos"')
    linhas.append("habilidades:")
    linhas.append('  - "EF08CI09"')
    linhas.append('ebook_fonte: "content/fundamental-2/8-ano/ciencias/cap-09-metodos-contraceptivos-prevencao-gravidez/ebooks/ef08ci09.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "métodos contraceptivos"')
    linhas.append('  - "preservativos"')
    linhas.append('  - "contracepção de barreira"')
    linhas.append('  - "contracepção hormonal"')
    linhas.append('  - "DIU"')
    linhas.append('  - "índice de Pearl"')
    linhas.append('  - "dupla proteção"')
    linhas.append('  - "responsabilidade compartilhada"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (BNCC), Ministério da Saúde e OMS"')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Métodos Contraceptivos, Eficiência e Responsabilidade Compartilhada\n")

    # Básicas (1 a 20)
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for idx, q in enumerate(q_basicas, start=1):
        i = idx
        enunciado, alts, gab, resolucao = q
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI09 | dificuldade: basico | objeto: Métodos contraceptivos -->")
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
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI09 | dificuldade: intermediario | objeto: Métodos contraceptivos -->")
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
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI09 | dificuldade: dificil | objeto: Métodos contraceptivos -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        for letra, alt in zip(["A", "B", "C", "D", "E"], alts):
            linhas.append(f"- ({letra}) {alt}")
        
        etapa1_fmt = re.sub(r'^\*{0,2}Etapa 1:?\*{0,2}\s*', '', etapa1).strip()
        etapa2_fmt = re.sub(r'^\*{0,2}Etapa 2:?\*{0,2}\s*', '', etapa2).strip()
        
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}).\n>\n> - **Etapa 1:** {etapa1_fmt}\n>\n> - **Etapa 2:** {etapa2_fmt}\n")

    linhas.append("## Referências\n")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- BRASIL. Ministério da Saúde. Cadernos de Atenção Básica nº 26: Saúde Sexual e Saúde Reprodutiva. Brasília: Ministério da Saúde, 2013.")
    linhas.append("- FEBRASGO. Federação Brasileira das Associações de Ginecologia e Obstetrícia. Manual de Anticoncepção. São Paulo: FEBRASGO, 2021.")
    linhas.append("- ORGANIZAÇÃO MUNDIAL DA SAÚDE (OMS). Planejamento Familiar: Um Manual Global para Profissionais e Serviços de Saúde. Genebra: OMS/USAID, 2018.")
    linhas.append("- SILVERTHORN, Dee Unglaub. Fisiologia Humana: Uma Abordagem Integrada. 7. ed. Porto Alegre: Artmed, 2017.\n")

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

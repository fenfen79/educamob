# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 50: Biotecnologia Aplicada - Transgênicos, CRISPR e Bioética
Padrão-Ouro Educamob / ENEM e Grandes Vestibulares (15 a 17 anos).
"""

import sys
import os
import subprocess
import difflib

raw_questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20) — 1 passo cognitivo
    # =========================================================================
    {
        "enunciado": "Um organismo geneticamente modificado (OGM) é classificado especificamente como transgênico quando:",
        "correta": "Recebe e expressa de forma estável um ou mais genes provenientes de uma espécie diferente.",
        "distratores": [
            "Passa por mutações somáticas induzidas exclusivamente por radiação ultravioleta natural.",
            "Apresenta seu genoma duplicado espontaneamente por poliploidia durante a polinização.",
            "Perde todos os seus plasmídeos citoplasmáticos após repetidas divisões mitóticas.",
            "É reproduzido por enxertia convencional entre plantas da mesma variedade botânica."
        ],
        "res": "Todo transgênico é um OGM, mas a transgenia caracteriza-se pela inserção de DNA heterólogo (proveniente de espécie distinta da receptora), como o gene bacteriano Cry inserido no milho."
    },
    {
        "enunciado": "As plantas transgênicas conhecidas como cultivares Bt (como o milho Bt e o algodão Bt) expressam uma proteína inseticida natural originária de:",
        "correta": "Bacillus thuringiensis, uma bactéria de solo que produz cristais da toxina Cry.",
        "distratores": [
            "Escherichia coli, que secreta toxinas no leite de cabras clonadas.",
            "Agrobacterium tumefaciens, que sintetiza hormônios estimuladores da raiz.",
            "Saccharomyces cerevisiae, uma levedura modificada para fermentar celulose.",
            "Thermus aquaticus, uma bactéria termófila produtora de DNA polimerase."
        ],
        "res": "A bactéria de solo *Bacillus thuringiensis* sintetiza proteínas cristalinas (toxinas Cry) que provocam lise das células intestinais de lagartas que ingerem o tecido vegetal."
    },
    {
        "enunciado": "A soja transgênica resistente ao glifosato (conhecida como soja Roundup Ready) permite aos agricultores:",
        "correta": "Aplicar o herbicida na lavoura eliminando as plantas daninhas sem causar danos à cultura da soja.",
        "distratores": [
            "Dispensar a irrigação do solo por absorver umidade diretamente do nitrogênio atmosférico.",
            "Produzir grãos de soja enriquecidos com hemoglobina para combater anemias nutricionais.",
            "Acelerar o ciclo reprodutivo completando a maturação em menos de vinte e quatro horas.",
            "Impedir a reprodução sexuada de gafanhotos através de feromônios repelentes."
        ],
        "res": "A soja RR possui uma enzima EPSPS bacteriana insensível ao glifosato; assim, a aplicação do herbicida desseca as plantas daninhas concorrentes sem afetar a lavoura de soja."
    },
    {
        "enunciado": "As células-tronco totipotentes destacam-se na escala biológica de diferenciação porque possuem a capacidade de:",
        "correta": "Originar todos os tecidos do corpo do embrião e também os tecidos dos anexos embrionários (placenta).",
        "distratores": [
            "Formar exclusivamente células do sangue periférico no interior da medula óssea.",
            "Diferenciar-se apenas em neurônios e células gliais do córtex cerebral.",
            "Gerar células musculares estriadas cardíacas sem passar por divisões mitóticas.",
            "Produzir cópias exatas de vírus bacteriófagos por transcrição reversa."
        ],
        "res": "Células totipotentes (como o zigoto e os blastômeros até a fase de mórula inicial) são capazes de formar o organismo completo e a placenta e anexos extraembrionários."
    },
    {
        "enunciado": "As células-tronco embrionárias pluripotentes isoladas do botão embrionário (massa celular interna) do blastocisto podem diferenciar-se em:",
        "correta": "Qualquer tipo celular dos três folhetos germinativos (ectoderme, mesoderme e endoderme), mas não na placenta.",
        "distratores": [
            "Apenas em células da placenta e do cordão umbilical humano.",
            "Exclusivamente em linfócitos B produtores de anticorpos monoclonais.",
            "Somente em gametas funcionais haploides sem sofrer divisão meiótica.",
            "Apenas em hemácias anucleadas que transportam gases respiratórios."
        ],
        "res": "As células pluripotentes da massa celular interna do blastocisto originam todos os tecidos do corpo fetal, porém perderam a competência para formar a placenta e o córion."
    },
    {
        "enunciado": "As células-tronco pluripotentes induzidas (iPSCs), desenvolvidas pela equipe de Shinya Yamanaka, são produzidas por meio de:",
        "correta": "Reprogramação genética de células adultas diferenciadas através da ativação de fatores de transcrição específicos.",
        "distratores": [
            "Destruição cirúrgica de embriões humanos descartados em clínicas de reprodução assistida.",
            "Exposição continuada de células da medula óssea a campos magnéticos intensos.",
            "Fusão química de duas hemácias anucleadas em meio com cloreto de cálcio concentrado.",
            "Transplante direto de mitocôndrias ativas de chimpanzés para fibroblastos humanos."
        ],
        "res": "As iPSCs são criadas reprogramando células somáticas adultas (como fibroblastos da pele) com quatro fatores de transcrição (Oct4, Sox2, Klf4 e c-Myc), revertendo-as à pluripotência sem destruir embriões."
    },
    {
        "enunciado": "Qual é a diferença conceitual e prática entre clonagem reprodutiva e clonagem terapêutica?",
        "correta": "A reprodutiva visa gerar um novo organismo idêntico, enquanto a terapêutica visa obter células-tronco para reparo tecidual.",
        "distratores": [
            "A reprodutiva utiliza apenas bactérias, enquanto a terapêutica só pode ser realizada em vegetais.",
            "A reprodutiva não utiliza núcleos celulares, enquanto a terapêutica depende de fecundação natural.",
            "A reprodutiva gera indivíduos haploides e a terapêutica produz organismos triploides viáveis.",
            "A reprodutiva dispensa o uso de óvulos receptores e a terapêutica utiliza exclusivamente espermatozoides."
        ],
        "res": "Na clonagem reprodutiva, o embrião obtido por SCNT é implantado no útero para gestação; na terapêutica, o blastocisto é cultivado in vitro para colher células-tronco pluripotentes compatíveis."
    },
    {
        "enunciado": "O sistema CRISPR-Cas9 atua naturalmente em bactérias e arqueias desempenhando a função biológica de:",
        "correta": "Sistema imune adaptativo procariótico que reconhece e corta o DNA de vírus invasores (bacteriófagos).",
        "distratores": [
            "Enzima respiratória que realiza a síntese direta de ATP nas cristas mitocondriais.",
            "Hormônio peptídico que orienta a fixação de nitrogênio gasoso nos nódulos radiculares.",
            "Proteína estrutural que constitui as paredes celulares de peptidoglicano em bactérias.",
            "Receptor de membrana que atrai glicose por transporte facilitado em condições de anaerobiose."
        ],
        "res": "CRISPR-Cas é um mecanismo de defesa contra infecções virais: armazena trechos de DNA de fagos anteriores e usa um RNA guia para direcionar a endonuclease Cas9 a clivar o invasor."
    },
    {
        "enunciado": "Na ferramenta molecular de edição gênica CRISPR-Cas9, a especificidade do sítio de corte no DNA alvo é determinada por:",
        "correta": "Uma molécula de RNA guia (sgRNA) complementar à sequência específica do gene que se deseja editar.",
        "distratores": [
            "Um anticorpo monoclonal que identifica pontes de hidrogênio livres no citoplasma.",
            "A concentração de íons de ferro no interior da dupla-hélice durante a interfase.",
            "A temperatura da estufa biológica ajustada exatamente em cinquenta graus Celsius.",
            "A presença obrigatória de fragmentos de Okazaki na fita líder de replicação."
        ],
        "res": "A enzima Cas9 é guiada por uma sequência de 20 nucleotídeos de RNA guia (sgRNA); por pareamento com a fita complementar de DNA, Cas9 posiciona-se no local exato de clivagem."
    },
    {
        "enunciado": "A terapia gênica clássica visa tratar doenças genéticas graves fundamentalmente por meio de:",
        "correta": "Introdução de cópias funcionais de um gene em células do paciente para compensar o alelo defeituoso.",
        "distratores": [
            "Aplicação de antibióticos potentes para destruir todas as mitocôndrias anômalas.",
            "Substituição integral da corrente sanguínea por solução salina tamponada sem hemácias.",
            "Eliminação de todos os fatores de transcrição basais presentes no núcleo das células somáticas.",
            "Congelamento criogênico dos cromossomos para impedir o envelhecimento dos telômeros."
        ],
        "res": "A terapia gênica consiste na inserção de material genético funcional em células de um indivíduo para restaurar a produção de uma proteína ausente ou corrigir uma rota metabólica lesada."
    },
    {
        "enunciado": "A bioética adota quatro princípios fundamentais (propostos por Beauchamp e Childress). O princípio que estabelece o dever de respeitar a capacidade de decisão e escolha do paciente é a:",
        "correta": "Autonomia.",
        "distratores": [
            "Beneficência restrita.",
            "Não maleficência absoluta.",
            "Justiça distributiva.",
            "Paternalismo médico."
        ],
        "res": "A Autonomia assegura a autodeterminação individual, garantindo que o paciente livre e esclarecido tenha poder de consentimento sobre intervenções médicas e genéticas em seu corpo."
    },
    {
        "enunciado": "No Brasil, a instituição colegiada multidisciplinar responsável por avaliar a biossegurança e emitir pareceres técnicos sobre o uso de OGMs é a:",
        "correta": "CTNBio (Comissão Técnica Nacional de Biossegurança).",
        "distratores": [
            "ANVISA (Agência Nacional de Vigilância Sanitária) exclusivamente.",
            "IBAMA (Instituto Brasileiro do Meio Ambiente e dos Recursos Naturais Renováveis).",
            "MEC (Ministério da Educação e Cultura).",
            "OAB (Ordem dos Advogados do Brasil)."
        ],
        "res": "A Lei Federal de Biossegurança nº 11.105/2005 instituiu a CTNBio como a autoridade técnica competente para regular, avaliar riscos e autorizar pesquisas e comercialização de OGMs."
    },
    {
        "enunciado": "O cultivo de lavouras Bt exige a manutenção de áreas de refúgio (compostas por plantas não transgênicas) com o objetivo de:",
        "correta": "Preservar indivíduos de pragas suscetíveis à toxina, retardando a evolução de populações de insetos resistentes.",
        "distratores": [
            "Garantir alimento exclusivo para abelhas polinizadoras sem presença de grãos de pólen.",
            "Fornecer sombra natural para reduzir a temperatura média do dossel da lavoura principal.",
            "Permitir que as plantas transgênicas cruzem entre si sem interferência de polens selvagens.",
            "Aumentar a concentração de herbicida no solo por meio da fixação biológica de nitrogênio."
        ],
        "res": "O refúgio gera insetos homozigotos recessivos suscetíveis ($ss$) que cruzam com eventuais resistentes heterozigotos ($Rs$), gerando descendentes suscetíveis e retardando a resistência."
    },
    {
        "enunciado": "O arroz dourado (Golden Rice) é um clássico vegetal transgênico biofortificado desenvolvido para produzir e acumular nos grãos:",
        "correta": "Beta-caroteno (pró-vitamina A), visando combater a desnutrição e a cegueira infantil.",
        "distratores": [
            "Insulina recombinante humana solúvel para consumo direto na dieta habitual.",
            "Vitamina C purificada para erradicar o escorbuto em regiões litorâneas.",
            "Fator VIII de coagulação para o tratamento doméstico da hemofilia clássica.",
            "Toxina Cry para repelir carunchos nos silos de estocagem de grãos secos."
        ],
        "res": "Pela inserção de genes da rota biossintética de carotenoides, o endosperma do arroz passa a acumular beta-caroteno (cor amarelada/dourada), que no organismo humano é convertido em vitamina A."
    },
    {
        "enunciado": "A ovelha Dolly, nascida em 1996, representou um marco histórico na biotecnologia reprodutiva por ter sido o primeiro:",
        "correta": "Mamífero clonado com sucesso a partir do núcleo de uma célula somática adulta totalmente diferenciada.",
        "distratores": [
            "Animal a receber genes humanos para secreção de vacinas antivirais na saliva.",
            "Ser vivo a ser editado com precisão nucleotídica pela tecnologia de CRISPR-Cas9.",
            "Organismo vertebrado reproduzido assexuadamente por partenogênese estimulada por luz.",
            "Mamífero a sobreviver em ambiente estéril sem apresentar sistema imunológico ativo."
        ],
        "res": "Dolly comprovou que o núcleo de uma célula somática diferenciada de mamífero (célula da glândula mamária) pode ser reprogramado para totipotência, direcionando o desenvolvimento integral."
    },
    {
        "enunciado": "Por que a edição genética de células da linhagem germinativa humana (óvulos, espermatozoides ou embriões) é eticamente condenada pela comunidade científica global?",
        "correta": "Porque as alterações genéticas serão transmitidas permanentemente para todas as gerações futuras sem o consentimento dos descendentes.",
        "distratores": [
            "Porque os espermatozoides modificados perdem a capacidade de nadar no trato genital feminino.",
            "Porque a técnica de CRISPR não consegue clivar fitas de DNA em células que contêm carioteca.",
            "Porque os embriões editados se transformam compulsoriamente em clones da espécie murina.",
            "Porque a legislação brasileira proíbe expressamente o cultivo de qualquer célula in vitro."
        ],
        "res": "A alteração germinativa é hereditária, afeta todo o pool gênico da linhagem e acarreta riscos imprevisíveis (como mutações fora do alvo / off-target) que passam aos descendentes."
    },
    {
        "enunciado": "Na terapia gênica ex vivo, o procedimento adotado com o paciente consiste em:",
        "correta": "Coletar células do próprio paciente, modificá-las geneticamente no laboratório e reimplantá-las no organismo.",
        "distratores": [
            "Injetar vetores virais diretamente na circulação sanguínea para atingir órgãos internos.",
            "Tratar o paciente com quimioterápicos orais para inibir a transcrição de ribossomos.",
            "Submeter o órgão afetado a banhos com enzimas de restrição bacterianas purificadas.",
            "Transplantar medula óssea de doadores geneticamente idênticos sem realizar triagem."
        ],
        "res": "Na abordagem *ex vivo*, as células-alvo (como linfócitos ou células-tronco hematopoiéticas) são retiradas do paciente, corrigidas *in vitro* e reinfundidas, evitando respostas imunes sistêmicas."
    },
    {
        "enunciado": "O princípio da não maleficência na bioética médica e de pesquisa preconiza o dever de:",
        "correta": "Não causar dano intencional ao paciente ou participante e minimizar os riscos de intervenções.",
        "distratores": [
            "Garantir lucros comerciais recordes para os laboratórios fabricantes de transgenes.",
            "Distribuir medicamentos experimentais para a população sem testes clínicos preliminares.",
            "Impor procedimentos cirúrgicos a cidadãos que não concordaram formalmente com o termo.",
            "Priorizar a publicação de artigos científicos em detrimento da integridade física do paciente."
        ],
        "res": "Derivado do aforismo hipocrático *primum non nocere* ('primeiro, não causar dano'), a não maleficência obriga a equipe médica a abster-se de intervenções lesivas desproporcionais."
    },
    {
        "enunciado": "A toxina Cry presente no milho Bt possui alta seletividade biológica, não afetando seres humanos e animais vertebrados, porque:",
        "correta": "Exige pH intestinal alcalino e receptores proteicos específicos encontrados apenas no epitélio intestinal de insetos-alvo.",
        "distratores": [
            "É totalmente destruída pela radiação solar assim que a folha do milho se desenvolve.",
            "Sofre desnaturação térmica permanente quando mastigada por dentes de mamíferos carnívoros.",
            "Liga-se aos ribossomos humanos estimulando a síntese de anticorpos neutralizantes na saliva.",
            "Transforma-se em carboidratos energéticos inócuos na presença de saliva rica em amilase."
        ],
        "res": "Em vertebrados, o estômago ácido (pH 1-2) e as proteases digestivas degradam a proteína Cry como qualquer proteína alimentar; insetos lepidópteros têm intestino alcalino (pH > 9) e receptores específicos."
    },
    {
        "enunciado": "As células-tronco adultas presentes na medula óssea vermelha que dão origem a todas as linhagens de células do sangue são classificadas como:",
        "correta": "Células-tronco multipotentes hematopoiéticas.",
        "distratores": [
            "Células-tronco totipotentes embrionárias.",
            "Células reprodutivas haploides imortais.",
            "Células diferenciadas anucleadas quiescentes.",
            "Células unipotentes exclusivas da cartilagem articular."
        ],
        "res": "São multipotentes porque têm capacidade de gerar múltiplas linhagens restritas a um mesmo tecido/sistema (eritrócitos, leucócitos e plaquetas), mas não originam neurônios ou hepatócitos."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos
    # =========================================================================
    {
        "enunciado": "Após a endonuclease Cas9 clivar as duas fitas da molécula de DNA em um sítio alvo específico, a maquinaria celular de reparo por junção de pontas não homólogas (NHEJ) geralmente resulta em:",
        "correta": "Pequenas inserções ou deleções aleatórias de bases que quebram o quadro de leitura, provocando o nocaute (inativação) do gene.",
        "distratores": [
            "A incorporação de cópias perfeitas de promotores de RNA ribossômico nos telômeros.",
            "A restauração sem erros da sequência com duplicação do número de centrômeros celulares.",
            "A conversão do cromossomo fraturado em um plasmídeo bacteriano circular autônomo.",
            "O silenciamento epigenético de todos os genes vizinhos por metilação em ilhas CpG."
        ],
        "res": "A via NHEJ é propensa a erros: religa as pontas clivadas introduzindo pequenas deleções ou inserções (indels), gerando frameshift ou stop códons que silenciam o gene-alvo (knockout)."
    },
    {
        "enunciado": "Por outro lado, quando os cientistas fornecem à célula uma molécula de DNA doadora contendo a sequência desejada flanqueada por braços de homologia, o reparo ocorre por:",
        "correta": "Recombinação homóloga (HDR), permitindo a edição gênica precisa com inserção ou correção da sequência específica.",
        "distratores": [
            "Degradação lisossômica imediata de todo o cromossomo nuclear portador da quebra.",
            "Transdução viral mediada por bacteriófagos líticos no interior do carioplasma.",
            "Desnaturação térmica reversa dos desoxirribonucleotídeos das extremidades quebradas.",
            "Formação compulsiva de pontes de hidrogênio entre as histonas e a membrana nuclear."
        ],
        "res": "A via HDR (reparo dirigido por homologia) utiliza a fita molde doadora homóloga para copiar a sequência corrigida para o sítio da quebra, possibilitando correções cirúrgicas de mutações (knock-in)."
    },
    {
        "enunciado": "Para que a endonuclease Cas9 de Streptococcus pyogenes reconheça e clive o DNA alvo guiada pelo sgRNA, qual motivo de sequência adjacente ao próto-espaçador (PAM) deve estar presente no DNA da célula receptora?",
        "correta": "A sequência conservada 5'-NGG-3' situada imediatamente após a região homóloga ao RNA guia.",
        "distratores": [
            "Uma sequência TATA box localizada a montante do primeiro íntron do gene celular.",
            "Uma repetição terminal telomérica rica exclusivamente em pares de uracila metilada.",
            "Um sítio palindrômico de restrição com exatamente doze pares de bases purínicas.",
            "Uma cauda de poli-adenina contendo mais de duzentos nucleotídeos de fita simples."
        ],
        "res": "Cas9 só se ancora e abre a dupla-hélice se identificar o motivo PAM (5'-NGG-3' para *S. pyogenes*). Se a PAM estiver ausente, Cas9 não cliva, mesmo havendo complementaridade total com o guia."
    },
    {
        "enunciado": "Em um ensaio clínico de terapia celular para tratamento de infarto agudo do miocárdio, o uso de iPSCs derivadas da pele do próprio paciente apresenta como principal vantagem imunológica sobre células embrionárias de doadores:",
        "correta": "A completa compatibilidade imunológica (autóloga), eliminando o risco de rejeição e a necessidade de drogas imunossupressoras.",
        "distratores": [
            "A ausência de mitocôndrias ativas, o que reduz o consumo de oxigênio pelo miocárdio lesionado.",
            "A imunidade congênita contra qualquer infecção viral por superexpressão de linfócitos T.",
            "A capacidade de sintetizar hemoglobina diretamente no citoplasma das fibras musculares.",
            "O término antecipado do ciclo mitótico por apoptose de todas as células regeneradas."
        ],
        "res": "Sendo derivadas do próprio paciente, as iPSCs expressam os mesmos antígenos do complexo maior de histocompatibilidade (MHC/HLA), evitando a rejeição e a imunossupressão crônica."
    },
    {
        "enunciado": "A principal preocupação oncológica associada ao uso terapêutico de iPSCs e de células-tronco embrionárias em medicina regenerativa é o risco de:",
        "correta": "Formação de teratomas (tumores com múltiplos tipos de tecidos) devido à elevada capacidade proliferativa e pluripotência.",
        "distratores": [
            "Conversão espontânea das células injetadas em bactérias patogênicas resistentes a antibióticos.",
            "Transmissão meiótica de doenças genéticas recessivas para os órgãos vizinhos do paciente.",
            "Bloqueio da circulação linfática por acúmulo de partículas metálicas de tungstênio.",
            "Desidratação osmótica acelerada do plasma sanguíneo por absorção excessiva de sódio."
        ],
        "res": "Células pluripotentes não totalmente diferenciadas podem formar teratomas *in vivo*. Além disso, genes de reprogramação como c-Myc atuam como proto-oncogenes se forem desregulados."
    },
    {
        "enunciado": "Na clonagem reprodutiva da ovelha Dolly, três ovelhas participaram do processo: a ovelha A (doadora da glândula mamária), a ovelha B (doadora do ovócito anucleado) e a ovelha C (mãe de aluguel). O perfil genético nuclear de Dolly era:",
        "correta": "Idêntico ao da ovelha A, que forneceu o núcleo diploide contendo os cromossomos somáticos.",
        "distratores": [
            "Idêntico ao da ovelha B, que forneceu o citoplasma e as organelas do ovócito receptor.",
            "Uma mistura equilibrada de cinquenta por cento dos genes nucleares das ovelhas A e B.",
            "Idêntico ao da ovelha C, que sustentou a gestação e nutriu o feto através da placenta.",
            "Completamente novo e imprevisível, decorrente da fertilização por espermatozoides estéreis."
        ],
        "res": "O genoma nuclear de Dolly era 100% derivado da ovelha A (doadora do núcleo mamário). Seu DNA mitocondrial provinha da ovelha B (doadora do citoplasma do ovócito)."
    },
    {
        "enunciado": "Em um estudo sobre biossegurança alimentar, verificou-se a possibilidade teórica de transgenes inseridos em cultivares transgênicas induzirem reações alérgicas em consumidores. Como esse risco é formalmente avaliado antes da aprovação comercial?",
        "correta": "Pela triagem de bioinformática comparando a proteína expressa com alérgenos conhecidos e por testes in vitro de digestibilidade gástrica.",
        "distratores": [
            "Pela distribuição gratuita de amostras do produto transgênico em hospitais pediátricos.",
            "Pelo cultivo das plantas transgênicas exclusivamente em estufas fechadas sem luz solar.",
            "Pela remoção cirúrgica de todos os anticorpos IgE do sangue dos consumidores voluntários.",
            "Pela aplicação preventiva de antihistamínicos em todas as sementes antes do plantio comercial."
        ],
        "res": "Avalia-se a homologia de sequência da nova proteína contra bancos de dados de alérgenos e sua taxa de degradação em fluido gástrico simulado com pepsina (alérgenos tendem a ser resistentes à digestão)."
    },
    {
        "enunciado": "O fluxo gênico (ou escape gênico) entre lavouras de milho transgênico e variedades crioulas tradicionais cultivadas em propriedades vizinhas ocorre principalmente através de:",
        "correta": "Dispersão anemófila de grãos de pólen viáveis pelo vento, fertilizando estigmas de plantas não transgênicas contíguas.",
        "distratores": [
            "Transferência horizontal direta de plasmídeos mediada por minhocas e fungos de solo.",
            "Absorção de resíduos de DNA livre da água de irrigação pelas raízes das plantas vizinhas.",
            "Secreção de toxinas Cry por vesículas extracelulares transportadas pelo orvalho matinal.",
            "Hibridização meiótica entre sementes colhidas armazenadas no mesmo silo metálico."
        ],
        "res": "O milho é uma planta de polinização anemófila (pelo vento). O pólen transgênico pode cruzar com lavouras vizinhas não transgênicas, exigindo zonas de isolamento espacial e temporal para reduzir o fluxo gênico."
    },
    {
        "enunciado": "A utilização de vetores virais adenoassociados (AAV) em terapia gênica humana in vivo destaca-se em relação aos vetores retrovirais porque os AAVs:",
        "correta": "Apresentam baixíssima imunogenicidade e mantêm o transgene predominantemente na forma de epissomo estável, com baixo risco de mutagênese insercional.",
        "distratores": [
            "Integram seu material genético preferencialmente no meio de proto-oncogenes promotores de tumor.",
            "São vírus gigantes capazes de transportar cromossomos humanos inteiros condensados.",
            "Multiplicam-se ativamente no interior de macrófagos, provocando lise tecidual generalizada.",
            "Eliminam todos os linfócitos B e T do paciente por secreção contínua de toxinas proteicas."
        ],
        "res": "Vetores AAV persistem como epissomos circulares no núcleo sem integrar ao genoma hospedeiro em alta taxa, evitando o risco de quebrar genes supressores de tumor ou ativar oncogenes (mutagênese insercional)."
    },
    {
        "enunciado": "O princípio da justiça na bioética distributiva exige que a aplicação de inovações biotecnológicas de ponta (como terapias celulares e edição gênica) garanta:",
        "correta": "Acesso equitativo aos benefícios da medicina de precisão, sem privilégio exclusivo a estratos sociais de alta renda.",
        "distratores": [
            "A imposição de testes genéticos obrigatórios a todos os trabalhadores de empresas privadas.",
            "A destinação prioritária de verbas públicas para o desenvolvimento de armas biológicas seletivas.",
            "O pagamento de indenizações vitalícias a empresas que patenteiam genes humanos naturais.",
            "O monopólio internacional vitalício sobre tecnologias que combatem pandemias globais."
        ],
        "res": "O princípio da justiça preconiza a equidade na partilha dos custos e benefícios dos avanços biomédicos, impedindo disparidades abissais e discriminações socioeconômicas no acesso à saúde."
    },
    {
        "enunciado": "Em uma lavoura de algodão Bt atacada pela lagarta-do-cartucho (Spodoptera frugiperda), agricultores deixam de plantar a área de refúgio recomendada por cinco safras consecutivas. Qual desfecho ecológico e agronômico é inevitável a médio prazo?",
        "correta": "Rápida seleção de insetos portadores de alelos de resistência à toxina Cry, provocando a quebra de eficácia da tecnologia transgênica.",
        "distratores": [
            "A extinção definitiva de todas as espécies de insetos herbívoros da bacia hidrográfica.",
            "A conversão espontânea do algodoeiro em uma planta carnívora predadora de lagartas adultas.",
            "O aumento da produtividade do algodão em cem por cento devido à ausência de plantas não Bt.",
            "A desativação térmica da toxina bacteriana nos tecidos foliares em virtude do clima quente."
        ],
        "res": "Sem a área de refúgio, os raros indivíduos resistentes sobrevivem à toxina Bt, cruzam exclusivamente entre si e multiplicam seus alelos na população, levando à perda da eficácia da variedade Bt."
    },
    {
        "enunciado": "A engenharia genética aplicada à produção de biocombustíveis de segunda geração envolve a modificação de microrganismos fermentadores para que consigam:",
        "correta": "Hidrolisar e fermentar pentoses e hexoses derivadas da celulose e hemicelulose presentes no bagaço de cana.",
        "distratores": [
            "Produzir petróleo sintético leve por fotossíntese anoxigênica em reatores de vidro fechados.",
            "Absorver o gás metano das jazidas de carvão mineral transformando-o em sacarose pura.",
            "Sintetizar cristais de toxina Cry para esterilizar as cubas de fermentação industrial de melaço.",
            "Duplicar o número de ribossomos para converter etanol anidro em aminoácidos essenciais."
        ],
        "res": "O etanol de 2ª geração utiliza biomassa lignocelulósica. Leveduras como *S. cerevisiae* foram modificadas com genes de enzimas celulolíticas e de vias para metabolizar xilose (pentose), aproveitando o bagaço."
    },
    {
        "enunciado": "A modificação genética em animais domésticos (como ovelhas e cabras) para a produção de fármacos complexos em seu leite (terapia de biorreatores animais) é chamada de:",
        "correta": "Farming molecular (ou biotecnologia farmacêutica em animais transgênicos).",
        "distratores": [
            "Biobalística pronuclear direcionada.",
            "Clonagem reprodutiva de blastocistos haploides.",
            "Inativação insercional de receptores hormonais.",
            "Eletroporação somática de gametas estéreis."
        ],
        "res": "O 'molecular farming' utiliza o promotor de genes específicos da glândula mamária (como a beta-lactoglobulina) acoplado ao cDNA da proteína humana (como antitrombina III), permitindo secreção no leite."
    },
    {
        "enunciado": "Um paciente portador de Imunodeficiência Combinada Grave ligada ao X (SCID-X1) foi tratado no início dos anos 2000 com terapia gênica retroviral. Anos após a cura, alguns pacientes desenvolveram leucemia. Qual foi a base molecular dessa complicação?",
        "correta": "Mutagênese insercional: o vetor retroviral integrou-se próximo ao proto-oncogene LMO2, ativando sua transcrição de forma descontrolada.",
        "distratores": [
            "A contaminação do vetor viral com bactérias produtoras de toxina Cry de Bacillus thuringiensis.",
            "A perda total de histonas nos linfócitos T decorrente da superexpressão de telomerase.",
            "O ataque do sistema imunológico do paciente contra o gene funcional recém-introduzido.",
            "A transformação dos linfócitos em células pluripotentes induzidas produtoras de teratomas."
        ],
        "res": "Os vetores gama-retrovirais têm preferência de inserção próxima aos sítios de início da transcrição. A integração adjacente ao proto-oncogene LMO2 ativou-o aberradamente, desencadeando leucemia linfoblástica."
    },
    {
        "enunciado": "Na técnica de edição gênica com CRISPR-Cas9, os cortes indesejados realizados pela enzima em regiões do genoma com sequência similar à do RNA guia são denominados:",
        "correta": "Efeitos fora do alvo (efeitos off-target).",
        "distratores": [
            "Induções de poliploidia meiótica.",
            "Amplificações exponenciais in vitro.",
            "Migrações eletroforéticas invertidas.",
            "Reprogramações totipotentes induzidas."
        ],
        "res": "Efeitos *off-target* ocorrem quando Cas9 reconhece sítios com algumas bases divergentes em relação ao sgRNA e corta o DNA onde não deveria, podendo lesar genes supressores de tumor essenciais."
    },
    {
        "enunciado": "Qual estratégia de engenharia proteica moderna foi desenvolvida para reduzir drasticamente os efeitos off-target da enzima Cas9 em pesquisas clínicas?",
        "correta": "O uso de variantes Cas9 de alta fidelidade (HiFi Cas9) ou versões com atividade de niquase (Cas9 nickase) que requerem dois guias adjacentes.",
        "distratores": [
            "A adição de brometo de etídio no tampão de transfecção para degradar sequências off-target.",
            "O aquecimento das células a noventa e cinco graus Celsius antes da introdução da enzima Cas9.",
            "O cultivo das células na presença contínua de antibióticos beta-lactâmicos sem promotores.",
            "A substituição do RNA guia por moléculas sintéticas de RNA ribossômico mitocondrial."
        ],
        "res": "A Cas9 nickase corta apenas uma fita de DNA. Para gerar uma quebra de fita dupla, duas nickases orientadas por dois sgRNAs independentes devem atuar juntas, elevando exponencialmente a fidelidade."
    },
    {
        "enunciado": "A técnica de silenciamento gênico por RNA de interferência (RNAi) distingue-se da técnica de edição gênica por CRISPR-Cas9 porque o RNAi:",
        "correta": "Atua no nível pós-transcricional degradando o RNAm no citoplasma, sem alterar a sequência de DNA do genoma celular.",
        "distratores": [
            "Modifica permanentemente a sequência de pares de bases nitrogenadas no DNA cromossômico.",
            "Depende obrigatoriamente da endonuclease Cas9 e de sequências PAM para funcionar.",
            "Só pode ser aplicada em bactérias termófilas que habitam fontes hidrotermais submarinas.",
            "Promove a síntese direta de plasmídeos recombinantes no interior do núcleo celular."
        ],
        "res": "O RNAi é transitório e pós-transcricional (atua no RNAm pelo complexo RISC); o CRISPR introduz quebras e alterações permanentes na própria sequência de DNA cromossômico da célula."
    },
    {
        "enunciado": "A Lei de Biossegurança brasileira (Lei nº 11.105/2005) proíbe taxativamente em seu artigo 6º:",
        "correta": "A clonagem humana para fins reprodutivos e a modificação genética de células germinativas humanas.",
        "distratores": [
            "O cultivo e a comercialização de qualquer variedade vegetal geneticamente modificada.",
            "O uso de células-tronco embrionárias derivadas de embriões inviáveis congelados há mais de 3 anos.",
            "A pesquisa laboratorial com bactérias recombinantes para síntese de insulina e vacinas.",
            "A comercialização de soja transgênica resistente ao herbicida glifosato em todo o país."
        ],
        "res": "A Lei 11.105/2005 veda explicitamente a clonagem reprodutiva humana e a engenharia genética em linhagem germinativa, embora autorize (com restrições) o uso de células-tronco embrionárias para pesquisa."
    },
    {
        "enunciado": "Em uma família na qual os dois genitores são portadores de fibrose cística (doença autossômica recessiva), o diagnóstico genético pré-implantacional (PGD) associado à fertilização in vitro permite:",
        "correta": "Analisar geneticamente blastômeros de embriões em estágio inicial e selecionar para transferência uterina apenas embriões não afetados.",
        "distratores": [
            "Curar a mutação genética em todos os órgãos do corpo dos pais antes da concepção do feto.",
            "Clonar a mãe para garantir que a criança herde cem por cento de seus cromossomos somáticos.",
            "Modificar o cariótipo do espermatozoide com raios gama para eliminar os alelos recessivos.",
            "Transformar os embriões portadores em gêmeos univitelinos imunes a infecções bacterianas."
        ],
        "res": "O PGD remove uma célula do embrião precoce (biópsia de blastômero/trofectoderma), faz o teste de DNA e seleciona para implantação uterina apenas os embriões sadios ou heterozigotos assintomáticos."
    },
    {
        "enunciado": "O conceito bioético de 'melhoramento genético humano' (enhancement), que visa introduzir alterações genéticas para potencializar capacidades físicas ou cognitivas além dos padrões saudáveis, suscita preocupações sobre:",
        "correta": "O ressurgimento de práticas eugênicas e a exacerbação de profundas desigualdades e segregações sociais e biológicas.",
        "distratores": [
            "A proliferação descontrolada de bactérias produtoras de toxina Cry no sistema digestório humano.",
            "A desnaturação espontânea da Taq polimerase nas linhagens celulares de indivíduos modificados.",
            "A destruição dos telômeros celulares por ausência de fatores de transcrição basais no núcleo.",
            "A transformação de células musculares esqueléticas em hemácias anucleadas imaturas no fígado."
        ],
        "res": "O enhancement genético abre precedentes para a eugenia moderna ('bebês sob medida' para classes abastadas), dividindo a humanidade em castas genéticas privilegiadas e marginalizadas."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — 3 passos cognitivos / Scaffolding
    # =========================================================================
    {
        "enunciado": "Pesquisadores utilizam a técnica de edição CRISPR-Cas9 para tratar a anemia falciforme. A estratégia terapêutica inovadora aprovada consiste em editar a região promotora ou o enhancer eritroide do gene BCL11A em células-tronco hematopoiéticas autólogas. Qual é o mecanismo molecular e o desfecho clínico dessa abordagem?",
        "correta": "A inativação de BCL11A remove a repressão sobre o gene da globina gama, reativando a produção de hemoglobina fetal (HbF), o que impede a polimerização da HbS.",
        "distratores": [
            "A edição substitui diretamente o éxon mutado da globina beta pela sequência de um gene da insulina humana recombinante.",
            "A clivagem de BCL11A estimula a destruição lisossômica seletiva de todas as hemácias no interior do baço.",
            "A inativação do promotor transforma as células-tronco da medula óssea em neurônios dopaminérgicos funcionais.",
            "A edição com Cas9 corta os cromossomos sexuais eliminando a herança ligada ao cromossomo X da falcemia."
        ],
        "res": "- **Etapa 1:** Compreender a regulação da hemoglobina fetal: a proteína BCL11A atua como um repressor transcricional fisiológico pós-natal que silencia os genes das globinas gama, desligando a produção de hemoglobina fetal (HbF).\n- **Etapa 2:** Analisar o efeito da edição: ao desativar o enhancer eritroide de BCL11A nas células-tronco, o freio transcricional é removido; as hemácias maduras passam a produzir altos níveis de HbF, que não polimeriza e dilui a hemoglobina falciforme (HbS), prevenindo crises vaso-oclusivas."
    },
    {
        "enunciado": "Em um ecossistema agrícola onde se cultiva milho Bt contendo o gene cry1Ac, agricultores observam que, após sete anos, a lagarta Spodoptera frugiperda desenvolveu resistência recessiva (alelo r, suscetível S). Sabendo que a frequência de insetos resistentes homozigotos rr era originalmente 1 em 1.000.000, qual dinâmica populacional explica o fracasso da tecnologia se as áreas de refúgio tiverem sido abandonadas?",
        "correta": "Sem o refúgio, insetos resistentes homozigotos (rr) sobrevivem ao milho Bt e cruzam entre si, eliminando os alelos de suscetibilidade da população pela forte pressão de seleção positiva.",
        "distratores": [
            "A toxina Bt sofreu mutação induzida pelo calor transformando-se em nutriente assimilável pelas lagartas.",
            "O pólen do milho Bt transferiu o gene cry1Ac diretamente para o cromossomo bacteriano do intestino das lagartas.",
            "Os insetos resistentes desenvolveram carapaças de sílica que bloqueiam a mastigação das folhas do milho.",
            "A população de lagartas duplicou seu número de cromossomos por endorreduplicação meiótica espontânea."
        ],
        "res": "- **Etapa 1:** Avaliar o efeito seletivo: a toxina Bt exerce fortíssima pressão de seleção direcionada; todos os indivíduos suscetíveis ($SS$ e $Sr$) morrem ao se alimentar do milho transgênico, restando apenas os mutantes resistentes ($rr$).\n- **Etapa 2:** Concluir sobre a ausência de refúgio: sem plantas normais para gerar insetos suscetíveis ($SS$) que cruzem com os $rr$ e gerem prole heterozigota suscetível ($Sr$), os indivíduos $rr$ cruzam exclusivamente entre si, fixando a resistência na população em poucas gerações."
    },
    {
        "enunciado": "Um casal procura aconselhamento genético após a perda de dois filhos recém-nascidos por Atrofia Muscular Espinhal (AME), doença autossômica recessiva ligada ao gene SMN1. O casal opta por fertilização in vitro combinada com diagnóstico genético pré-implantacional (PGD). Seis embriões atingem a fase de blastocisto. Qual procedimento técnico e bioético deve ser rigorosamente seguido pela equipe médica?",
        "correta": "Biópsia de células do trofectoderma (anexos) para análise molecular por PCR/sequenciamento, transferindo para o útero apenas os embriões com pelo menos uma cópia intacta do gene SMN1.",
        "distratores": [
            "Remoção integral da massa celular interna para garantir que o embrião se transforme em células totipotentes purificadas.",
            "Edição gênica compulsória com CRISPR-Cas9 em todos os seis embriões antes de realizar qualquer triagem molecular.",
            "Transferência simultânea dos seis embriões para o útero da mãe sem análise prévia para acelerar a gravidez.",
            "Injeção de vetores virais AAV no citoplasma de todos os espermatozoides antes da realização da fertilização."
        ],
        "res": "- **Etapa 1:** Conhecer o protocolo de biópsia embrionária: retiram-se poucas células da camada externa (trofectoderma, que originará a placenta) na fase de blastocisto, preservando a massa celular interna que dará origem ao feto.\n- **Etapa 2:** Avaliar a seleção genética: o DNA dessas células é amplificado e analisado; transferem-se para o endométrio materno apenas embriões livres da doença (homozigotos normais $SMN1^{+/+}$ ou heterozigotos portadores assintomáticos $SMN1^{+/-}$), evitando a manifestação da patologia letal."
    },
    {
        "enunciado": "Um cientista planeja clonar terapeuticamente células de um paciente portador de cirrose terminal para regenerar seu fígado. Ele transfere o núcleo de um fibroblasto do paciente para um ovócito anucleado de doadora e cultiva o embrião até o 5º dia (blastocisto). Ao isolar as células-tronco e induzi-las in vitro com fatores de crescimento, qual evento epigenético deve ocorrer para que se formem hepatócitos funcionais?",
        "correta": "Remetilação de promotores de pluripotência (como Oct4) e desmetilação seletiva/acetilação de promotores de genes hepáticos (como albumina).",
        "distratores": [
            "Duplicação semiconservativa descontrolada de todos os telômeros celulares catalisada pela Taq polimerase.",
            "Eliminação definitiva dos cromossomos mitocondriais por ação de endonucleases de restrição bacterianas.",
            "Desnaturação irreversível de todas as pontes de hidrogênio da fita retardada durante o cultivo in vitro.",
            "Fusão forçada do carioplasma das células com plasmídeos contendo o gene de resistência à ampicilina."
        ],
        "res": "- **Etapa 1:** Compreender a reprogramação e diferenciação celular: as células pluripotentes isoladas da massa interna possuem cromatina aberta em genes de pluripotência (*Oct4*, *Nanog*) e fechada em genes teciduais específicos.\n- **Etapa 2:** Analisar a diferenciação dirigida em hepatócitos: sinais bioquímicos específicos induzem a repressão epigenética (metilação de DNA e desacetilação de histonas) dos genes de pluripotência e a abertura conformacional (desmetilação e hiperacetilação de histonas) dos genes estruturais hepáticos (como albumina e enzimas do citocromo P450)."
    },
    {
        "enunciado": "Deseja-se criar uma planta de soja transgênica com teor elevado de ácido oleico (óleo mais saudável). Em vez de introduzir um gene de outra espécie, os pesquisadores usam a tecnologia CRISPR-Cas9 para nocautear o gene FAD2-1B (que converte ácido oleico em ácido linoleico). De acordo com a regulamentação moderna de biossegurança (Resolução Normativa nº 16 da CTNBio), como essa soja pode ser classificada?",
        "correta": "Pode ser classificada como um OGM não transgênico (inovação por edição gênica de precisão sem DNA exógeno estável), sujeita a regulamentação simplificada.",
        "distratores": [
            "Como uma espécie alienígena invasora perigosa sujeita à destruição compulsória por queima térmica controlada.",
            "Como um organismo transgênico clássico dependente da aplicação contínua de antibióticos ampicilina no solo.",
            "Como uma planta clonada reprodutivamente que perdeu a capacidade de realizar fotossíntese nas folhas.",
            "Como um ser vivo quimérico composto por cinquenta por cento de células animais e vegetais fundidas."
        ],
        "res": "- **Etapa 1:** Analisar o produto genético final: o nocaute por NHEJ gera pequenas deleções pontuais idênticas a mutações naturais espontâneas, sem integrar qualquer DNA heterólogo (transgene) no genoma final da planta comercial.\n- **Etapa 2:** Conhecer o marco regulatório da CTNBio (RN 16/2018): tecnologias de edição de precisão (TIM - Técnicas Inovadoras de Melhoramento de Precisão) que resultam em organismos livres de DNA forâneo podem, após análise de risco caso a caso, ser enquadradas como convencionais (não transgênicas)."
    },
    {
        "enunciado": "Um pesquisador desenha um vetor lentiviral para terapia gênica ex vivo de linfócitos T com receptores quiméricos de antígenos (CAR-T cells) contra leucemia linfoide B (visando o antígeno CD19). Ao modificar os linfócitos do paciente e infundi-los, qual complicação fisiológica e imunológica aguda severa é frequentemente observada nos primeiros dias?",
        "correta": "Síndrome de liberação de citocinas (tempestade de citocinas), caracterizada por febre alta, hipotensão severa e disfunção multiorgânica.",
        "distratores": [
            "Injeção acidental de toxina Bt bacteriana provocando lise das células musculares cardíacas.",
            "Perda total e permanente do núcleo dos linfócitos transformados por ação do spliceossomo.",
            "Rejeição hiperaguda mediada por anticorpos contra o peptídeo sinal da insulina humana.",
            "Conversão de todos os linfócitos T em hemácias com anemia falciforme induzida por calor."
        ],
        "res": "- **Etapa 1:** Compreender o mecanismo das células CAR-T: linfócitos T modificados com o receptor quimérico reconhecem com altíssima afinidade o antígeno CD19 na superfície das células tumorais B e sofrem ativação maciça.\n- **Etapa 2:** Avaliar a resposta sistêmica: a lise tumoral fulminante desencadeia a liberação maciça de citocinas inflamatórias (IL-6, IFN-gama, TNF-alfa) por macrófagos e linfócitos, originando a Síndrome de Liberação de Citocinas (CRS), que exige controle com anticorpos bloqueadores de IL-6."
    },
    {
        "enunciado": "Na clonagem do gene do hormônio do crescimento bovino (bST ou somatotropina bovina) para aplicação na pecuária leiteira, a administração do hormônio recombinante aumenta a produção de leite. O debate bioético e de saúde pública em torno do uso de bST envolve principalmente:",
        "correta": "O bem-estar animal (aumento na incidência de mastite e claudicação nas vacas) e o aumento de níveis de IGF-1 no leite consumido por humanos.",
        "distratores": [
            "O risco de transformação do leite de vaca em produto tóxico contendo brometo de etídio intercalado.",
            "A perda total de caseína e cálcio no leite bovino provocada pela atividade da Taq polimerase.",
            "A transmissão do vírus da febre aftosa através de plasmídeos bacterianos recombinantes estéreis.",
            "A proliferação de bactérias termófilas marinhas que impedem a pasteurização do leite pasteurizado."
        ],
        "res": "- **Etapa 1:** Analisar o impacto na saúde bovina: a hiperestimulação da lactação pelo bST eleva a taxa de infecções mamárias (mastites dolorosas) e sobrecarrega o metabolismo do gado leiteiro, gerando fortes objeções de bem-estar animal.\n- **Etapa 2:** Avaliar as preocupações humanas: o bST eleva os níveis séricos de IGF-1 no leite, levantando discussões sobre segurança alimentar que levaram à proibição de seu uso na União Europeia e no Canadá, embora aprovado em outros países."
    },
    {
        "enunciado": "Em uma investigação sobre edição de linhagem germinativa com CRISPR em embriões humanos, pesquisadores identificaram a formação de mosaicismo genético nos embriões clivados. O mosaicismo genético nesse contexto significa que:",
        "correta": "O embrião é composto por uma mistura de células editadas com sucesso e células não editadas (ou com edições divergentes), pois Cas9 atuou após a primeira divisão mitótica.",
        "distratores": [
            "Todas as células do embrião perderam espontaneamente seus cromossomos sexuais durante o desenvolvimento.",
            "O embrião sofreu partenogênese meiótica transformando-se em células-tronco unipotentes epiteliais.",
            "As células foram infectadas por fagos que integraram genes de resistência à ampicilina no cariótipo.",
            "Ocorreu a substituição de todas as pontes fosfodiéster do genoma nuclear por ligações peptídicas."
        ],
        "res": "- **Etapa 1:** Analisar o momento da injeção do complexo ribonucleoproteico CRISPR-Cas9: se a endonuclease não clivar e reparar o alvo imediatamente no estágio de zigoto unicelular (antes da replicação S da fase 1).\n- **Etapa 2:** Deduzir o desfecho: após a primeira clivagem em 2 ou 4 blastômeros, a edição ocorre de forma descompassada em diferentes células, gerando um indivíduo mosaico (com tecidos sadios e tecidos mutados), tornando imprevisível o sucesso clínico da terapia."
    },
    {
        "enunciado": "A utilização de terapias gênicas baseadas em edição de bases (base editing) e edição de qualidade (prime editing) foi concebida para superar qual das principais limitações biológicas do sistema CRISPR-Cas9 tradicional?",
        "correta": "A ocorrência de quebras de fita dupla (DSBs) no DNA cromossômico, que frequentemente provocam rearranjos, deleções cromossômicas e toxicidade celular.",
        "distratores": [
            "A incapacidade do CRISPR clássico de reconhecer nucleotídeos de adenina e guanina em eucariontes.",
            "A dependência obrigatória do sistema clássico de temperaturas térmicas superiores a noventa graus.",
            "A necessidade de destruir fisicamente a carioteca nuclear por centrifugação diferencial prévia.",
            "A produção compulsiva de toxina Bt nos linfócitos modificados pelo vetor lentiviral recombinante."
        ],
        "res": "- **Etapa 1:** Identificar o risco central da Cas9 padrão: ela gera quebras de fita dupla (DSBs), as quais acionam respostas a dano de DNA (mediadas por p53), podendo causar translocações cromossômicas e perda de braços cromossômicos inteiros.\n- **Etapa 2:** Conhecer as novas tecnologias: *base editors* e *prime editors* usam Cas9 cataliticamente inativa (dCas9 ou nickase) fundida a desaminases ou transcriptase reversa, permitindo conversões químicas diretas de bases (ex: C->T ou A->G) sem gerar quebras de fita dupla."
    },
    {
        "enunciado": "Um comitê de ética em pesquisa (CEP) avalia um protocolo de ensaio clínico de terapia celular para paraplegia traumática utilizando células-tronco embrionárias derivadas de embriões humanos não utilizados congelados há 4 anos. De acordo com a Lei 11.105/2005 e os preceitos bioéticos, quais requisitos são mandatórios?",
        "correta": "Consentimento livre e esclarecido dos genitores, aprovação do comitê de ética e proibição estrita de qualquer forma de comercialização de embriões ou células.",
        "distratores": [
            "Pagamento financeiro substancial aos genitores por embrião fornecido como compensação ética.",
            "Garantia de que os embriões sejam clonados reprodutivamente antes da coleta das células pluripotentes.",
            "Obrigatoriedade de modificar geneticamente as células com toxinas Cry para evitar contaminações bacterianas.",
            "Realização da pesquisa exclusivamente em laboratórios industriais de empresas multinacionais de biotecnologia."
        ],
        "res": "- **Etapa 1:** Lembrar os dispositivos do Artigo 5º da Lei de Biossegurança nº 11.105/2005: é permitida para fins de pesquisa a utilização de células-tronco embrionárias obtidas de embriões inviáveis ou congelados há 3 anos ou mais.\n- **Etapa 2:** Integrar os requisitos éticos imperativos: exigência estrita de consentimento formal assinado pelos genitores, avaliação e aprovação por CEP/CONEP, e vedação absoluta à comercialização (o corpo humano e seus tecidos são legalmente indisponíveis para venda)."
    },
    {
        "enunciado": "A tecnologia de 'gene drive' (direcionamento gênico mediado por CRISPR) vem sendo testada para combater vetores de doenças como o mosquito Aedes aegypti e o Anopheles gambiae. Essa técnica tem como característica fundamental:",
        "correta": "Propagar uma modificação genética por quase 100% da descendência, superando a herança mendeliana padrão de 50% e alterando a espécie na natureza.",
        "distratores": [
            "Tornar os mosquitos imunes a qualquer inseticida químico por amplificação de ribossomos.",
            "Substituir todos os mosquitos adultos por bactérias termófilas fixadoras de nitrogênio atmosférico.",
            "Eliminar a necessidade de água parada para o desenvolvimento das larvas de insetos vetores.",
            "Converter os mosquitos machos em polinizadores de milho transgênico tolerante ao glifosato."
        ],
        "res": "- **Etapa 1:** Compreender a mecânica do *gene drive*: a ferramenta CRISPR inserida no genoma do mosquito corta o cromossomo homólogo não editado durante a gametogênese; o reparo por recombinação homóloga copia o cassete de edição para o homólogo.\n- **Etapa 2:** Avaliar o desfecho evolutivo: o heterozigoto torna-se homozigoto forçado (100% de transmissão aos gametas), espalhando rapidamente genes de esterilidade feminina ou bloqueio à transmissão de patógenos por toda a população silvestre."
    },
    {
        "enunciado": "A liberação em larga escala de mosquitos geneticamente modificados com 'gene drive' na natureza desperta intenso debate ecológico e bioético porque:",
        "correta": "Possui caráter potencialmente irreversível e transfronteiriço, com risco de desequilíbrios em teias tróficas e extinção acidental de populações ecológicas.",
        "distratores": [
            "Os mosquitos modificados passam a picar exclusivamente animais carnívoros domésticos.",
            "A enzima Cas9 dispersa na atmosfera degrada o ozônio provocando aumento do efeito estufa.",
            "Ocorre a transformação compulsiva das larvas em algas aquáticas produtoras de toxinas Cry.",
            "As picadas dos mosquitos transferem plasmídeos de resistência à ampicilina para seres humanos."
        ],
        "res": "- **Etapa 1:** Analisar o alcance biogeográfico: insetos alados não respeitam fronteiras nacionais; uma vez liberado, o *gene drive* pode se disseminar globalmente sem controle soberano por nações vizinhas.\n- **Etapa 2:** Ponderar o risco ecossistêmico: a erradicação de uma espécie de mosquito pode perturbar o papel ecológico de larvas como alimento de peixes ou de adultos como alimento de aves e morcegos, gerando impactos ecológicos em cascata."
    },
    {
        "enunciado": "A bioética principialista enfrenta o problema do 'paternalismo médico' histórico. Na prática contemporânea da medicina genômica preditiva (como testes de suscetibilidade a câncer de mama e ovário por mutações em BRCA1 e BRCA2), o consentimento informado assegura que:",
        "correta": "O paciente tenha o direito pleno de decidir se deseja ou não realizar o teste genético e se deseja conhecer seus resultados (direito de saber e de não saber).",
        "distratores": [
            "O médico assistente decida unilateralmente quais genes do paciente serão sequenciados sem aviso prévio.",
            "As operadoras de planos de saúde tenham acesso obrigatório ao genoma para reajustar mensalidades.",
            "Os empregadores possam demitir trabalhadores que apresentem variantes genéticas deletérias.",
            "O Estado realize a esterilização preventiva compulsória de indivíduos portadores de mutações somáticas."
        ],
        "res": "- **Etapa 1:** Analisar o direito à informação genética: testes preditivos não fornecem certeza matemática de doença, mas revelam probabilidades estatísticas que podem gerar ansiedade e estigma social.\n- **Etapa 2:** Consagrar a autonomia: o consentimento informado garante tanto o direito de saber (para planejar vigilância preventiva e cirurgias profiláticas) quanto o legítimo 'direito de não saber', respeitando a liberdade individual sobre o conhecimento do próprio destino genético."
    },
    {
        "enunciado": "O cultivo de plantas transgênicas tolerantes a herbicidas (como soja e milho RR) reduziu temporariamente o uso de herbicidas seletivos no início, mas com o passar dos anos levou ao fenômeno do surgimento de superpragas e superervas daninhas. A explicação ecológica e agronômica para essa consequência é:",
        "correta": "O uso repetido e exclusivo do mesmo princípio ativo (glifosato) em vastas áreas selecionou linhagens mutantes de ervas daninhas resistentes ao herbicida.",
        "distratores": [
            "A soja transgênica transformou-se por hibridização em uma erva daninha carnívora gigante.",
            "A bactéria Agrobacterium tumefaciens proliferou e esterilizou todos os horizontes de solo fértil.",
            "O herbicida perdeu sua capacidade química por reagir covalentemente com os ribossomos do ar.",
            "As ervas daninhas absorveram os genes da fotossíntese tornando-se imunes à luz solar direta."
        ],
        "res": "- **Etapa 1:** Compreender a dinâmica de seleção: a aplicação contínua e massiva de um único herbicida elimina todas as plantas suscetíveis, criando um vácuo ecológico ocupado por raros biótipos naturalmente resistentes (como o capim-amargoso e buva).\n- **Etapa 2:** Analisar as consequências: as ervas resistentes multiplicam-se sem concorrência, obrigando os agricultores a aumentar as doses e a recorrer a misturas com herbicidas mais tóxicos e de maior impacto ambiental."
    },
    {
        "enunciado": "Em uma análise de biossegurança de novos alimentos derivados de organismos geneticamente modificados, o conceito fundamental estabelecido pela FAO/OMS que orienta a avaliação de inocuidade alimentar é o de:",
        "correta": "Equivalência substancial, que compara o alimento derivado de OGM com seu homólogo convencional pré-existente e considerado seguro para consumo.",
        "distratores": [
            "Paternalismo absoluto, que veda a comercialização de qualquer vegetal que contenha cloroplastos.",
            "Toxicidade cumulativa, que presume que todo transgene é obrigatoriamente cancerígeno para humanos.",
            "Degradação acelerada, que exige que os alimentos transgênicos apodreçam em menos de duas horas.",
            "Neutralidade bioquímica, que proíbe a presença de lipídios e proteínas nas cultivares colhidas."
        ],
        "res": "- **Etapa 1:** Definir o princípio da equivalência substancial: se um alimento derivado de OGM apresentar composição nutricional, teores de macro/micronutrientes e níveis de antinutrientes substancialmente idênticos aos do alimento convencional já consumido com segurança pela população.\n- **Etapa 2:** Aplicar à avaliação de risco: a investigação toxicológica e alergênica pode se concentrar rigorosamente na proteína nova inserida pelo transgene, demonstrando sua digestibilidade e ausência de toxicidade aguda e crônica."
    },
    {
        "enunciado": "A bioética de intervenções em saúde pública (como vacinação com vacinas de RNAm desenvolvidas por biotecnologia) equilibra o princípio da autonomia individual com o princípio da justiça e beneficência coletiva. Quando a hesitação vacinal compromete a imunidade de rebanho e expõe indivíduos vulneráveis (como imunossuprimidos e recém-nascidos), a diretriz bioética amplamente aceita estabelece que:",
        "correta": "O dever ético de proteção da saúde pública coletiva e da vida de terceiros vulneráveis pode justificar medidas indiretas que incentivem ou exijam a imunização.",
        "distratores": [
            "A liberdade de escolha individual deve prevalecer mesmo que resulte no colapso do sistema de saúde hospitalar.",
            "O governo deve recolher e destruir todas as vacinas para evitar litígios em tribunais internacionais.",
            "Os indivíduos não vacinados devem ser submetidos à edição gênica forçada de seus linfócitos em praça pública.",
            "Os profissionais de saúde devem recusar atendimento a cidadãos que contraiam doenças evitáveis por vacina."
        ],
        "res": "- **Etapa 1:** Reconhecer o limite ético da autonomia: a autonomia de um indivíduo não pode infringir o princípio da não maleficência em relação a terceiros (o direito individual de recusar uma vacina colide com o dever de não infectar pessoas que não podem ser vacinadas por razões médicas).\n- **Etapa 2:** Fundamentar a saúde pública: o bem comum e a proteção solidária dos vulneráveis respaldam políticas de exigência sanitária indireta (como certificados vacinais para acesso a locais coletivos), promovendo a beneficência e a justiça distributiva."
    },
    {
        "enunciado": "A terapia gênica baseada em vetores virais que expressam a proteína recombinante humana Fator IX em pacientes com Hemofilia B utiliza a rota de infusão intravenosa sistêmica in vivo. Qual é o tecido-alvo primário para o qual os vetores AAV com tropismo específico são direcionados para que o fator de coagulação seja secretado continuamente no sangue?",
        "correta": "Hepatócitos hepáticos, que possuem maquinaria celular nativa para secreção de proteínas plasmáticas na corrente circulatória.",
        "distratores": [
            "Fibras musculares esqueléticas das pernas que não participam da coagulação vascular.",
            "Neurônios do bulbo raquidiano que coordenam os movimentos respiratórios involuntários.",
            "Células epiteliais queratinizadas da epiderme que descamam continuamente na pele.",
            "Hemácias anucleadas maduras que não possuem núcleo e ribossomos citoplasmáticos."
        ],
        "res": "- **Etapa 1:** Conhecer o sítio natural de produção dos fatores de coagulação: em condições fisiológicas, o fígado é o principal órgão responsável pela síntese e glicosilação de fatores solúveis da cascata de coagulação.\n- **Etapa 2:** Otimizar o tropismo viral: os vetores AAV (como o sorotipo AAV8 ou AAV-LK03) possuem capsídeos com tropismo natural para hepatócitos; uma vez transduzidas, as células hepáticas convertem-se em biofábricas estáveis que secretam o Fator IX na circulação, restabelecendo a hemostasia."
    },
    {
        "enunciado": "Em uma pesquisa de clonagem terapêutica, cientistas comparam o epigenoma de células-tronco embrionárias derivadas de blastocistos fertilizados com células iPSC reprogramadas. Uma observação crítica recorrente na literatura científica que exige cautela no uso clínico de iPSCs é a presença de:",
        "correta": "Memória epigenética residual do tecido somático de origem, que pode influenciar a predisposição de diferenciação e a fidelidade da reprogramação.",
        "distratores": [
            "Ausência completa de cromossomos autossômicos nas linhagens cultivadas in vitro.",
            "Presença de toxina Cry ativa no interior dos lisossomos de todas as células reprogramadas.",
            "Mutações deletérias induzidas compulsoriamente pela enzima Taq polimerase celular.",
            "Incapacidade permanente de realizar respiração celular e quebra de glicose citoplasmática."
        ],
        "res": "- **Etapa 1:** Compreender a memória epigenética: a reprogramação celular por fatores de Yamanaka apaga grande parte das marcas de histonas e de metilação do DNA somático, mas pequenos sítios epigenéticos da célula de origem (ex: fibroblasto ou linfócito) persistem intactos.\n- **Etapa 2:** Avaliar o impacto funcional: essa memória residual pode facilitar a diferenciação de volta na mesma linhagem somática original e dificultar a diferenciação em tipos celulares completamente distintos, além de exigir triagem contra aberrações genômicas adquiridas durante o cultivo laboratorial."
    },
    {
        "enunciado": "A Declaração Universal sobre o Genoma Humano e os Direitos Humanos da UNESCO (1997) afirma em seu artigo 1º que o genoma humano é, em sentido simbólico, 'patrimônio da humanidade'. Esse princípio internacional foi consolidado para fundamentar juridicamente e eticamente:",
        "correta": "A proibição de patenteamento do genoma humano natural em seu estado original e a proteção contra qualquer forma de discriminação genética.",
        "distratores": [
            "A obrigatoriedade de que todos os cidadãos forneçam seu DNA para bancos de dados policiais internacionais.",
            "A autorização universal para experimentos de clonagem reprodutiva de humanos em alto-mar.",
            "O confisco estatal compulsório de todas as patentes farmacêuticas sobre vacinas sintéticas.",
            "A exigência de que todos os países desenvolvam programas de esterilização eugênica preventiva."
        ],
        "res": "- **Etapa 1:** Interpretar o princípio do 'patrimônio da humanidade': sequências naturais de DNA não são invenções humanas, mas sim elementos da natureza que constituem a base biológica comum da espécie humana.\n- **Etapa 2:** Consagrar as garantias fundamentais: decorre desse princípio a impossibilidade de apropriação privada ou patenteamento de genes humanos como se fossem mercadorias, assegurando a dignidade da pessoa humana e vedando a discriminação baseada em características genéticas (*genismo*)."
    },
    {
        "enunciado": "O teste de triagem pré-natal não invasivo (NIPT) analisa o DNA fetal livre circulante (cfDNA) no plasma sanguíneo da gestante a partir da 10ª semana de gravidez para detectar aneuploidias fetais como a síndrome de Down (trissomia do 21). Do ponto de vista bioético e de segurança materno-fetal, o NIPT representa um avanço expressivo porque:",
        "correta": "Substitui procedimentos invasivos como a amniocentese e biópsia de vilo corial, eliminando o risco de abortamento induzido por punção uterina.",
        "distratores": [
            "Permite a cura cirúrgica intrauterina de todas as anomalias cromossômicas com o uso de CRISPR-Cas9.",
            "Garante cem por cento de certeza matemática em qualquer condição genética sem necessidade de laudo.",
            "Obriga a interrupção compulsória da gravidez caso seja detectada qualquer variante genética rara.",
            "Elimina a necessidade de exames ultrassonográficos e acompanhamento pré-natal multidisciplinar."
        ],
        "res": "- **Etapa 1:** Compreender a mecânica do NIPT: fragmentos de DNA placentário fetal cruzam a barreira placentária e circulam livres no sangue materno; a coleta por simples punção venosa no braço da mãe é totalmente atraumática para o feto.\n- **Etapa 2:** Avaliar a ponderação de riscos na bioética: procedimentos invasivos convencionais (amniocentese e biópsia do vilo corial) acarretam risco de aborto involuntário de cerca de 0,5% a 1%. O NIPT atende perfeitamente ao princípio da não maleficência ao propiciar alta sensibilidade diagnóstica sem colocar em risco a vida do feto."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Biotecnologia Aplicada: Transgênicos (Cultivares Bt e RR), Edição Gênica CRISPR-Cas9, Clonagem (Reprodutiva e Terapêutica), Células-Tronco, Terapia Gênica e Bioética"')
    linhas.append('ebook_fonte: "em-bio-c50-obj1-biotecnologia-aplicada-transgenicos-crispr-bioetica.md"')
    linhas.append('habilidades: "EM13CNT202, EM13CNT301, EM13CNT310"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: Biotecnologia Aplicada - Transgênicos, CRISPR e Bioética")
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

        objeto = "Biotecnologia Aplicada: Transgênicos, Edição CRISPR-Cas9, Clonagem, Células-Tronco e Bioética"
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
    linhas.append("1. ALBERTS, Bruce et al. *Biologia Molecular da Célula*. 6. ed. Porto Alegre: Artmed, 2017.")
    linhas.append("2. AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. *Biologia Moderna*. 1. ed. São Paulo: Moderna, 2016.")
    linhas.append("3. BEAUCHAMP, Tom L.; CHILDRESS, James F. *Princípios de Ética Biomédica*. 4. ed. São Paulo: Loyola, 2002.")
    linhas.append("4. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("5. DOODNA, Jennifer A.; STERNBERG, Samuel H. *A Fenda na Criação: A Edição Gênica e o Poder Inconcebível de Controlar a Evolução*. Porto Alegre: Artmed, 2018.")
    linhas.append("6. LOPES, Sônia; ROSSO, Sergio. *Bio: Volume Único*. 3. ed. São Paulo: Saraiva, 2016.")

    return "\n".join(linhas)

if __name__ == "__main__":
    caminho_base = os.path.dirname(os.path.abspath(__file__))
    draft_path = os.path.join(caminho_base, "temp_draft_bio_em_c50.md")
    dest_path = os.path.join(
        caminho_base,
        "content", "medio", "volume-unico", "biologia",
        "cap-50-biotecnologia-aplicada-transgenicos-crispr-bioetica", "ebooks",
        "em-bio-c50-obj1-biotecnologia-aplicada-transgenicos-crispr-bioetica-exercicios.md"
    )

    # Verificações prévias rigorosas
    print("[INFO] Executando auditoria prévia de qualidade...")
    assert len(raw_questoes) == 60, f"Total de questões deve ser 60, obtido {len(raw_questoes)}"
    
    # 1. Checagem de tamanho de enunciados e alternativas
    for i, q in enumerate(raw_questoes, 1):
        if len(q["enunciado"]) > 500:
            print(f"[ALERTA] Enunciado Q{i} tem {len(q['enunciado'])} caracteres (> 500)!")
        if len(q["correta"]) > 250:
            print(f"[ALERTA] Correta Q{i} tem {len(q['correta'])} caracteres (> 250)!")
        for d_i, d in enumerate(q["distratores"]):
            if len(d) > 250:
                print(f"[ALERTA] Distrator {d_i+1} Q{i} tem {len(d)} caracteres (> 250)!")
        if i > 40:
            assert "- **Etapa 1:**" in q["res"] and "- **Etapa 2:**" in q["res"], f"Q{i} sem scaffolding!"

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
        print(f"[ERRO CRÍTICO] Similaridade pairwise de {max_r:.1%} excede o teto de 60%!")
        sys.exit(1)

    md_conteudo = gerar_markdown()
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(md_conteudo)

    print(f"[OK] Rascunho temporário gerado em: {draft_path}")
    print("[INFO] Executando validador_educamob.py...")

    validador_script = os.path.join(caminho_base, "validador_educamob.py")
    res = subprocess.run([sys.executable, validador_script, draft_path, dest_path], capture_output=True, text=True, encoding="utf-8")

    print(res.stdout)
    if res.stderr:
        print("[STDERR]", res.stderr)

    if res.returncode == 0:
        print("[SUCESSO] Capítulo 50 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

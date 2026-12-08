# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos do Capítulo 03 de Língua Portuguesa - 7º Ano:
Objeto: Termos Acessórios da Oração I: Adjunto Adnominal — Identificação, Funções e Diferenciação do Predicativo
Habilidades: EF07LP08
Gabarito balanceado: exatas 12 A, 12 B, 12 C, 12 D, 12 E (total 60).
"""

import sys

DEST_FILE = "content/fundamental-2/7-ano/lingua-portuguesa/cap-03-termos-acessorios-adjunto-adnominal/ebooks/ef07lp08-adjunto-adnominal-exercicios.md"
TEMP_DRAFT = "temp_draft.md"

GABARITO = [
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A",
    "C", "D", "E", "A", "B",
    "D", "E", "A", "B", "C",
    "E", "A", "B", "C", "D",
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A",
    "C", "D", "E", "A", "B",
    "D", "E", "A", "B", "C",
    "E", "A", "B", "C", "D",
    "A", "B", "C", "D", "E",
    "B", "C", "D", "E", "A"
]

def generate():
    frontmatter = """---
tipo: "lista-exercicios"
série: "7º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise Linguística / Semiótica e Sintaxe"
objeto_de_conhecimento: "Termos Acessórios da Oração I: Adjunto Adnominal — Identificação, Funções e Diferenciação do Predicativo"
habilidades: "EF07LP08"
ebook_fonte: "ef07lp08-adjunto-adnominal.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Termos Acessórios da Oração e Adjunto Adnominal

## Nível Básico (Questões 01 a 20)

"""

    q_data_basico = [
        # Q01 (A)
        (
            "Em relação à sintaxe da oração, por que determinados termos são classificados como acessórios?",
            [
                "Porque enriquecem, especificam e caracterizam o enunciado, embora a estrutura básica se mantenha sem eles.",
                "Porque são termos descartáveis e inúteis que devem ser eliminados de qualquer texto sério.",
                "Porque servem apenas para indicar se o texto foi impresso em livros antigos ou modernos.",
                "Porque substituem compulsoriamente os verbos em todas as orações interrogativas diretas.",
                "Porque são formados unicamente por numerais ordinais que indicam capítulos de romances."
            ],
            "Termos acessórios (como o adjunto adnominal) agregam precisão e detalhes descritivos aos núcleos da oração."
        ),
        # Q02 (B)
        (
            "Como se define formalmente o Adjunto Adnominal na estrutura da oração?",
            [
                "O termo que expressa a circunstância de tempo ou lugar onde a ação verbal se desenvolveu.",
                "O termo de valor adjetivo que se junta a um substantivo para determiná-lo, qualificá-lo ou quantificá-lo.",
                "O elemento que funciona como sujeito paciente em orações na voz passiva analítica clássica.",
                "A palavra de sentido contrário que cria figuras de linguagem poéticas em cantigas de roda.",
                "O termo que chama a atenção do interlocutor em correspondências formais e discursos públicos."
            ],
            "O adjunto adnominal acompanha o substantivo (dentro do sintagma nominal) com função adjetiva delimitadora."
        ),
        # Q03 (C)
        (
            "Onde o Adjunto Adnominal se localiza obrigatoriamente dentro da arquitetura da oração?",
            [
                "Sempre solto e isolado no final do predicado após o ponto final da frase.",
                "Apenas antes de verbos de ligação em predicados nominais de estado transitório.",
                "Dentro do próprio Sintagma Nominal, colado ao núcleo substantivo ao qual se refere.",
                "Exclusivamente dentro do vocativo em correspondências oficiais dirigidas a prefeitos.",
                "No meio de duas orações coordenadas adversativas sem nenhum substantivo por perto."
            ],
            "O adjunto adnominal opera internamente no Sintagma Nominal, orbitando diretamente o seu núcleo substantivo."
        ),
        # Q04 (D)
        (
            "Em quais funções sintáticas da oração o Adjunto Adnominal pode estar presente?",
            [
                "Apenas no sujeito simples, sendo proibido em objetos e predicados nominais.",
                "Apenas em orações que não possuem nenhum tipo de sujeito gramatical expresso.",
                "Exclusivamente dentro de orações poéticas que contêm versos rimados de cordel.",
                "Em qualquer termo da oração que contenha um núcleo substantivo (sujeito, objetos, predicativos).",
                "Apenas em cartas de reclamação enviadas a empresas de transporte público municipal."
            ],
            "Como todo termo com núcleo substantivo aceita modificadores, o adjunto adnominal pode habitar qualquer função."
        ),
        # Q05 (E)
        (
            "Quais são as cinco classes morfológicas que podem exercer a função de Adjunto Adnominal?",
            [
                "Verbo, advérbio, preposição, conjunção e interjeição.",
                "Substantivo, verbo transitivo, verbo intransitivo, cópula e conectivo.",
                "Pronome pessoal reto, pronome de tratamento, advérbio de tempo e vocativo.",
                "Apenas adjetivos puros e locuções adverbiais de modo suave.",
                "Artigos, adjetivos, locuções adjetivas, pronomes adjetivos e numerais adjetivos."
            ],
            "As cinco classes de natureza adjetiva que atuam como adjunto adnominal são: artigo, adjetivo, locução, pronome e numeral."
        ),
        # Q06 (B)
        (
            "Identifique na frase 'O jovem pesquisador descobriu uma nova vacina' as palavras que desempenham a função de artigos determinantes:",
            [
                "As palavras 'pesquisador' e 'vacina'.",
                "Os artigos 'O' e 'uma'.",
                "Os adjetivos 'jovem' e 'nova'.",
                "O verbo 'descobriu' e o substantivo 'vacina'.",
                "Apenas a palavra 'jovem' colocada antes do verbo."
            ],
            "Os artigos definidos e indefinidos ('O' e 'uma') exercem com exclusividade a função de adjuntos adnominais."
        ),
        # Q07 (C)
        (
            "Em 'Os dedicados estudantes realizaram projetos brilhantes', quais termos são adjetivos adjuntos adnominais?",
            [
                "Os substantivos 'estudantes' e 'projetos'.",
                "O verbo 'realizaram' e o artigo 'Os'.",
                "Os adjetivos 'dedicados' e 'brilhantes'.",
                "Apenas o substantivo 'estudantes' no plural.",
                "Apenas o artigo definido 'Os' no início da oração."
            ],
            "Os adjetivos 'dedicados' (caracteriza estudantes) e 'brilhantes' (caracteriza projetos) são adjuntos adnominais."
        ),
        # Q08 (D)
        (
            "O que é uma locução adjetiva em função de Adjunto Adnominal?",
            [
                "Uma frase inteira que expressa um comando de dever em textos normativos da lei.",
                "Um verbo auxiliar acompanhado de particípio em tempos verbais compostos.",
                "Um advérbio terminado em -mente que modifica o sentido de outro advérbio.",
                "Uma expressão formada por preposição e substantivo com valor equivalente ao de um adjetivo.",
                "Um tipo de conjunção que une duas orações independentes em períodos compostos."
            ],
            "A locução adjetiva é a reunião de preposição e substantivo com valor unificado de adjetivo ('dia de sol' = ensolarado)."
        ),
        # Q09 (E)
        (
            "Na oração 'Aquele meu velho dicionário continha muitas palavras raras', quais palavras são pronomes adjuntos adnominais?",
            [
                "As palavras 'velho' e 'raras'.",
                "As palavras 'dicionário' e 'palavras'.",
                "O verbo 'continha' e o substantivo 'memórias'.",
                "Apenas o adjetivo 'raras' no final da linha.",
                "Os pronomes 'Aquele', 'meu' e 'muitas'."
            ],
            "Pronomes demonstrativos ('Aquele'), possessivos ('meu') e indefinidos ('muitas') acompanham núcleos substantivos."
        ),
        # Q10 (A)
        (
            "No exemplo 'Três atletas conquistaram o primeiro lugar no torneio', quais termos funcionam como numerais quantificadores e ordenadores junto aos nomes?",
            [
                "Os numerais 'Três' e 'primeiro'.",
                "Os substantivos 'atletas' e 'lugar'.",
                "O verbo 'conquistaram' e a preposição 'no'.",
                "Apenas a palavra 'lugar' colocada após o numeral.",
                "Apenas o substantivo próprio que dá nome ao torneio."
            ],
            "Os numerais 'Três' (cardinal) e 'primeiro' (ordinal) quantificam e ordenam substantivos, atuando como adjuntos adnominais."
        ),
        # Q11 (C)
        (
            "Considere o sujeito: 'Os dois jovens biólogos marinhos'. Qual é o substantivo núcleo e quantos adjuntos adnominais o cercam?",
            [
                "Núcleo: 'jovens'; possui dois adjuntos adnominais.",
                "Núcleo: 'marinhos'; possui três adjuntos adnominais.",
                "Núcleo: 'biólogos'; cercado por quatro adjuntos adnominais (Os, dois, jovens, marinhos).",
                "Núcleo: 'dois'; cercado por um adjetivo explicativo.",
                "Não há núcleo substantivo definido no sintagma nominal."
            ],
            "O núcleo é 'biólogos'; 'Os' (artigo), 'dois' (numeral), 'jovens' (adjetivo) e 'marinhos' (adjetivo) são 4 adjuntos."
        ),
        # Q12 (D)
        (
            "Na frase 'A equipe recolheu amostras botânicas raras', os adjuntos adnominais 'botânicas' e 'raras' habitam qual termo?",
            [
                "O predicativo do sujeito de estado permanente.",
                "O sujeito simples da oração afirmativa.",
                "O adjunto adverbial de lugar da expedição.",
                "O Objeto Direto (cujo núcleo é 'amostras').",
                "O vocativo de chamamento solene da equipe."
            ],
            "O sintagma 'amostras botânicas raras' atua como Objeto Direto do VTD recolher; os adjetivos são seus adjuntos adnominais."
        ),
        # Q13 (E)
        (
            "Em 'Os cientistas necessitavam de ferramentas de precisão', a locução 'de precisão' funciona sintaticamente como:",
            [
                "Objeto indireto do verbo necessitar na oração.",
                "Adjunto adverbial de instrumento de pesquisa.",
                "Predicativo do sujeito que qualifica os cientistas.",
                "Sujeito paciente que realiza as investigações.",
                "Adjunto adnominal do núcleo substantivo 'ferramentas' (dentro do objeto indireto)."
            ],
            "'De ferramentas de precisão' é o OI; 'ferramentas' é o núcleo e 'de precisão' é locução adjetiva / adjunto adnominal."
        ),
        # Q14 (A)
        (
            "Em relação à concordância, como os adjuntos adnominais comportam-se com o núcleo substantivo?",
            [
                "Concordam compulsoriamente em gênero (masculino/feminino) e número (singular/plural) com o núcleo.",
                "Ficam sempre no singular masculino independentemente da forma do substantivo.",
                "Concordam apenas com o verbo principal da oração em tempo e modo verbal.",
                "Devem ser flexionados apenas no plural feminino em textos acadêmicos.",
                "Não sofrem nenhum tipo de flexão por serem palavras morfologicamente invariáveis."
            ],
            "Adjuntos adnominais flexionam-se para harmonizar em gênero e número com o substantivo núcleo regente."
        ),
        # Q15 (B)
        (
            "De que maneira prática podemos distinguir a função de um Adjunto Adnominal da função de um Predicativo?",
            [
                "O adjunto adnominal fica fora do sintagma nominal e o predicativo fica colado ao substantivo.",
                "O adjunto adnominal fica dentro do sintagma nominal; o predicativo fica fora, mediado por verbo.",
                "O adjunto adnominal só aparece em frases negativas e o predicativo em perguntas diretas.",
                "O predicativo é formado apenas por artigos e o adjunto adnominal por verbos intransitivos.",
                "Nenhum dos dois termos pode ser expresso por adjetivos da língua portuguesa."
            ],
            "O adjunto adnominal é termo interno do sintagma nominal; o predicativo é termo do predicado ligado por verbo."
        ),
        # Q16 (D)
        (
            "O que acontece com o Adjunto Adnominal quando o substantivo núcleo é deslocado na oração?",
            [
                "Ele permanece no local de origem sem se movimentar pelo período.",
                "Ele transforma-se automaticamente em um vocativo entre vírgulas.",
                "Ele é compulsoriamente apagado para não sobrecarregar a frase.",
                "Ele desloca-se junto com o substantivo, pois é parte indissociável do sintagma.",
                "Ele passa a funcionar como um advérbio de tempo no final da linha."
            ],
            "Pelo teste de deslocamento, o adjunto adnominal viaja junto com o seu substantivo núcleo para onde ele for."
        ),
        # Q17 (E)
        (
            "Qual adjetivo simples corresponde semanticamente à locução adjetiva 'de chuva' em 'dia de chuva'?",
            [
                "Solar.",
                "Aquático.",
                "Térmico.",
                "Terrestre.",
                "Pluvial."
            ],
            "A locução 'de chuva' equivale eruditamente ao adjetivo 'pluvial' (relativo às chuvas)."
        ),
        # Q18 (A)
        (
            "Na oração 'O vento forte derrubou duas árvores antigas', quantos adjuntos adnominais existem ao todo?",
            [
                "Quatro: 'O' e 'forte' (no sujeito); 'duas' e 'antigas' (no objeto direto).",
                "Dois: apenas os artigos colocados no início da oração.",
                "Um: apenas a palavra 'antigas' no final da frase.",
                "Três: 'O', 'vento' e 'derrubou' em sequência direta.",
                "Nenhum, pois a frase é composta apenas por termos essenciais e integrantes."
            ],
            "Sujeito [O vento forte]: 2 adjuntos ('O', 'forte'); Objeto [duas árvores antigas]: 2 adjuntos ('duas', 'antigas'). Total = 4."
        ),
        # Q19 (B)
        (
            "Em 'A casa de praia pertencia aos meus avós maternos', a expressão 'de praia' funciona como:",
            [
                "Adjunto adverbial de lugar onde a casa foi construída.",
                "Adjunto adnominal que especifica o tipo de casa no sujeito.",
                "Objeto indireto do verbo pertencer na oração afirmativa.",
                "Predicativo do sujeito que indica um estado temporário.",
                "Complemento nominal que sofre a ação do verbo morar."
            ],
            "'De praia' caracteriza o substantivo concreto 'casa' dentro do Sintagma Nominal Sujeito --> Adjunto Adnominal."
        ),
        # Q20 (C)
        (
            "Por que os termos acessórios (como os adjuntos adnominais) são vitais para a qualidade textual?",
            [
                "Porque aumentam o tamanho do texto para preencher folhas de redações longas.",
                "Porque substituem a necessidade de pontuação gramatical e de concordância verbal.",
                "Porque conferem precisão, caracterização rica, nuances e clareza informativa ao discurso.",
                "Porque são obrigatórios para que as orações tenham sentido estritamente literal.",
                "Porque impedem que os leitores façam perguntas interpretativas sobre a mensagem."
            ],
            "Sem adjuntos adnominais, o texto seria genérico e pobre; eles fornecem matizes, delimitações e especificidade."
        )
    ]

    q_data_inter = [
        # Q21 (D)
        (
            "Observe as duas orações:\n1. Os alunos atentos compreenderam a matéria difícil.\n2. Os alunos compreenderam a matéria atentos.\nQual análise sintática e semântica diferencia o termo 'atentos'?",
            [
                "Em 1 e 2 'atentos' é predicativo do sujeito de estado passageiro e momentâneo.",
                "Em 1 e 2 'atentos' é adjunto adnominal restritivo colado ao substantivo alunos.",
                "Em 1 'atentos' é adjunto adverbial de modo e em 2 é objeto direto da compreensão.",
                "Em 1 'atentos' é Adjunto Adnominal (restringe quais alunos entenderam); em 2 é Predicativo do Sujeito (estado no momento).",
                "Em 1 temos uma figura de linguagem poética e em 2 temos um erro de concordância nominal."
            ],
            "Em 1, 'atentos' delimita o sujeito dentro do SN (Adjunto Adnominal); em 2, indica estado circunstancial (Predicativo)."
        ),
        # Q22 (E)
        (
            "Qual teste prático comprova que 'atentos' é Predicativo na frase 'Os alunos compreenderam a matéria atentos'?",
            [
                "O fato de a palavra não poder ser flexionada no feminino plural em nenhuma hipótese.",
                "A exigência de que a palavra venha sempre acompanhada por preposições gramaticais.",
                "A impossibilidade de ler a oração em voz alta sem fazer pausas respiratórias longas.",
                "A necessidade de colocar a palavra entre parênteses para indicar que é um comentário.",
                "Sua mobilidade sintática independente: pode iniciar a frase ('Atentos, os alunos...') ou vir entre vírgulas."
            ],
            "O predicativo tem mobilidade e autonomia no predicado; o adjunto adnominal está preso ao substantivo núcleo."
        ),
        # Q23 (A)
        (
            "Em relação à permanência do atributo, qual alternativa expressa a distinção entre Adjunto Adnominal e Predicativo?",
            [
                "O adjunto adnominal indica atributo permanente, contínuo ou próprio; o predicativo expressa estado passageiro ou ocasional.",
                "O adjunto adnominal indica estado passageiro que dura poucos segundos; o predicativo indica qualidade que nunca muda.",
                "Ambos expressam exclusivamente sensações térmicas de frio e calor em dias de inverno rigoroso.",
                "O predicativo só pode qualificar objetos inanimados e o adjunto adnominal qualifica apenas seres humanos.",
                "Nenhum dos dois termos pode ser utilizado para descrever características de personagens em contos."
            ],
            "O adjunto adnominal denota caracterização inerente/duradoura; o predicativo sinaliza condição temporária/circunstancial."
        ),
        # Q24 (B)
        (
            "Considere o substantivo abstrato com preposição nos dois enunciados:\n1. A crítica do jornalista incomodou o diretor da peça.\n2. A crítica ao jornalista gerou protestos da categoria.\nQual critério define o termo 'do jornalista' em 1?",
            [
                "Critério passivo: o jornalista foi criticado por alguém, logo é complemento nominal.",
                "Critério ativo: o jornalista praticou a ação de criticar (agente da ação), logo é Adjunto Adnominal.",
                "Critério espacial: o jornalista estava dentro da sala de teatro, logo é adjunto adverbial.",
                "Critério temporal: a crítica aconteceu durante a manhã, logo é vocativo explicativo.",
                "Critério pronominal: o termo pode ser substituído por um numeral cardinal sem alteração."
            ],
            "Com substantivo abstrato derivado de verbo, o termo com sentido ativo/agente funciona como Adjunto Adnominal."
        ),
        # Q25 (C)
        (
            "Na oração 'Puxaram-lhe os cabelos durante a brincadeira no recreio', qual é a função sintática do pronome 'lhe'?",
            [
                "Objeto indireto do verbo puxar com preposição gramatical obrigatória.",
                "Objeto direto paciente que sofre as ações descritas pelos colegas.",
                "Adjunto adnominal com valor possessivo, equivalendo semanticamente a 'seus cabelos'.",
                "Sujeito simples indeterminado que realiza o ato de puxar na escola.",
                "Predicativo do sujeito que qualifica o estado de espírito da criança."
            ],
            "Quando associado a partes do corpo ou posse ('puxaram seus cabelos'), o pronome oblíquo 'lhe' atua como Adjunto Adnominal."
        ),
        # Q26 (D)
        (
            "Para não confundir termos preposicionados, como diferenciar o Adjunto Adnominal de um Adjunto Adverbial?",
            [
                "O adjunto adnominal modifica um verbo e o adjunto adverbial modifica um adjetivo unificado.",
                "O adjunto adverbial é termo integrante e o adjunto adnominal é termo essencial da oração.",
                "O adjunto adnominal só aceita numerais ordinais e o adjunto adverbial pronomes pessoais retos.",
                "O adjunto adnominal liga-se a um substantivo; o adjunto adverbial liga-se a verbo, adjetivo ou advérbio.",
                "Nenhum dos dois termos pode ser empregado em textos narrativos ou informativos."
            ],
            "O adjunto adnominal refere-se estritamente ao nome (substantivo); o adjunto adverbial gravita ao redor do verbo/adjetivo/advérbio."
        ),
        # Q27 (E)
        (
            "Em qual das alternativas a locução destacada funciona como Adjunto Adnominal de um substantivo?",
            [
                "Os estudantes caminhavam com entusiasmo pelas avenidas floridas da cidade.",
                "A professora falava com muita clareza durante a apresentação do conteúdo.",
                "O navio cargueiro partiu de madrugada em direção ao porto marítimo do norte.",
                "O agricultor arava a terra fértil com o trator moderno da cooperativa agrícola.",
                "O copo de cristal caiu da mesa redonda e partiu-se em dezenas de pedaços pequenos."
            ],
            "'De cristal' caracteriza o substantivo concreto 'copo' dentro do sintagma nominal --> Adjunto Adnominal."
        ),
        # Q28 (A)
        (
            "Identifique a locução adjetiva que NÃO possui um adjetivo simples correspondente de uso comum em português:",
            [
                "Mesa de vidro.",
                "Amor de mãe (materno).",
                "Luz do sol (solar).",
                "Água da chuva (pluvial).",
                "Vento da tarde (vespertino)."
            ],
            "Expressões que indicam matéria como 'de vidro', 'de plástico', 'de madeira' funcionam como locuções sem adjetivo unificado usual."
        ),
        # Q29 (B)
        (
            "Em textos descritivos científicos, qual é o principal papel dos adjuntos adnominais?",
            [
                "Substituir os substantivos para tornar a leitura misteriosa e aberta a interpretações.",
                "Especificar com exatidão características botânicas, anatômicas ou físicas de espécimes estudados.",
                "Criar diálogos bem-humorados entre cientistas fictícios de histórias em quadrinhos.",
                "Evitar o uso de números e porcentagens em relatórios de pesquisas laboratoriais.",
                "Obrigar os leitores a consultarem enciclopédias antigas antes de iniciarem os estudos."
            ],
            "Em textos de divulgação científica, os adjuntos adnominais conferem precisão taxonômica, rigor e discriminação visual."
        ),
        # Q30 (C)
        (
            "Considere o sujeito: 'Todas as quatro novas propostas pedagógicas da escola'. Quantos adjuntos adnominais cercam o núcleo 'propostas'?",
            [
                "Apenas um: o adjetivo 'novas'.",
                "Dois: o artigo 'as' e o numeral 'quatro'.",
                "Quatro: 'Todas' (pronome), 'as' (artigo), 'quatro' (numeral), 'novas' (adjetivo) e 'da escola' (locução).",
                "Nenhum, pois todos os termos são complementos nominais obrigatórios.",
                "Três: 'Todas', 'quatro' e 'pedagógicas'."
            ],
            "O núcleo é 'propostas'; os satélites são: 'Todas', 'as', 'quatro', 'novas', 'pedagógicas', 'da escola' (5 adjuntos determinadores)."
        ),
        # Q31 (D)
        (
            "Observe as orações:\n1. Os cidadãos conscientes votaram nas eleições.\n2. Conscientes, os cidadãos votaram nas eleições.\nO que a mudança de posição de 'conscientes' provoca no sentido da frase?",
            [
                "Nenhuma alteração, mantendo o mesmo sentido e a mesma função sintática.",
                "A frase 1 é uma oração interrogativa e a frase 2 é uma oração exclamativa de alegria.",
                "Em 1 a palavra é um verbo no pretérito e em 2 é um pronome demonstrativo composto.",
                "Em 1 restringe (apenas os cidadãos que eram conscientes votaram); em 2 generaliza (todos votaram e estavam conscientes naquele ato).",
                "Em 2 a palavra passa a funcionar como objeto direto do verbo votar."
            ],
            "O adjunto adnominal (frase 1) restringe o universo do substantivo; o predicativo (frase 2) predica sobre a totalidade do sujeito."
        ),
        # Q32 (E)
        (
            "Em 'Vários passageiros perderam os seus voos matutinos', qual termo destacado é um pronome indefinido adjunto adnominal?",
            [
                "O verbo 'perderam'.",
                "O artigo definido 'os'.",
                "O pronome possessivo 'seus'.",
                "O adjetivo 'matutinos'.",
                "O pronome indefinido 'Vários'."
            ],
            "'Vários' acompanha o substantivo 'passageiros' determinando-o de modo indefinido --> Pronome Adjetivo / Adjunto Adnominal."
        ),
        # Q33 (A)
        (
            "Qual é a diferença entre um numeral substantivo e um numeral adjetivo (adjunto adnominal)?",
            [
                "O numeral adjetivo acompanha um substantivo caracterizando-o; o numeral substantivo substitui o nome na oração.",
                "O numeral substantivo é sempre par e o numeral adjetivo é obrigatoriamente ímpar.",
                "O numeral adjetivo indica dinheiro e o numeral substantivo indica distâncias em quilômetros.",
                "Nenhum numeral pode ser utilizado como termo da oração na língua portuguesa culta.",
                "O numeral adjetivo só aceita números ordinais e o numeral substantivo números cardinais."
            ],
            "Numeral adjetivo atua como adjunto ('dois livros'); numeral substantivo atua como núcleo ('os dois chegaram')."
        ),
        # Q34 (B)
        (
            "Na oração da voz passiva 'A floresta foi consumida pelo fogo destruidor', qual termo é o adjunto adnominal dentro do agente da passiva?",
            [
                "O substantivo 'floresta'.",
                "O adjetivo 'destruidor' (e a contração 'pelo').",
                "A locução verbal 'foi consumida'.",
                "O substantivo 'fogo'.",
                "Apenas o pronome relativo que introduz a oração."
            ],
            "O agente da passiva é 'pelo fogo destruidor'; o núcleo é 'fogo' e 'destruidor' atua como seu Adjunto Adnominal."
        ),
        # Q35 (C)
        (
            "Considere a frase ambígua: 'O turista fotografou o guia com a câmera nova'. Qual é a causa da ambiguidade sintática?",
            [
                "A falta de concordância entre o substantivo turista e o verbo fotografou no pretérito.",
                "O uso de termos estrangeiros que não foram traduzidos para a língua portuguesa oficial.",
                "A dúvida sobre se 'com a câmera nova' é adjunto adverbial de instrumento do fotógrafo ou adjunto adnominal do guia.",
                "A presença de dois sujeitos compostos que disputavam a posse do equipamento fotográfico.",
                "A ausência de pontuação final que impede a leitura correta do enunciado afirmativo."
            ],
            "A locução preposicionada pode ligar-se ao verbo (Adjunto Adverbial do ato de fotografar) ou ao substantivo guia (Adjunto Adnominal)."
        ),
        # Q36 (D)
        (
            "Em 'O rio Amazonas atravessa planícies imensas da América do Sul', como o termo 'Amazonas' é classificado sintaticamente?",
            [
                "Adjunto adnominal do substantivo rio.",
                "Objeto direto do verbo atravessar na oração.",
                "Predicativo do sujeito de estado permanente.",
                "Aposto especificativo que individualiza o substantivo genérico rio.",
                "Vocativo de chamamento lírico das águas fluviais."
            ],
            "Nomes próprios que individualizam substantivos genéricos sem vírgulas funcionam como Aposto Especificativo."
        ),
        # Q37 (E)
        (
            "Na frase 'A antiga cidade colonial preservava suas tradições culturais', quais termos são adjuntos adnominais do sujeito 'cidade'?",
            [
                "Apenas o artigo 'A'.",
                "Apenas o adjetivo 'antiga'.",
                "O verbo 'preservava' e o pronome 'suas'.",
                "O substantivo 'tradições' e o adjetivo 'culturais'.",
                "O artigo 'A', o adjetivo 'antiga' e o adjetivo 'colonial'."
            ],
            "O Sintagma Nominal Sujeito [A antiga cidade colonial] possui o núcleo 'cidade' e 3 adjuntos adnominais: 'A', 'antiga' e 'colonial'."
        ),
        # Q38 (A)
        (
            "Analise os enunciados:\n1. A comissão considerou o projeto inovador.\n2. A comissão elaborou um projeto inovador.\nQual é a função do termo 'inovador' em 1 e 2?",
            [
                "Em 1 é Predicativo do Objeto (atribuído pelo julgamento do sujeito); em 2 é Adjunto Adnominal (qualidade própria do projeto).",
                "Em 1 e 2 é adjunto adnominal que modifica o substantivo projeto dentro do sintagma.",
                "Em 1 e 2 é predicativo do sujeito que expressa a opinião da comissão julgadora.",
                "Em 1 é adjunto adverbial de modo e em 2 é objeto indireto com preposição implícita.",
                "Em 1 é sujeito da oração passiva e em 2 é predicado verbo-nominal composto."
            ],
            "Em 1, 'inovador' é qualidade outorgada pela ação do verbo considerar (Predicativo); em 2, é modificador estável do nome (Adjunto)."
        ),
        # Q39 (B)
        (
            "Em 'Encontrei meus velhos cadernos empoeirados na estante', quais são os adjuntos adnominais do núcleo 'cadernos'?",
            [
                "Apenas o verbo 'Encontrei' conjugado no pretérito.",
                "Os termos 'meus' (pronome adjetivo), 'velhos' (adjetivo) e 'empoeirados' (adjetivo).",
                "O substantivo 'estante' e a preposição 'em' da locução.",
                "Apenas a palavra 'velhos' colocada antes do substantivo.",
                "Nenhum, pois cadernos é um objeto direto sem nenhum modificador."
            ],
            "O sintagma do objeto [meus velhos cadernos empoeirados] tem núcleo 'cadernos' e 3 adjuntos adnominais."
        ),
        # Q40 (C)
        (
            "Por que substantivos geográficos como 'O Brasil', 'A Argentina' e 'O Japão' costumam vir antecedidos por artigos adjuntos adnominais?",
            [
                "Porque a gramática proíbe que nomes de países sejam utilizados sem numerais ordinais.",
                "Porque o artigo atua como predicativo do sujeito indicando a riqueza econômica das nações.",
                "Por convenção de uso linguístico que determina e particulariza o topônimo como adjunto adnominal.",
                "Porque sem o artigo as palavras perderiam o seu significado geográfico no mapa múndi.",
                "Porque esses substantivos foram inventados por navegadores portugueses do século quinze."
            ],
            "O artigo diante de topônimos individualiza e particulariza o substantivo geográfico, funcionando como adjunto adnominal."
        )
    ]

    q_data_dif = [
        # Q41 (D)
        (
            "Considere o contraste pericial entre as duas construções:\nI. Os marinheiros assustados abandonaram o navio em chamas.\nII. Assustados, os marinheiros abandonaram o navio em chamas.\nQual fundamentação sintática comprova a diferente classificação de 'assustados'?",
            [
                "Em I 'assustados' é predicativo do objeto e em II é adjunto adnominal de modo suave.",
                "Em I e II 'assustados' exerce a mesma função de adjunto adnominal do núcleo marinheiros.",
                "Em I 'assustados' é vocativo e em II é sujeito paciente de uma oração passiva analítica.",
                "Em I 'assustados' é Adjunto Adnominal (integra o SN Sujeito e restringe o grupo); em II é Predicativo do Sujeito (estado transitório móvel).",
                "Em II a palavra comete um desvio de concordância nominal ao iniciar a oração afirmativa."
            ],
            "Alternativa (D).",
            "Analisar a inserção sintagmática: em I, 'assustados' compõe o bloco inseparável do sujeito [Os marinheiros assustados], delimitando-o como Adjunto Adnominal.",
            "Observar a mobilidade em II: o termo isolado por vírgula expressa o estado passageiro da totalidade dos marinheiros, configurando Predicativo do Sujeito."
        ),
        # Q42 (E)
        (
            "Analise os enunciados com substantivo abstrato derivado de ação:\n1. O apoio da diretoria fortaleceu a greve dos professores.\n2. O apoio à diretoria surpreendeu os líderes sindicais.\nQual critério da agência distingue os termos preposicionados?",
            [
                "Ambos os termos são objetos indiretos que completam a ação do substantivo abstrato apoio.",
                "Em 1 o termo é complemento nominal passivo e em 2 é adjunto adnominal de posse material.",
                "Em 1 o termo é adjunto adverbial de companhia e em 2 é predicativo do sujeito transitório.",
                "Ambos os termos são adjuntos adnominais, pois iniciam-se pela mesma preposição gramatical.",
                "Em 1 'da diretoria' tem sentido ativo/agente (a diretoria apoia --> Adjunto Adnominal); em 2 'à diretoria' tem sentido passivo/paciente (a diretoria é apoiada --> Complemento Nominal)."
            ],
            "Alternativa (E).",
            "Aplicar o teste de voz: em 1, a diretoria pratica o ato de apoiar --> sentido ativo/agente caracteriza Adjunto Adnominal.",
            "Aplicar o teste em 2: a diretoria é o alvo paciente que recebe o apoio de outrem --> sentido passivo/paciente caracteriza Complemento Nominal."
        ),
        # Q43 (A)
        (
            "Na oração 'O cirurgião experiente examinou-lhe os olhos atentos', qual é a correta identificação funcional dos termos 'experiente', 'lhe' e 'atentos'?",
            [
                "'Experiente' é Adjunto Adnominal (do sujeito); 'lhe' é Adjunto Adnominal possessivo ('seus olhos'); 'atentos' é Adjunto Adnominal (do objeto).",
                "'Experiente' é predicativo do sujeito; 'lhe' é objeto indireto clássico; 'atentos' é adjunto adverbial de modo.",
                "'Experiente' é objeto direto; 'lhe' é sujeito composto; 'atentos' é vocativo entre vírgulas.",
                "Todos os três termos funcionam como predicativos do sujeito em um predicado verbo-nominal triplo.",
                "'Experiente' é aposto explicativo; 'lhe' é objeto direto; 'atentos' é predicativo do objeto."
            ],
            "Alternativa (A).",
            "Identificar os modificadores diretos dos substantivos: 'experiente' qualifica o sujeito 'cirurgião' (Adjunto Adnominal).",
            "Constatar que 'lhe' equivale a 'seus olhos' (Adjunto Adnominal de posse) e 'atentos' qualifica 'olhos' dentro do SN objeto (Adjunto Adnominal)."
        ),
        # Q44 (B)
        (
            "Considere o sintagma nominal extenso:\n'Todas as suas três antigas medalhas de ouro maciço foram roubadas do cofre.'\nQual é o núcleo do sujeito e quais são os seus adjuntos adnominais?",
            [
                "Núcleo: 'ouro'; adjuntos: 'Todas', 'três', 'antigas' e 'maciço'.",
                "Núcleo: 'medalhas'; adjuntos: 'Todas' (pronome), 'as' (artigo), 'suas' (pronome), 'três' (numeral), 'antigas' (adjetivo) e 'de ouro maciço' (locução).",
                "Núcleo: 'antigas'; adjuntos: 'Todas', 'as', 'suas' e 'medalhas'.",
                "Núcleo: 'três'; adjuntos: 'medalhas', 'antigas' e 'cofre'.",
                "O sintagma não possui núcleo substantivo por ser uma oração passiva sem agente."
            ],
            "Alternativa (B).",
            "Localizar o substantivo principal que comanda as concordâncias: 'medalhas' é o núcleo do sujeito.",
            "Catalogar os 6 determinantes e qualificadores satélites: 'Todas', 'as', 'suas', 'três', 'antigas' e 'de ouro maciço' atuam como Adjuntos Adnominais."
        ),
        # Q45 (C)
        (
            "Observe as orações com adjetivos pospostos ao objeto:\n1. O juiz declarou o réu culpado perante a assembleia.\n2. O policial prendeu o réu culpado perto da fronteira.\nQual justificativa sintática distingue 'culpado' em 1 e em 2?",
            [
                "Em 1 é adjunto adnominal restritivo e em 2 é predicativo do sujeito paciente.",
                "Em 1 e 2 'culpado' exerce rigorosamente a mesma função de predicativo do objeto.",
                "Em 1 'culpado' é Predicativo do Objeto (atribuído pelo ato do juiz); em 2 é Adjunto Adnominal (qualidade inerente que já existia).",
                "Em 1 é adjunto adverbial de modo e em 2 é objeto indireto com preposição oculta.",
                "Nenhuma das duas construções atende aos padrões da sintaxe normativa da língua culta."
            ],
            "Alternativa (C).",
            "Em 1, o réu não era previamente culpado perante a corte; torna-se culpado pelo julgamento do verbo (Predicativo do Objeto).",
            "Em 2, o adjetivo 'culpado' restringe e identifica qual réu foi preso (aquele que já era culpado) --> Adjunto Adnominal."
        ),
        # Q46 (D)
        (
            "Na oração 'Viram as crianças correndo assustadas pelo pátio', como a mobilidade e o sentido de 'assustadas' revelam sua função sintática?",
            [
                "Trata-se de um adjunto adverbial de tempo que indica em qual momento as crianças corriam.",
                "Trata-se de um objeto direto preposicionado estilístico que evita ambiguidade com o pátio.",
                "Trata-se de um adjunto adnominal preso indissociavelmente ao núcleo substantivo crianças.",
                "Trata-se de Predicativo do Objeto, pois indica o estado transitório em que as crianças se encontravam no instante da visualização.",
                "Trata-se de um aposto enumerativo que lista as ações desenvolvidas durante o intervalo."
            ],
            "Alternativa (D).",
            "Observar que 'assustadas' qualifica o objeto direto 'as crianças' fora de seu sintagma imediato.",
            "Constatar que expressa um estado emocional momentâneo e dinâmico, caracterizando o Predicativo do Objeto."
        ),
        # Q47 (E)
        (
            "Por que locuções formadas por preposição associada a substantivo concreto (como 'anel de ouro', 'casa de pedra', 'mesa de madeira') são SEMPRE Adjuntos Adnominais?",
            [
                "Porque substantivos concretos não aceitam a presença de adjetivos qualificadores simples.",
                "Porque essas locuções só podem ser empregadas em orações que contêm verbos intransitivos de ação.",
                "Porque substantivos concretos exigem compulsoriamente a presença de pronomes oblíquos possessivos.",
                "Porque essas expressões indicam apenas o preço em dinheiro cobrado pelos comerciantes da feira.",
                "Porque substantivos concretos não denotam ações, processos nem sentimentos, tornando impossível a existência de sentido passivo (Complemento Nominal)."
            ],
            "Alternativa (E).",
            "Lembrar que o Complemento Nominal só ocorre ligado a substantivos abstratos, adjetivos e advérbios.",
            "Constatar que com substantivos concretos (anel, casa, mesa) a locução preposicionada é invariavelmente Adjunto Adnominal."
        ),
        # Q48 (A)
        (
            "Considere as frases:\n1. A produção de café do Brasil aumentou neste trimestre.\n2. A destruição das florestas revoltou os ambientalistas.\nQual análise sintática classifica os termos 'de café' e 'das florestas'?",
            [
                "'De café' é Adjunto Adnominal (especifica o tipo de produção); 'das florestas' é Complemento Nominal (as florestas são destruídas/paciente).",
                "Ambos os termos são objetos indiretos que completam verbos transitivos colocados no pretérito.",
                "Ambos os termos são adjuntos adnominais, pois ambos são introduzidos pela preposição de.",
                "'De café' é complemento nominal e 'das florestas' é adjunto adverbial de lugar da mata.",
                "'De café' é sujeito simples da oração e 'das florestas' é predicativo do sujeito paciente."
            ],
            "Alternativa (A).",
            "Analisar o primeiro termo: 'café' especifica a espécie do produto agrícola gerado --> Adjunto Adnominal delimitador.",
            "Analisar o segundo termo: 'florestas' é o paciente que sofre o ato de destruir pelo agente --> Complemento Nominal."
        ),
        # Q49 (B)
        (
            "Analise o excerto descritivo:\n'Aquele velho casarão de fazenda colonial erguia suas paredes grossas de taipa sobre a colina verdejante.'\nQuais são todos os adjuntos adnominais do substantivo 'casarão' e do substantivo 'paredes'?",
            [
                "De casarão: apenas o artigo 'A'; de paredes: apenas a palavra 'sobre'.",
                "De casarão: 'Aquele' (pronome), 'velho' (adjetivo) e 'de fazenda colonial' (locução); de paredes: 'suas' (pronome), 'grossas' (adjetivo) e 'de taipa' (locução).",
                "De casarão: 'erguia' e 'paredes'; de paredes: 'casarão' e 'colina'.",
                "Ambos os substantivos não possuem nenhum adjunto adnominal por serem núcleos isolados.",
                "De casarão: apenas 'colina verdejante'; de paredes: apenas 'Aquele velho'."
            ],
            "Alternativa (B).",
            "Isolar o SN sujeito [Aquele velho casarão de fazenda colonial]: núcleo 'casarão', cercado por 3 adjuntos adnominais.",
            "Isolar o SN objeto [suas paredes grossas de taipa]: núcleo 'paredes', cercado por 3 adjuntos adnominais ('suas', 'grossas', 'de taipa')."
        ),
        # Q50 (C)
        (
            "Em contos literários, o emprego intencional de múltiplos adjuntos adnominais qualificadores em um personagem produz qual efeito discursivo?",
            [
                "Cria um ritmo acelerado de aventura onde as personagens não têm tempo para conversar.",
                "Elimina a necessidade de descrever os cenários geográficos onde a história se passa.",
                "Densifica a caracterização física e psicológica, moldando a percepção visual e afetiva do leitor sobre a figura narrada.",
                "Faz com que o leitor confunda o protagonista com o antagonista principal do enredo.",
                "Obriga o narrador a utilizar exclusivamente o foco narrativo em terceira pessoa onisciente."
            ],
            "Alternativa (C).",
            "Analisar a função estilística dos adjuntos adnominais adjetivos na construção da imagem literária.",
            "Reconhecer que o detalhamento morfológico minucioso ancora a imaginação do leitor em traços plásticos e emotivos densos."
        ),
        # Q51 (D)
        (
            "Considere a manchete: 'Comunidade ribeirinha protesta contra a poluição das águas por produtos químicos'. Qual é a função sintática de 'das águas' e 'por produtos químicos'?",
            [
                "Ambos os termos são adjuntos adverbiais de instrumento da agressão ecológica.",
                "'Das águas' é adjunto adnominal e 'por produtos químicos' é objeto indireto com preposição.",
                "Ambos os termos são complementos nominais que completam o verbo protestar no presente.",
                "'Das águas' é Complemento Nominal (as águas sofrem a poluição) e 'por produtos químicos' é Adjunto Adnominal com valor de agente causador.",
                "'Das águas' é sujeito paciente e 'por produtos químicos' é predicativo do objeto."
            ],
            "Alternativa (D).",
            "Analisar 'poluição das águas': as águas recebem passivamente o dano poluente --> Complemento Nominal.",
            "Analisar 'poluição por produtos químicos': os produtos químicos são os agentes produtores da poluição --> Adjunto Adnominal agente."
        ),
        # Q52 (E)
        (
            "Em uma frase com adjuntos adnominais coordenados, como 'Ela usava um vestido longo, elegante e de seda pura', que recurso morfológico combinatório ocorreu?",
            [
                "O emprego exclusivo de advérbios de modo sem presença de nenhum adjetivo qualificativo.",
                "A repetição de pronomes possessivos de terceira pessoa que indicam posse territorial.",
                "O uso de verbos intransitivos conjugados no particípio passado da língua culta.",
                "A criação de um período composto por subordinação substantiva subjetiva indireta.",
                "A coordenação harmoniosa de adjetivos simples ('longo', 'elegante') com uma locução adjetiva ('de seda pura') em torno do mesmo núcleo."
            ],
            "Alternativa (E).",
            "Observar a estrutura sintagmática: o núcleo 'vestido' é qualificado por múltiplos satélites equivalentes em função sintática.",
            "Reconhecer que adjetivos simples e locuções adjetivas podem coordenar-se legitimamente como Adjuntos Adnominais do mesmo substantivo."
        ),
        # Q53 (A)
        (
            "Considere o predicado nominal: 'A recompensa dos vencedores foi uma brilhante vitória histórica'. Quais termos são adjuntos adnominais do predicativo do sujeito 'vitória'?",
            [
                "Os termos 'uma' (artigo indefinido), 'brilhante' (adjetivo) e 'histórica' (adjetivo).",
                "Apenas o verbo de ligação 'foi' conjugado no pretérito perfeito do indicativo.",
                "Os substantivos 'recompensa' e 'vencedores' colocados no início da oração.",
                "Apenas o adjetivo 'brilhante' posicionado imediatamente antes do núcleo.",
                "Não existem adjuntos adnominais em orações que possuem predicados nominais de estado."
            ],
            "Alternativa (A).",
            "Identificar o Sintagma Nominal Predicativo do Sujeito: [uma brilhante vitória histórica], cujo núcleo é 'vitória'.",
            "Constatar que 'uma' (artigo), 'brilhante' (adjetivo) e 'histórica' (adjetivo) são seus Adjuntos Adnominais internos."
        ),
        # Q54 (B)
        (
            "Analise a nuance expressiva ao substituir a locução pelo adjetivo: 'amor de mãe' versus 'amor materno'. Que sutil alteração estilística a crítica linguística aponta?",
            [
                "Nenhuma alteração, pois ambas as expressões têm rigorosamente o mesmo valor emotivo e poético.",
                "A locução 'de mãe' evoca proximidade afetiva, calor humano e espontaneidade; o adjetivo 'materno' soa mais formal e institucional.",
                "A locução 'de mãe' comete um erro gramatical que deve ser evitado em textos formais escolares.",
                "O adjetivo 'materno' só pode ser empregado para qualificar animais silvestres em zoológicos.",
                "A expressão 'de mãe' é um adjunto adverbial de instrumento e 'materno' é um predicativo do sujeito."
            ],
            "Alternativa (B).",
            "Avaliar a dimensão semântico-estilística da língua: a sinonímia perfeita é ilusão na textura do texto vivo.",
            "Reconhecer que locuções com substantivos básicos ('de mãe') carregam maior densidade afetiva imediata que derivados eruditos ('materno')."
        ),
        # Q55 (C)
        (
            "Em relação ao uso de pronomes demonstrativos como adjuntos adnominais, observe: 'Esta semana estudamos sintaxe; aquela semana foi de provas'. Qual é a precisão temporal dos pronomes?",
            [
                "Ambos os pronomes indicam momentos futuros que ainda não aconteceram no ano letivo.",
                "'Esta' indica o passado muito distante e 'aquela' indica o presente imediato da conversa.",
                "'Esta' indica o tempo presente e próximo do falante; 'aquela' indica um tempo passado remoto ou distante.",
                "Ambos os pronomes funcionam como advérbios de lugar que indicam a sala de aula do colégio.",
                "O pronome 'aquela' é um erro de concordância que deveria ser substituído por essa."
            ],
            "Alternativa (C).",
            "Mobilizar os valores deêiticos temporais dos pronomes demonstrativos adjuntos adnominais.",
            "Reconhecer que 'esta' refere-se ao período presente em curso; 'aquela' demarca o tempo pretérito afastado no horizonte temporal."
        ),
        # Q56 (D)
        (
            "Na oração 'Machado de Assis, o genial fundador da Academia Brasileira de Letras, escreveu romances inesquecíveis', quais termos são adjuntos adnominais dentro do aposto explicativo?",
            [
                "Apenas os nomes próprios 'Machado' e 'Assis' colocados no início da frase.",
                "O verbo transitivo direto 'escreveu' e o adjetivo 'inesquecíveis'.",
                "Apenas o substantivo 'romances' que funciona como núcleo do objeto direto.",
                "O artigo 'o', o adjetivo 'genial' e a locução 'da Academia Brasileira de Letras' (que qualificam o núcleo 'fundador').",
                "O aposto não possui nenhum adjunto adnominal por ser um termo isolado por vírgulas."
            ],
            "Alternativa (D).",
            "Analisar o Sintagma Nominal do Aposto: [o genial fundador da Academia Brasileira de Letras], com núcleo 'fundador'.",
            "Identificar que 'o' (artigo), 'genial' (adjetivo) e a locução 'da Academia...' orbitam o núcleo como seus Adjuntos Adnominais."
        ),
        # Q57 (E)
        (
            "Considere a oração com elipse do substantivo: 'O estudante comprou o caderno novo e a irmã escolheu o usado'. O que o termo 'usado' representa na segunda oração?",
            [
                "Um verbo intransitivo no particípio que não aceita complementos diretos.",
                "Um adjunto adverbial de tempo que indica quando a compra foi realizada na loja.",
                "Um sujeito paciente que sofre a ação de escolher sem a presença de ninguém.",
                "Um vocativo de chamamento solene dirigido aos funcionários da papelaria do bairro.",
                "Um adjetivo em função de Adjunto Adnominal que qualifica o núcleo elíptico substantivo ('caderno')."
            ],
            "Alternativa (E).",
            "Identificar a elipse do núcleo substantivo 'caderno' na segunda oração para evitar repetição deselegante.",
            "Constatar que o adjetivo 'usado' sustenta a referência, continuando a operar sintaticamente como Adjunto Adnominal do núcleo omitido."
        ),
        # Q58 (A)
        (
            "Em redações argumentativas do 7º ano, qual é o risco do acúmulo excessivo e descontrolado de adjuntos adnominais adjetivos?",
            [
                "Provocar prolixidade, adjetivação vazia e perda de clareza objetiva na defesa das ideias centrais.",
                "Obrigar o professor a atribuir nota máxima automática pela beleza artística dos parágrafos.",
                "Fazer com que todas as orações se transformem em períodos compostos por coordenação sindética.",
                "Impedir que os corretores consigam identificar os verbos principais das orações.",
                "Garantir que a redação seja selecionada obrigatoriamente para publicações em revistas científicas."
            ],
            "Alternativa (A).",
            "Analisar a sobriedade estilística da dissertação: a adjetivação excessiva amortece a força dos argumentos e gera superficialidade retórica.",
            "Reconhecer que o domínio maduro dos adjuntos adnominais exige seleção criteriosa, econômica e funcional dos qualificadores."
        ),
        # Q59 (B)
        (
            "Considere o par:\n1. Os bravos soldados enfrentaram o perigo com dignidade.\n2. Os soldados bravos enfrentaram o perigo com dignidade.\nComo a anteposição do adjetivo 'bravos' em 1 altera o matiz estilístico em relação a 2?",
            [
                "Na frase 1 a palavra é um verbo de ação e na frase 2 é um pronome demonstrativo neutro.",
                "Em 1 o adjetivo anteposto adquire tom enfático, poético e valorativo; em 2 o adjetivo posposto tem valor lógico e restritivo.",
                "Em ambas as frases o adjetivo funciona como predicativo do sujeito de estado passageiro.",
                "A anteposição em 1 comete um erro de sintaxe que exige a inserção de vírgulas obrigatórias.",
                "Em 2 a palavra passa a funcionar como advérbio de modo que modifica o verbo enfrentar."
            ],
            "Alternativa (B).",
            "Analisar a estilística da ordem dos termos no sintagma nominal: adjetivo antes do substantivo ('bravos soldados') ganha tom afetivo/retórico.",
            "Observar que o adjetivo após o substantivo ('soldados bravos') opera prioritariamente como delimitador lógico-restritivo."
        ),
        # Q60 (C)
        (
            "Ao concluir o estudo do Adjunto Adnominal no 7º ano, qual síntese teórica expressa a sua importância para a competência escritora do estudante?",
            [
                "Garante apenas a memorização mecânica de cinco classes de palavras para testes de gramática.",
                "Serve exclusivamente para permitir a escrita de poesias rimadas de acordo com as regras do soneto clássico.",
                "Capacita o jovem a esculpir seus sintagmas nominais com precisão, selecionando modificadores que enriquecem o texto sem prolixidade e com absoluto domínio de concordância.",
                "Substitui a necessidade de estudar transitividade verbal, figuras de linguagem e estrutura de parágrafos argumentativos.",
                "Obriga os estudantes a utilizarem apenas substantivos concretos acompanhados por três locuções adjetivas em todas as frases."
            ],
            "Alternativa (C).",
            "Articular a habilidade EF07LP08 da BNCC com a produção textual autônoma e qualificada.",
            "Reconhecer que dominar o adjunto adnominal empodera o estudante para a lapidação consciente de sua voz autoral e clareza comunicativa."
        )
    ]

    all_q = []
    # 1-20
    for idx, (enunc, alts, res) in enumerate(q_data_basico, 1):
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, res, "basico"))
    # 21-40
    for idx_offset, (enunc, alts, res) in enumerate(q_data_inter, 1):
        idx = idx_offset + 20
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, res, "intermediario"))
    # 41-60
    for idx_offset, (enunc, alts, res, et1, et2) in enumerate(q_data_dif, 1):
        idx = idx_offset + 40
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, (res, et1, et2), "dificil"))

    body = frontmatter
    current_sec = "basico"
    for q in all_q:
        idx, enunc, alts, gab, res_data, dif = q
        if dif == "intermediario" and current_sec == "basico":
            body += "\n## Nível Intermediário (Questões 21 a 40)\n\n"
            current_sec = "intermediario"
        elif dif == "dificil" and current_sec == "intermediario":
            body += "\n## Nível Difícil (Questões 41 a 60)\n\n"
            current_sec = "dificil"

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF07LP08 | dificuldade: {dif} | objeto: termos-acessorios-adjunto-adnominal -->\n"
        body += tag
        body += f"### Questão {idx:02d}\n\n"
        body += f"{enunc}\n\n"
        body += f"a) {alts[0]}\n"
        body += f"b) {alts[1]}\n"
        body += f"c) {alts[2]}\n"
        body += f"d) {alts[3]}\n"
        body += f"e) {alts[4]}\n\n"
        body += f"> **Gabarito:** {gab}\n>\n"

        if dif in ("basico", "intermediario"):
            body += f"> **Resolução:** Alternativa ({gab}). {res_data}\n\n"
        else:
            res_txt, et1, et2 = res_data
            body += f"> **Resolução:** {res_txt}\n>\n"
            body += f"> - **Etapa 1:** {et1}\n>\n"
            body += f"> - **Etapa 2:** {et2}\n\n"

    body += """---

## Referências

- BECHARA, Evanildo. **Moderna Gramática Portuguesa**. 39. ed. Rio de Janeiro: Nova Fronteira, 2019.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília: MEC/SEB, 2018.
- CASTILHO, Ataliba T. de. **Nova Gramática do Português Brasileiro**. São Paulo: Contexto, 2010.
- CUNHA, Celso; CINTRA, Lindley. **Nova Gramática do Português Contemporâneo**. 7. ed. Rio de Janeiro: Lexikon, 2017.
- ROCHA LIMA, Carlos Henrique da. **Gramática Normativa da Língua Portuguesa**. 55. ed. Rio de Janeiro: José Olympio, 2018.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

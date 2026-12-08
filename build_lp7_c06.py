# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 7º Ano - Capítulo 06
Objeto: Concordância Nominal: O Princípio Harmônico do Sintagma Nominal, Regras Gerais e Casos Especiais
Habilidades BNCC: EF07LP06, EF07LP10
"""

import sys
import difflib
import re

gabaritos = [
    # 01-05
    'A', 'B', 'C', 'D', 'E',
    # 06-10
    'B', 'C', 'D', 'E', 'A',
    # 11-15
    'C', 'D', 'E', 'A', 'B',
    # 16-20
    'D', 'E', 'A', 'B', 'C',
    # 21-25
    'E', 'A', 'B', 'C', 'D',
    # 26-30
    'A', 'C', 'E', 'B', 'D',
    # 31-35
    'B', 'D', 'A', 'C', 'E',
    # 36-40
    'C', 'E', 'B', 'D', 'A',
    # 41-45
    'D', 'A', 'C', 'E', 'B',
    # 46-50
    'E', 'B', 'D', 'A', 'C',
    # 51-55
    'A', 'B', 'D', 'C', 'E',
    # 56-60
    'E', 'D', 'C', 'B', 'A'
]

counts = {k: gabaritos.count(k) for k in 'ABCDE'}
assert counts == {'A': 12, 'B': 12, 'C': 12, 'D': 12, 'E': 12}, f"Desbalanceado: {counts}"

raw_questions = [
    # -------------------------------------------------------------
    # BÁSICO (Q01 - Q20)
    # -------------------------------------------------------------
    # Q01 (A)
    (
        "Como se enuncia o princípio fundamental da concordância nominal na língua portuguesa?",
        [
            "O artigo, o adjetivo, o pronome e o numeral concordam em gênero e número com o substantivo.",
            "O substantivo deve concordar compulsoriamente com o verbo em modo e tempo.",
            "O adjetivo permanece sempre invariável no gênero masculino singular.",
            "O pronome possessivo concorda apenas com o predicativo do objeto direto.",
            "O artigo indefinido flexiona-se unicamente nas orações interrogativas diretas."
        ],
        "A concordância nominal é a harmonia que faz artigos, adjetivos, pronomes adjetivos e numerais acompanharem o substantivo."
    ),
    # Q02 (B)
    (
        "No sintagma 'As duas jovens dedicadas', qual é o substantivo núcleo que orienta a flexão dos outros termos?",
        [
            "O artigo 'As'.",
            "O substantivo 'jovens'.",
            "O numeral 'duas'.",
            "O adjetivo 'dedicadas'.",
            "Todo o sintagma não possui núcleo nominal."
        ],
        "'Jovens' é o substantivo que atua como polo atrator; 'as', 'duas' e 'dedicadas' gravitam ao redor dele no plural feminino."
    ),
    # Q03 (C)
    (
        "Qual é a forma adequada de agradecimento para uma mulher ao concluir uma apresentação formal?",
        [
            "'Muito obrigado a todos os presentes'.",
            "'Muito obrigados pelo carinho recebido'.",
            "'Muito obrigada a todos os ouvintes'.",
            "'Muito obrigade pela calorosa recepção'.",
            "'Obrigadaço a toda a comissão examinadora'."
        ],
        "A palavra 'obrigado' funciona como adjetivo e deve concordar em gênero com quem fala: mulher diz 'obrigada'."
    ),
    # Q04 (D)
    (
        "Em relação à palavra 'menos', qual é a orientação da norma-padrão quanto à sua flexão?",
        [
            "Deve flexionar-se para o feminino 'menas' diante de substantivos femininos.",
            "Varia no plural 'menoses' quando antecede substantivos masculinos.",
            "Recebe flexão facultativa apenas em conversas informais de família.",
            "É uma palavra invariável, sendo incorreto o emprego da forma 'menas'.",
            "Só deve ser utilizada antes de números pares no plural."
        ],
        "'Menos' é advérbio/palavra invariável; portanto, nunca muda de forma na língua culta (não existe 'menas')."
    ),
    # Q05 (E)
    (
        "Observe a placa na entrada do parque: 'É proibido entrada'. Por que o adjetivo 'proibido' está no masculino?",
        [
            "Porque entrada é um substantivo masculino na história da língua.",
            "Porque a palavra parque atrai o adjetivo para o masculino singular.",
            "Porque placas de sinalização não aceitam adjetivos femininos.",
            "Porque se trata de um erro grave de concordância segundo todos os manuais.",
            "Porque o substantivo 'entrada' não está acompanhado de artigo ou determinante."
        ],
        "Expressões como 'é proibido' ficam no masculino quando o substantivo não vem determinado por artigo ('É proibido entrada')."
    ),
    # Q06 (B)
    (
        "Agora veja a frase: 'É proibida a entrada de estranhos'. Por que o adjetivo assumiu a forma feminina?",
        [
            "Porque estranhos é uma palavra masculina no plural.",
            "Porque o substantivo 'entrada' está determinado pelo artigo feminino 'a'.",
            "Porque o verbo de ligação exige adjetivo feminino no predicativo.",
            "Porque a frase contém uma preposição de posse na estrutura.",
            "Porque foi empregado o modo imperativo afirmativo na mensagem."
        ],
        "Com a presença do artigo 'a', a expressão impessoal passa a concordar com o substantivo determinado ('É proibida a entrada')."
    ),
    # Q07 (C)
    (
        "No aviso da secretaria 'Seguem anexas as declarações escolares', por que a palavra 'anexas' foi flexionada?",
        [
            "Porque se trata de um advérbio de modo de entrega dos papéis.",
            "Porque 'seguem' é um verbo transitivo direto no tempo futuro.",
            "Porque 'anexo' é adjetivo e concorda com o substantivo feminino plural 'declarações'.",
            "Porque palavras iniciadas por vogal exigem terminação feminina plural.",
            "Porque a preposição em está oculta no início da mensagem escrita."
        ],
        "O termo 'anexo' tem valor adjetivo e concorda em gênero e número com o substantivo a que se refere ('as declarações anexas')."
    ),
    # Q08 (D)
    (
        "Se o aviso fosse formulado com a locução 'em anexo', qual seria a forma correta?",
        [
            "'Seguem em anexas as declarações escolares'.",
            "'Seguem em anexos os relatórios da diretoria'.",
            "'Seguem em anexa a lista de presença final'.",
            "'Seguem em anexo as declarações escolares'.",
            "'Seguem em anexos todas as cartas arquivadas'."
        ],
        "A locução adverbial 'em anexo' é estritamente invariável na norma culta, independentemente do gênero ou número do substantivo."
    ),
    # Q09 (E)
    (
        "Em 'A menina mesma organizou os livros na biblioteca', a palavra 'mesma' é flexionada porque:",
        [
            "Atua como advérbio modificador do verbo organizar.",
            "Trata-se de uma conjunção comparativa subordinativa.",
            "Funciona como substantivo abstrato do predicado verbal.",
            "Exerce o papel de objeto direto preposicionado.",
            "Funciona como pronome demonstrativo reforçativo que concorda com 'A menina'."
        ],
        "'Mesmo' com sentido de 'próprio' tem função pronominal e concorda com o termo a que se refere ('ela mesma', 'ele mesmo')."
    ),
    # Q10 (A)
    (
        "Identifique a opção em que a concordância nominal está inteiramente CORRETA:",
        [
            "Aqueles jovens mesmos confeccionaram os cartazes para a feira.",
            "Aqueles jovens mesmo confeccionaram os cartazes para a feira.",
            "Aqueles jovens mesmas confeccionaram os cartazes para a feira.",
            "Aqueles jovens mesminho confeccionaram os cartazes para a feira.",
            "Aqueles jovens em mesmo confeccionaram os cartazes para a feira."
        ],
        "'Mesmos' concorda em gênero masculino e número plural com o sujeito 'Aqueles jovens'."
    ),
    # Q11 (C)
    (
        "Em 'Os sentinelas permaneceram alerta durante a noite escura', a palavra 'alerta' fica no singular porque:",
        [
            "Houve omissão intencional da terminação de plural pelo autor.",
            "Concorda em gênero com a noite escura na oração invertida.",
            "Funciona como advérbio com o sentido de 'atentamente' ou em estado de prontidão.",
            "O substantivo sentinelas pertence à classe dos numerais cardinais.",
            "Palavras terminadas na vogal 'a' não admitem flexão no plural."
        ],
        "Na função de advérbio (com sentido de 'em estado de vigilância'), a palavra 'alerta' permanece invariável."
    ),
    # Q12 (D)
    (
        "Qual das frases abaixo apresenta a flexão correta do pronome 'próprio'?",
        [
            "As professoras próprio elaboraram o cronograma dos exames.",
            "As professoras próprias elaborou o cronograma dos exames.",
            "As professoras próprio elaborou o cronograma dos exames.",
            "As professoras próprias elaboraram o cronograma dos exames.",
            "As professoras em própria elaboraram o cronograma dos exames."
        ],
        "'Próprio' concorda em gênero feminino e número plural com o substantivo 'professoras' ('as professoras próprias')."
    ),
    # Q13 (E)
    (
        "Em 'Ela comeu meia maçã antes do início da caminhada', a palavra 'meia' foi flexionada no feminino porque:",
        [
            "Funciona como advérbio de intensidade que modula a maçã.",
            "É uma conjunção que une dois termos do predicado verbal.",
            "Atua como preposição essencial de posse e matéria fracionada.",
            "Representa uma interjeição de espanto da personagem.",
            "É um numeral fracionário que concorda com o substantivo feminino 'maçã'."
        ],
        "Quando significa 'metade de uma unidade', 'meio' atua como numeral fracionário e concorda com o substantivo ('meia maçã')."
    ),
    # Q14 (A)
    (
        "Observe a sentença: 'A estudante estava meio cansada após a prova longa'. A palavra 'meio' não variou porque:",
        [
            "Funciona como advérbio de intensidade, significando 'um pouco'.",
            "Concorda com o sujeito masculino implícito na narrativa.",
            "Sofreu elipse da letra 'a' por motivos de pronúncia rápida.",
            "Trata-se de um substantivo concreto que indica o meio físico.",
            "É uma palavra proibida de flexionar antes de adjetivos longos."
        ],
        "Na acepção de 'um pouco', 'meio' é advérbio de intensidade; como advérbio, é invariável ('meio cansada', 'meio tonta')."
    ),
    # Q15 (B)
    (
        "Ao agradecerem ao motorista da van escolar, qual termo os garotos devem empregar: 'Os garotos disseram muito _____ ao motorista'?",
        [
            "obrigada",
            "obrigados",
            "obrigado",
            "obrigade",
            "em obrigado"
        ],
        "Sendo o sujeito masculino plural ('Os garotos'), o adjetivo de agradecimento deve flexionar-se no masculino plural ('obrigados')."
    ),
    # Q16 (D)
    (
        "Em 'Compramos bastantes livros para a biblioteca comunitária', a palavra 'bastantes' foi ao plural porque:",
        [
            "Atua como advérbio de modo associado ao verbo comprar.",
            "Trata-se de um predicativo do objeto direto indefinido.",
            "É uma conjunção explicativa que conecta duas orações.",
            "Funciona como pronome indefinido que acompanha e quantifica o substantivo 'livros'.",
            "Substitui o sujeito agente da oração na voz passiva."
        ],
        "Equivalendo a 'muitos/muitas', 'bastante' atua como pronome indefinido adjetivo e deve concordar com o substantivo ('bastantes livros')."
    ),
    # Q17 (E)
    (
        "Na sentença 'Os atletas treinaram bastante para a competição', qual justificativa explica a forma invariável de 'bastante'?",
        [
            "Concorda com o substantivo masculino singular 'treino'.",
            "Sofreu redução fonética típica da oralidade dos desportistas.",
            "Trata-se de um pronome possessivo com valor de indeterminação.",
            "Refere-se ao substantivo 'competição' que está no singular.",
            "Atua como advérbio de intensidade modificando o verbo 'treinar'."
        ],
        "Quando modifica um verbo, um adjetivo ou outro advérbio (com sentido de 'muito'), 'bastante' é advérbio invariável."
    ),
    # Q18 (A)
    (
        "Selecione a oração em que a palavra 'menos' foi empregada de acordo com a norma culta:",
        [
            "Hoje havia menos pessoas na fila da biblioteca escolar.",
            "Hoje havia menas pessoas na fila da biblioteca escolar.",
            "Hoje havia menas gente reunida no pátio do colégio.",
            "Ela estava com menas pressa para entregar os testes.",
            "Havia menas tarefas acumuladas na mesa do coordenador."
        ],
        "A forma 'menas' não existe na norma-padrão da língua portuguesa; deve-se usar sempre 'menos' ('menos pessoas')."
    ),
    # Q19 (B)
    (
        "Em 'Água pura é bom para a saúde', por que a palavra 'bom' não concorda com 'água'?",
        [
            "Porque água é substantivo uniforme que recusa adjetivos.",
            "Porque o substantivo 'água' é tomado em sentido geral, sem artigo determinante.",
            "Porque a palavra saúde atrai os adjetivos para o gênero masculino.",
            "Porque o adjetivo bom só pode ser flexionado no plural formal.",
            "Porque o verbo ser é impessoal e anula as regras de concordância."
        ],
        "Sem determinante, o substantivo em expressões com verbo de ligação mantém o adjetivo neutro/masculino ('Água é bom')."
    ),
    # Q20 (C)
    (
        "Como ficaria a oração anterior se o substantivo viesse determinado por artigo: '_____ água pura é _____ para a saúde'?",
        [
            "A / bom",
            "Uma / bom",
            "A / boa",
            "Essa / bom",
            "Toda / bom"
        ],
        "Com a presença do artigo determinante feminino ('A água pura'), o predicativo deve concordar obrigatoriamente: 'é boa'."
    ),

    # -------------------------------------------------------------
    # INTERMEDIÁRIO (Q21 - Q40)
    # -------------------------------------------------------------
    # Q21 (E)
    (
        "Considere: 'O jovem comprou casaco e sapato _____'. Se o adjetivo estiver no plural, qual a forma correta?",
        [
            "nova",
            "novas",
            "novidade",
            "novamente",
            "novos"
        ],
        "Quando o adjetivo qualifica dois substantivos de mesmo gênero (masculinos), a concordância no plural faz-se no masculino ('novos')."
    ),
    # Q22 (A)
    (
        "Na frase 'O fazendeiro colheu laranja e maçã saborosas', a concordância ocorreu porque:",
        [
            "O adjetivo foi para o plural concordando com os dois substantivos femininos.",
            "Maçã é a palavra mais distante do adjetivo na oração composta.",
            "Houve atração estilística pelo verbo colher no tempo pretérito.",
            "O adjetivo concorda apenas com o núcleo do sujeito da frase.",
            "Trata-se de um caso excepcional de voz passiva sintética pronominal."
        ],
        "Diante de dois substantivos do mesmo gênero (laranja e maçã = femininos), o adjetivo posposto vai para o feminino plural ('saborosas')."
    ),
    # Q23 (B)
    (
        "Em 'Ele comprou camisa e sapato novo', o adjetivo 'novo' concorda com:",
        [
            "A palavra camisa, por ser o termo mais importante do período.",
            "Apenas o substantivo mais próximo ('sapato'), caso permitido pela norma.",
            "Os dois substantivos reunidos por elipse do pronome pessoal.",
            "O sujeito da oração por se tratar de um predicativo do sujeito.",
            "Nenhum termo, mantendo-se em forma neutra invariável."
        ],
        "Quando o adjetivo posposto qualifica múltiplos substantivos, pode concordar com a soma (novos) ou apenas com o mais próximo ('sapato novo')."
    ),
    # Q24 (C)
    (
        "Observe a oração: 'Encontramos maravilhosa praia e parque'. Por que o adjetivo está no feminino singular?",
        [
            "Porque praia e parque juntos formam um substantivo feminino coletivo.",
            "Porque a palavra parque atua como adjunto adverbial de tempo matinal.",
            "Porque, anteposto a múltiplos substantivos, o adjetivo concorda com o mais próximo ('praia').",
            "Porque o adjetivo anteposto deve sempre terminar na vogal 'a'.",
            "Porque o verbo encontrar anula a concordância com termos masculinos."
        ],
        "Regra clássica: adjetivo anteposto a dois ou mais substantivos concorda obrigatoriamente com o substantivo mais próximo ('maravilhosa praia')."
    ),
    # Q25 (D)
    (
        "Como deve ser a concordância em: 'Encontramos maravilhoso _____ e _____ na serra fluminense'?",
        [
            "praia e lago",
            "cachoeira e rio",
            "floresta e vale",
            "parque e praia",
            "cidade e bosque"
        ],
        "Estando o adjetivo anteposto no masculino singular ('maravilhoso'), o primeiro substantivo a sucedê-lo deve ser masculino ('parque')."
    ),
    # Q26 (A)
    (
        "Analise: 'Paciência é necessário' versus 'A paciência é necessária'. O que motivou a mudança na terminação do adjetivo?",
        [
            "A presença do artigo definido 'A' determinando o substantivo na segunda frase.",
            "A alteração do modo do verbo de ligação na segunda oração.",
            "A inversão da ordem direta entre os termos essenciais da frase.",
            "A presença de uma preposição oculta após o verbo de ligação.",
            "A exigência de rima poética entre paciência e necessária."
        ],
        "Sem determinante, o adjetivo permanece invariável no masculino ('é necessário'); com determinante, concorda ('A paciência é necessária')."
    ),
    # Q27 (C)
    (
        "Assinale a alternativa que preenche corretamente as lacunas: 'Elas _____ disseram que estavam _____ cansadas'.",
        [
            "mesmo / meias",
            "mesmas / meias",
            "mesmas / meio",
            "mesmo / meio",
            "em mesmas / meio"
        ],
        "'Elas mesmas' (pronome adjetivo concorda com o pronome) e 'meio cansadas' ('meio' é advérbio de intensidade = invariável)."
    ),
    # Q28 (E)
    (
        "Em 'Os atletas correram bastantes quilômetros e ficaram bastante esgotados', as palavras 'bastante' são, na ordem:",
        [
            "Advérbio de modo e adjetivo qualificativo uniforme.",
            "Pronome indefinido plural e pronome possessivo singular.",
            "Dois advérbios de intensidade rigorosamente invariáveis.",
            "Dois adjetivos que concordam com o sujeito da oração.",
            "Pronome indefinido (flexionável) e advérbio de intensidade (invariável)."
        ],
        "'Bastantes quilômetros' (= muitos quilômetros, pronome indefinido); 'bastante esgotados' (= muito esgotados, advérbio modificando adjetivo)."
    ),
    # Q29 (B)
    (
        "Qual das frases abaixo apresenta concordância nominal em DESACORDO com a norma culta?",
        [
            "Seguem inclusos os documentos solicitados pelo departamento.",
            "A coordenadora pedagógica falou com menas segurança hoje.",
            "É proibida a circulação de veículos pesados nesta rua estreita.",
            "Os jovens mesmos consertaram o computador danificado da sala.",
            "A garota estava meio receosa diante da nova professora de matemática."
        ],
        "A palavra 'menos' é invariável; a forma 'menas' representa um erro segundo a norma-padrão da língua."
    ),
    # Q30 (D)
    (
        "Observe: 'A médica e o enfermeiro dedicados atenderam a comunidade'. O adjetivo 'dedicados' foi ao masculino plural porque:",
        [
            "O substantivo enfermeiro é mais importante do que médica.",
            "A palavra comunidade atrai os termos para o masculino genérico.",
            "Médica e enfermeiro são termos de uma oração subordinada adjetiva.",
            "Qualifica dois substantivos de gêneros diferentes pospostos, prevalecendo o masculino plural.",
            "O verbo atender rege compulsoriamente complementos no masculino plural."
        ],
        "Quando o adjetivo qualifica substantivos de gêneros diferentes pospostos (médica [fem.] + enfermeiro [masc.]), a soma vai ao masculino plural."
    ),
    # Q31 (B)
    (
        "Dentre as frases a seguir, qual aceita DUAS possibilidades legítimas de concordância nominal?",
        [
            "Seguem em anexo os relatórios financeiros do semestre.",
            "O estudante comprou caderno e caneta nova (ou novos).",
            "Ela estava meio preocupada com a nota final de biologia.",
            "É proibido entrada de pessoas não autorizadas no galpão.",
            "As meninas mesmas organizaram a festa de formatura da turma."
        ],
        "Adjetivo posposto a dois substantivos de gêneros diferentes pode concordar com o mais próximo ('caneta nova') ou com ambos ('caderno e caneta novos')."
    ),
    # Q32 (D)
    (
        "Na frase 'Os alunos viajaram sós durante as férias', por qual razão gramatical o vocábulo 'sós' recebeu a desinência de plural?",
        [
            "Trata-se de um advérbio de tempo que admite flexão no plural.",
            "Funciona como conjunção alternativa na estrutura do período.",
            "É uma interjeição que expressa a solidão dos viajantes.",
            "Funciona como adjetivo (equivalente a 'sozinhos') e concorda com 'Os alunos'.",
            "Trata-se de um pronome pessoal oblíquo átono em posição enclítica."
        ],
        "Quando equivale a 'sozinho(s)', a palavra 'só' tem valor de adjetivo predicativo e varia em número ('só' / 'sós')."
    ),
    # Q33 (A)
    (
        "Já no exemplo 'Eles só desejavam um pouco de silêncio para estudar', por que a palavra 'só' não sofre flexão de número?",
        [
            "Funciona como advérbio (com sentido de 'apenas' ou 'somente').",
            "Concorda com o pronome oblíquo que está oculto na frase.",
            "Trata-se de um adjetivo uniforme que não possui terminação de plural.",
            "Está posicionada antes de um verbo intransitivo de estado.",
            "Refere-se ao substantivo abstrato silêncio que está no singular."
        ],
        "Na acepção de 'apenas' ou 'somente', 'só' atua como advérbio ou palavra denotativa e permanece invariável."
    ),
    # Q34 (C)
    (
        "Preencha as lacunas com a concordância adequada: 'Seguem _____ às cartas os recibos _____ pela tesouraria'.",
        [
            "anexo / assinadas",
            "em anexo / assinada",
            "anexos / assinados",
            "anexas / assinados",
            "em anexos / assinado"
        ],
        "'Os recibos' é substantivo masculino plural; portanto: 'anexos' e 'assinados' concordam plenamente com ele."
    ),
    # Q35 (E)
    (
        "Considere: 'Estudo a língua e a cultura _____'. Qual opção mantém a concordância culta e elegante?",
        [
            "brasileiro",
            "brasileiras",
            "brasileirismos",
            "em brasileiro",
            "brasileira (ou brasileiras)"
        ],
        "Ambos os substantivos são femininos ('a língua e a cultura'); logo, o adjetivo pode ser 'brasileiras' (ambos) ou 'brasileira' (mais próximo)."
    ),
    # Q36 (C)
    (
        "Na sentença 'Ela parecia meia confusa com as explicações rápidas', o que a norma culta aponta?",
        [
            "A frase está perfeita, pois meia concorda com o pronome ela.",
            "Deveria ter sido usada a expressão 'em meia' com valor adverbial.",
            "Há erro de concordância: 'meio' é advérbio de intensidade e não deve flexionar.",
            "O adjetivo confusa deveria estar obrigatoriamente no masculino.",
            "O verbo parecer impede o emprego de qualquer advérbio de modo."
        ],
        "A palavra 'meio', quando significa 'um pouco', é advérbio e deve ficar invariável: 'meio confusa'."
    ),
    # Q37 (E)
    (
        "Observe: 'Envio-lhe _____ as certidões de nascimento solicitadas'. A expressão adequada para preencher a lacuna é:",
        [
            "em anexas",
            "anexo",
            "anexos",
            "incluso",
            "inclusas (ou em anexo)"
        ],
        "'As certidões' é feminino plural; o adjetivo concorda ('inclusas'). Se for usada a locução adverbial, usa-se 'em anexo'."
    ),
    # Q38 (B)
    (
        "Em 'Coragem é _____ para enfrentar desafios', a palavra correta para preencher a lacuna é:",
        [
            "necessária",
            "necessário",
            "necessários",
            "necessariíssima",
            "em necessário"
        ],
        "Como 'Coragem' não vem acompanhada de artigo ('A coragem'), o adjetivo predicativo permanece no masculino singular: 'é necessário'."
    ),
    # Q39 (D)
    (
        "Identifique a opção que aplica com total correção gramatical a expressão regulamentar 'é proibido/proibida':",
        [
            "É proibido a venda de bebidas alcoólicas para menores.",
            "É proibida venda de produtos não registrados no órgão competente.",
            "É proibidos a entrada de animais no estabelecimento hospitalar.",
            "É proibida a entrada de pessoas estranhas no recinto de exames.",
            "São proibido a circulação de pedestres na pista expressa da serra."
        ],
        "Havendo o artigo 'a' determinando o sujeito paciente ('a entrada'), a concordância feminina é mandatória: 'É proibida a entrada'."
    ),
    # Q40 (A)
    (
        "Em 'A diretora e o secretário assinaram os contratos _____', a concordância do adjetivo no plural deve ser:",
        [
            "respectivos",
            "respectiva",
            "respectivas",
            "em respectivo",
            "respectivamente"
        ],
        "O substantivo 'contratos' é masculino plural; logo, o adjetivo restritivo concorda plenamente: 'contratos respectivos'."
    ),

    # -------------------------------------------------------------
    # DIFÍCIL (Q41 - Q60) - Resoluções em Etapa 1 e Etapa 2
    # -------------------------------------------------------------
    # Q41 (D)
    (
        "Analise: (1) 'Remeto anexo as certidões' e (2) 'Remeto em anexo as certidões'. Como a norma culta avalia a correção dessas frases?",
        [
            "Ambas as frases estão inteiramente corretas de acordo com a gramática.",
            "Ambas as frases apresentam erro grave de regência verbal do verbo remeter.",
            "(1) está correta e (2) contém erro por empregar a preposição em com certidões.",
            "(1) está incorreta (deveria ser anexas) e (2) está correta com a locução invariável.",
            "(1) e (2) só são aceitas se o verbo estiver conjugado no tempo pretérito."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** Em (1), 'anexo' atua como adjetivo e deve concordar em gênero e número com o substantivo determinado ('as certidões anexas'); a forma no masculino singular é incorreta.\n>\n"
            "> - **Etapa 2:** Em (2), a expressão 'em anexo' é uma locução adverbial cristalizada, que permanece obrigatoriamente invariável na norma culta, estando plenamente correta."
        )
    ),
    # Q42 (A)
    (
        "Considere: 'Comprei livro e revista _____'. Quais formas do adjetivo são gramaticalmente aceitas para preencher a lacuna?",
        [
            "novos (concordando com a soma) ou nova (concordando com o mais próximo).",
            "Apenas novos, pois a soma de termos sempre anula a proximidade.",
            "Apenas nova, pois o substantivo feminino sempre prevalece sobre o masculino.",
            "Apenas novíssimos, exigindo obrigatoriamente o grau superlativo absoluto.",
            "novas ou novidade, dependendo do tempo do verbo comprar na oração."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** Quando um adjetivo posposto qualifica dois ou mais substantivos de gêneros distintos ('livro' [masc.] e 'revista' [fem.]), há duas regras possíveis.\n>\n"
            "> - **Etapa 2:** Pode-se concordar com o gênero masculino plural que abrange a totalidade ('livro e revista novos') ou concordar atrativamente com o termo mais próximo ('revista nova')."
        )
    ),
    # Q43 (C)
    (
        "Examine o enunciado: 'Vossa Excelência está _____ com os resultados'. Sendo o interlocutor um homem, qual a forma do adjetivo?",
        [
            "preocupada, pois pronomes de tratamento sempre exigem adjetivos femininos.",
            "preocupade, para garantir a neutralidade institucional do cargo ocupado.",
            "preocupado, pois a concordância do adjetivo faz-se com o sexo da pessoa a quem se refere.",
            "preocupados, porque pronomes iniciados por Vossa vão ao plural majestático.",
            "em preocupação, pois pronomes de tratamento proíbem o uso de adjetivos diretos."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** Embora o pronome de tratamento 'Vossa Excelência' possua forma gramatical feminina, a concordância dos adjetivos que a ele se referem é semântica (silepse de gênero).\n>\n"
            "> - **Etapa 2:** O adjetivo deve harmonizar-se com a identidade de gênero do indivíduo representado: homem -> 'preocupado'; mulher -> 'preocupada'."
        )
    ),
    # Q44 (E)
    (
        "Observe: 'As jogadoras estavam meio cansadas, mas elas mesmas decidiram continuar a partida'. Como analisar as palavras em destaque?",
        [
            "'Meio' é adjetivo flexionado incorretamente e 'mesmas' é pronome invariável.",
            "Ambas as palavras deveriam estar flexionadas no plural feminino por atração.",
            "'Meio' é conjunção subordinativa e 'mesmas' é partícula expletiva de ênfase.",
            "'Meio' é numeral fracionário e 'mesmas' é advérbio de afirmação modalizadora.",
            "'Meio' é advérbio de intensidade (invariável) e 'mesmas' é pronome adjetivo que concorda com 'elas'."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** 'Meio' funciona como advérbio modificador do adjetivo 'cansadas' (significando 'um tanto' ou 'parcialmente'), sendo absolutamente invariável.\n>\n"
            "> - **Etapa 2:** 'Mesmas' funciona como pronome demonstrativo reforçativo vinculado a 'elas', devendo concordar em gênero e número (feminino plural)."
        )
    ),
    # Q45 (B)
    (
        "Considere: 'Comemos _____ pizza e tomamos _____ copos de suco gelado'. A concordância adequada das lacunas é:",
        [
            "meio / bastantes",
            "meia / bastantes",
            "meia / bastante",
            "meio / bastante",
            "em meia / bastantes"
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** 'Meia pizza' expressa a fração de metade de uma unidade; trata-se de numeral fracionário que concorda com o substantivo feminino ('meia').\n>\n"
            "> - **Etapa 2:** 'Bastantes copos' quantifica um substantivo contável no plural (= muitos copos); atua como pronome adjetivo indefinido, variando no plural ('bastantes')."
        )
    ),
    # Q46 (E)
    (
        "Em 'A coordenadora pedagógica considerou o relatório e a ata _____', se a concordância for por soma, a terminação será:",
        [
            "concluída",
            "concluídas",
            "em conclusão",
            "conclusiva",
            "concluídos"
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** Os termos qualificados são 'o relatório' (masculino) e 'a ata' (feminino), constituindo dois núcleos substantivos de gêneros diferentes.\n>\n"
            "> - **Etapa 2:** Na concordância que engloba a totalidade dos elementos (soma), a norma gramatical determina que a flexão ocorra no masculino plural ('concluídos')."
        )
    ),
    # Q47 (B)
    (
        "Analise as afirmações sobre 'bastante': (I) 'Eles estudaram bastante'; (II) 'Havia bastantes dúvidas'. Qual a classificação morfológica?",
        [
            "Em (I) é pronome indefinido e em (II) é advérbio de intensidade.",
            "Em (I) é advérbio de intensidade (invariável) e em (II) é pronome indefinido adjetivo (variável).",
            "Ambas as ocorrências classificam-se como advérbios que modificam orações inteiras.",
            "Ambas as ocorrências classificam-se como pronomes adjetivos subordinados ao sujeito.",
            "Em (I) é conjunção consecutiva e em (II) é adjetivo qualificativo uniforme."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** Em (I), 'bastante' modula o verbo 'estudaram', indicando a intensidade do ato de estudar; por ser advérbio, permanece fixo no singular.\n>\n"
            "> - **Etapa 2:** Em (II), 'bastantes' acompanha o substantivo plural 'dúvidas' com sentido de 'muitas'; por ser pronome indefinido adjetivo, flexiona-se no plural."
        )
    ),
    # Q48 (D)
    (
        "Considere: 'A entrada para o espetáculo é _____ para estudantes credenciados'. Qual adjetivo preenche a frase corretamente?",
        [
            "gratuito",
            "em gratuito",
            "gratismente",
            "gratuita",
            "de gratuito"
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O núcleo do sujeito é o substantivo 'entrada', que se encontra explicitamente determinado pelo artigo definido feminino 'A' ('A entrada').\n>\n"
            "> - **Etapa 2:** O adjetivo predicativo deve concordar obrigatoriamente com o núcleo feminino determinado pelo artigo, assumindo a forma 'gratuita'."
        )
    ),
    # Q49 (A)
    (
        "Observe: 'Durante a tempestade de vento, as sentinelas mantiveram-se _____'. A forma correta da palavra é:",
        [
            "alerta",
            "alertas",
            "em alertas",
            "alertamente",
            "alertadas"
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** A palavra 'alerta' tem origem na interjeição italiana 'all'erta' ('em prontidão', 'de pé na torre') e funciona primordialmente como advérbio.\n>\n"
            "> - **Etapa 2:** Como advérbio associado ao estado vigilante do sujeito, a tradição gramatical normativa recomenda a manutenção da forma invariável ('alerta')."
        )
    ),
    # Q50 (C)
    (
        "Na oração 'A candidata respondeu: Muito _____, senhor examinador', qual termo preenche adequadamente a fala?",
        [
            "obrigado",
            "obrigados",
            "obrigada",
            "em obrigada",
            "obrigadíssimo"
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A palavra 'obrigado' provém da expressão 'sinto-me obrigado a retribuir o favor', comportando-se plenamente como adjetivo participial.\n>\n"
            "> - **Etapa 2:** Como o falante emissor do agradecimento é do gênero feminino ('A candidata'), o termo deve flexionar-se no feminino singular ('obrigada')."
        )
    ),
    # Q51 (A)
    (
        "Considere: 'Os livros da biblioteca custaram _____ de cinquenta reais'. Qual palavra preenche a lacuna com correção?",
        [
            "menos",
            "menas",
            "em menos",
            "menoses",
            "menormente"
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O vocábulo 'menos' expressa quantificação comparativa de inferioridade, pertencendo à classe das palavras gramaticalmente invariáveis.\n>\n"
            "> - **Etapa 2:** Independentemente do gênero ou número do substantivo que venha na sequência, a forma culta e oficial é invariavelmente 'menos'."
        )
    ),
    # Q52 (B)
    (
        "Em 'Os documentos seguem _____ aos relatórios trimestrais', qual das formas abaixo está em CONFORMIDADE com a norma culta?",
        [
            "em anexos",
            "anexos (ou em anexo)",
            "anexo simples",
            "em anexa",
            "anexada"
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O adjetivo 'anexo' concorda com 'Os documentos' (masculino plural) -> 'anexos'.\n>\n"
            "> - **Etapa 2:** Se for empregada a locução adverbial cristalizada 'em anexo', esta deve manter-se estritamente invariável ('em anexo')."
        )
    ),
    # Q53 (D)
    (
        "Observe as sentenças: (1) 'É necessário cautela' e (2) 'É necessária a cautela'. Por que a terminação do predicativo mudou?",
        [
            "Porque em (1) cautela é verbo no infinitivo e em (2) é substantivo concreto.",
            "Porque em (1) há um erro de digitação e a frase é rejeitada na língua padrão.",
            "Porque em (2) o verbo de ligação ser foi flexionado no modo subjuntivo.",
            "Porque a presença do artigo definido 'a' em (2) impõe a concordância no feminino.",
            "Porque em (1) a palavra cautela possui sentido de dúvida e em (2) de afirmação."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** Expressões formadas pelo verbo ser + adjetivo predicativo permanecem no masculino singular neutro quando o substantivo não possui determinante.\n>\n"
            "> - **Etapa 2:** Havendo a anteposição do artigo definido ('a cautela'), o adjetivo do predicativo passa a concordar compulsoriamente ('necessária')."
        )
    ),
    # Q54 (C)
    (
        "Em 'A jovem cientista e o coordenador do laboratório pareciam _____ com o resultado', a concordância por soma gera:",
        [
            "satisfeita",
            "satisfeitas",
            "satisfeitos",
            "em satisfação",
            "satisfatoriamente"
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** Os sujeitos que realizam a concordância pertencem a gêneros opostos: 'A cientista' (feminino) e 'o coordenador' (masculino).\n>\n"
            "> - **Etapa 2:** Quando o adjetivo predicativo qualifica sujeitos de gêneros distintos reunidos pela conjunção 'e', a flexão correta faz-se no masculino plural ('satisfeitos')."
        )
    ),
    # Q55 (E)
    (
        "Qual das seguintes frases apresenta desvio das normas de concordância nominal ensinadas no 7º ano?",
        [
            "Seguem em anexo todas as fichas de inscrição preenchidas pelos atletas.",
            "A entrada de pedestres desacompanhados de crachá é proibida neste setor.",
            "As meninas mesmas pintaram o mural de boas-vindas do colégio.",
            "Compramos bastantes livros novos para presentear os estudantes premiados.",
            "Os jovens voluntários comeram meia prato de salada no almoço coletivo."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A palavra 'prato' é um substantivo masculino singular ('o prato').\n>\n"
            "> - **Etapa 2:** O numeral fracionário 'meio' deve concordar em gênero com o substantivo regente; logo, a forma correta é 'meio prato' e não 'meia prato'."
        )
    ),
    # Q56 (E)
    (
        "Considere: 'Para a elaboração do projeto, tempo e dedicação foram _____'. Pela regra de soma, a lacuna deve ser preenchida com:",
        [
            "necessária",
            "necessárias",
            "em necessário",
            "necessidade",
            "necessários"
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** Temos dois núcleos de sujeito paciente: 'tempo' (substantivo masculino) e 'dedicação' (substantivo feminino).\n>\n"
            "> - **Etapa 2:** Na concordância totalizante (soma), o adjetivo predicativo assume o gênero masculino plural ('necessários')."
        )
    ),
    # Q57 (D)
    (
        "No período 'Encontramos rasgados o bilhete e a correspondência oficial', o que autoriza o adjetivo predicativo a assumir o plural masculino?",
        [
            "Trata-se de um erro grave, pois o adjetivo anteposto só pode concordar com o primeiro termo.",
            "Porque correspondência é um substantivo feminino abstrato de grande porte.",
            "Porque o verbo encontrar obriga a colocação de adjetivos no grau superlativo.",
            "Porque, na função de predicativo do objeto, o adjetivo anteposto pode concordar com a soma dos núcleos.",
            "Porque bilhete e correspondência formam um sujeito composto invertido da oração."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** Quando funciona como predicativo do objeto anteposto aos núcleos, o adjetivo pode concordar com o núcleo mais próximo ou com a soma de ambos.\n>\n"
            "> - **Etapa 2:** Ao concordar com a totalidade ('o bilhete' [masc.] + 'a correspondência' [fem.]), assume a forma no masculino plural ('rasgados')."
        )
    ),
    # Q58 (C)
    (
        "Em 'A secretária guardou _____ as pastas e os formulários novos', qual forma é INADEQUADA segundo a norma culta?",
        [
            "em anexo",
            "juntos",
            "anexas (concordando apenas com pastas na posição anteposta à soma de gêneros diferentes)",
            "separados",
            "arquivados"
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** O adjetivo refere-se simultaneamente a 'as pastas' (feminino) e 'os formulários' (masculino).\n>\n"
            "> - **Etapa 2:** Ao referir-se à totalidade na posição de predicativo que qualifica termos de gêneros diferentes, a forma feminina plural 'anexas' cria desarmonia com o núcleo masculino."
        )
    ),
    # Q59 (B)
    (
        "Analise: 'Ela ficou _____ surpresa com a notícia'. Como justificar o uso invariável da palavra destacada?",
        [
            "Porque surpresa é um substantivo e anula a flexão de gênero dos termos vizinhos.",
            "Porque 'meio' funciona como advérbio de intensidade, sendo rigorosamente invariável.",
            "Porque se trata de uma exceção que só se aplica a notícias inesperadas.",
            "Porque a palavra notícia atrai os termos anteriores para a forma neutra.",
            "Porque a forma 'meia' só pode ser utilizada no início absoluto dos períodos."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O termo 'meio' incide sobre o adjetivo 'surpresa', modulando a sua gradação com o sentido de 'um pouco' ou 'parcialmente'.\n>\n"
            "> - **Etapa 2:** Como todo advérbio que modifica adjetivos, 'meio' não admite flexão de gênero ou número, mantendo-se invariável ('meio surpresa')."
        )
    ),
    # Q60 (A)
    (
        "Observe: 'As testemunhas prestaram depoimentos _____'. Qual das opções completa a oração com concordância nominal impecável?",
        [
            "claros e objetivos",
            "clara e objetivas",
            "claros e objetiva",
            "em claro e objetivo",
            "claramente e objetivos"
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O substantivo que atua como núcleo do objeto direto é 'depoimentos', palavra da classe masculina plural.\n>\n"
            "> - **Etapa 2:** Ambos os adjetivos que funcionam como adjuntos adnominais devem concordar em gênero e número com o substantivo: 'claros e objetivos'."
        )
    )
]

print(f"Total de questões carregadas: {len(raw_questions)}")
assert len(raw_questions) == 60, f"Esperado 60, obtido {len(raw_questions)}"

# Check pairwise similarity of questions before generation
high_similarity = []
for i in range(len(raw_questions)):
    for j in range(i + 1, len(raw_questions)):
        q1_txt = raw_questions[i][0]
        q2_txt = raw_questions[j][0]
        ratio = difflib.SequenceMatcher(None, q1_txt, q2_txt).ratio()
        if ratio >= 0.55:
            high_similarity.append((ratio, i + 1, j + 1, q1_txt, q2_txt))

if high_similarity:
    print(f"AVISO: Encontrados {len(high_similarity)} pares com similaridade >= 55%:")
    for r, q1, q2, t1, t2 in high_similarity:
        print(f"  Ratio {r:.1%}: Q{q1} vs Q{q2}")
        print(f"    Q{q1}: {t1}")
        print(f"    Q{q2}: {t2}")
else:
    print("Diversidade temática excelente! Nenhum par com similaridade >= 55%.")

# Check prefix repetition
prefixos = {}
for idx, (enunc, _, _) in enumerate(raw_questions):
    words = enunc.split()
    if len(words) >= 3:
        pref = " ".join([re.sub(r'[^\w\s]', '', w).lower() for w in words[:3]])
        prefixos[pref] = prefixos.get(pref, 0) + 1

max_pref = max(prefixos.values())
print(f"Máximo de repetições de prefixo de 3 palavras: {max_pref} (limite: 6)")
for p, c in prefixos.items():
    if c > 4:
        print(f"  Prefixo frequente ({c}x): '{p}'")

# Check length of questions and alternatives
for idx, (enunc, alts, res) in enumerate(raw_questions):
    q_num = idx + 1
    if len(enunc) > 420:
        print(f"ALERTA: Q{q_num:02d} enunciado com {len(enunc)} caracteres (> 420)")
    for alt_idx, alt in enumerate(alts):
        if len(alt) > 210:
            print(f"ALERTA: Q{q_num:02d} alt {chr(97+alt_idx)}) com {len(alt)} caracteres (> 210)")

header = """---
tipo: "lista-exercicios"
série: "7º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise Linguística / Semiótica e Morfossintaxe"
objeto_de_conhecimento: "Concordância Nominal: O Princípio Harmônico do Sintagma Nominal, Regra Geral e Casos Especiais (anexo, incluso, mesmo, próprio, obrigado, bastante, meio, menos, é proibido/necessário)"
habilidades: "EF07LP06, EF07LP10"
ebook_fonte: "ef07lp06-ef07lp10-concordancia-nominal.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Concordância Nominal, Regra Geral e Casos Especiais

"""

body = []

for idx, (enunc, alts, res) in enumerate(raw_questions):
    q_num = idx + 1
    gab = gabaritos[idx]
    
    if q_num == 1:
        body.append("## Nível Básico (Questões 01 a 20)\n\n")
    elif q_num == 21:
        body.append("## Nível Intermediário (Questões 21 a 40)\n\n")
    elif q_num == 41:
        body.append("## Nível Difícil (Questões 41 a 60)\n\n")
        
    dif = "basico" if q_num <= 20 else ("intermediario" if q_num <= 40 else "dificil")
    tag = f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: EF07LP06 | dificuldade: {dif} | objeto: concordancia-nominal-casos-especiais -->\n"
    body.append(tag)
    body.append(f"### Questão {q_num:02d}\n\n")
    body.append(f"{enunc}\n\n")
    
    for alt_letter, alt_text in zip("abcde", alts):
        body.append(f"{alt_letter}) {alt_text}\n")
    body.append("\n")
    
    body.append(f"> **Gabarito:** {gab}\n>\n")
    if q_num <= 40:
        body.append(f"> **Resolução:** Alternativa ({gab}). {res}\n\n")
    else:
        body.append(f"> **Resolução:** {res}\n\n")

footer = """## Referências Bibliográficas

1. BECHARA, Evanildo. **Moderna Gramática Portuguesa**. 39. ed. Rio de Janeiro: Nova Fronteira, 2019.
2. BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Brasília: MEC, 2018.
3. CEGALLA, Domingos Paschoal. **Novíssima Gramática da Língua Portuguesa**. 48. ed. São Paulo: Companhia Editora Nacional, 2008.
4. CUNHA, Celso; CINTRA, Lindley. **Nova Gramática do Português Contemporâneo**. 7. ed. Rio de Janeiro: Lexikon, 2017.
5. GARCIA, Othon M. **Comunicação em Prosa Moderna**. 27. ed. Rio de Janeiro: Editora FGV, 2010.
"""

full_content = header + "".join(body) + footer

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gerado com sucesso para o Cap 06!")

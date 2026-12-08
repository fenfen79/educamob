# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 7º Ano - Capítulo 07
Objeto: Concordância Verbal Avançada: Expressões Partitivas, Porcentagens, Pronomes Relativos (Que/Quem), Verbos Impessoais e Pessoas Gramaticais Heterogêneas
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
        "Qual é a regra geral da concordância verbal na língua portuguesa?",
        [
            "O verbo concorda em número e pessoa com o núcleo do sujeito da oração.",
            "O verbo concorda obrigatoriamente com o primeiro adjetivo da frase.",
            "O verbo flexiona-se sempre na terceira pessoa do plural nas orações afirmativas.",
            "O verbo deve concordar em gênero com o predicativo do objeto direto.",
            "O verbo permanece invariável no pretérito imperfeito do indicativo."
        ],
        "A concordância verbal estabelece que a forma verbal deve harmonizar-se em número e pessoa com o núcleo do sujeito."
    ),
    # Q02 (B)
    (
        "Em 'Havia muitos voluntários na praça central', por que o verbo 'haver' está no singular?",
        [
            "Porque praça central é um sujeito singular que atrai o verbo.",
            "Porque o verbo haver no sentido de existir é impessoal e não admite sujeito.",
            "Porque muitos voluntários exerce a função de vocativo de chamamento.",
            "Porque houve um erro de digitação e a forma correta seria haviam.",
            "Porque o verbo haver só pode ir para o plural em orações negativas."
        ],
        "No sentido de 'existir' ou 'ocorrer', o verbo haver é impessoal; não possui sujeito e fica na 3ª pessoa do singular."
    ),
    # Q03 (C)
    (
        "Assinale a alternativa que completa a frase com a forma culta: '_____ cinco anos que não visito a serra gaúcha'.",
        [
            "Fazem",
            "Fazia-se",
            "Faz",
            "Farão-se",
            "Fizeram"
        ],
        "O verbo fazer, quando expressa tempo decorrido, é impessoal e permanece obrigatoriamente na 3ª pessoa do singular ('Faz cinco anos')."
    ),
    # Q04 (D)
    (
        "No período 'Fui eu que escrevi a carta de agradecimento', por que o verbo 'escrever' foi conjugado na 1ª pessoa?",
        [
            "Porque o pronome que concorda compulsoriamente com o substantivo carta.",
            "Porque o verbo de ligação fui obriga o uso da terceira pessoa do singular.",
            "Porque a palavra agradecimento funciona como núcleo do sujeito paciente.",
            "Porque, com o pronome relativo 'que', o verbo concorda com o termo antecedente ('eu').",
            "Porque toda oração introduzida por fui exige verbos no modo imperativo."
        ],
        "Quando o sujeito é o pronome relativo 'que', o verbo concorda em número e pessoa com o antecedente do pronome ('eu escrevi')."
    ),
    # Q05 (E)
    (
        "Em 'A maioria dos estudantes compareceu ao encontro', qual outra concordância é aceita pela norma culta?",
        [
            "comparecerão no futuro do pretérito.",
            "tinham comparecendo na voz passiva.",
            "comparecêssemos no modo subjuntivo.",
            "compareceu-se com pronome reflexivo.",
            "compareceram, concordando com o especificador plural 'estudantes'."
        ],
        "Com expressões partitivas ('a maioria de'), admite-se a concordância com o núcleo ('compareceu') ou por atração com o termo plural ('compareceram')."
    ),
    # Q06 (B)
    (
        "Observe: 'Existiam muitas dúvidas sobre o novo regulamento'. Por que o verbo 'existir' foi ao plural?",
        [
            "Porque novo regulamento é o sujeito paciente que exige a flexão plural.",
            "Porque o verbo existir é pessoal e concorda com seu sujeito ('muitas dúvidas').",
            "Porque o verbo existir é impessoal e foi flexionado incorretamente.",
            "Porque sobre o novo regulamento atua como sujeito composto anteposto.",
            "Porque palavras terminadas na letra 's' atraem o plural compulsoriamente."
        ],
        "Ao contrário do verbo haver, o verbo 'existir' tem sujeito gramatical ('muitas dúvidas') e deve concordar normalmente com ele."
    ),
    # Q07 (C)
    (
        "Considere: 'Eu e meus irmãos _____ uma viagem inesquecível'. A flexão que completa a frase é:",
        [
            "fizeram",
            "fez",
            "fizemos",
            "fazeis",
            "faria"
        ],
        "Na hierarquia gramatical, a 1ª pessoa ('eu') prevalece sobre as demais: Eu + 3ª pessoa ('meus irmãos') = Nós ('fizemos')."
    ),
    # Q08 (D)
    (
        "Na oração 'São duas horas da tarde', o verbo 'ser' flexiona-se no plural porque:",
        [
            "Concorda com o sujeito indeterminado dos relógios.",
            "Harmoniza-se com o substantivo tarde que vem posposto.",
            "Trata-se de uma anomalia sintática que dispensa regras cultas.",
            "Na indicação de horas, o verbo ser concorda com o predicativo numérico ('duas horas').",
            "O verbo ser nunca pode assumir formas singulares na língua falada."
        ],
        "Na marcação de horas, o verbo de ligação 'ser' concorda em número com o numeral que indica as horas ('São duas horas' / 'É uma hora')."
    ),
    # Q09 (E)
    (
        "Identifique o enunciado que apresenta erro de concordância verbal segundo a norma-padrão:",
        [
            "Fazem dez minutos que o sinal tocou para o recreio.",
            "Faz dez minutos que o sinal tocou para o recreio.",
            "Houve muitos debates interessantes durante a palestra.",
            "Nós organizamos a comissão de formatura da turma.",
            "Os alunos e os professores participaram da caminhada ecológica."
        ],
        "O verbo fazer indicando tempo decorrido não vai para o plural; 'Fazem dez minutos' é erro gramatical na norma culta."
    ),
    # Q10 (A)
    (
        "Qual forma do verbo haver preenche a lacuna com adequação gramatical: '_____ noites muito frias no mês de julho'?",
        [
            "Houve",
            "Houveram",
            "Haviam havido",
            "Haviam",
            "Houveram de"
        ],
        "No sentido de ocorrer/existir, o verbo haver é impessoal e deve ficar na 3ª pessoa do singular ('Houve noites frias')."
    ),
    # Q11 (C)
    (
        "Em 'Grande parte dos turistas visitou o museu histórico', a concordância verbal foi realizada com:",
        [
            "O museu histórico, que atua como objeto direto singular.",
            "O adjunto adverbial de lugar que fecha a oração.",
            "O núcleo da expressão partitiva ('Grande parte'), que está no singular.",
            "Um sujeito oculto de primeira pessoa do plural.",
            "A preposição de que introduz o complemento nominal."
        ],
        "O verbo 'visitou' concordou no singular diretamente com o núcleo partitivo 'parte'."
    ),
    # Q12 (D)
    (
        "No período 'Foste tu que _____ o primeiro prêmio', qual conjugação atende estritamente à regência do pronome relativo?",
        [
            "ganhou",
            "ganhamos",
            "ganhou-se",
            "ganhaste",
            "ganharia"
        ],
        "Com o pronome relativo 'que', o verbo concorda com o antecedente 'tu' na 2ª pessoa do singular: 'tu ganhaste'."
    ),
    # Q13 (E)
    (
        "No trecho 'Dez por cento dos candidatos faltaram à prova', por que o verbo está no plural?",
        [
            "Porque prova é um substantivo feminino singular coletivo.",
            "Porque faltaram concorda com o pronome interrogativo implícito.",
            "Porque o verbo faltar é impessoal e flexiona-se livremente.",
            "Porque à prova atua como sujeito paciente em ordem inversa.",
            "Porque concorda com o numeral plural da porcentagem ('dez') e com o especificador ('candidatos')."
        ],
        "Tanto o numeral da porcentagem ('dez') quanto o substantivo especificador ('candidatos') estão no plural, exigindo verbo no plural."
    ),
    # Q14 (A)
    (
        "Em 'Um por cento dos eleitores rejeitou a proposta', a concordância singular justificou-se porque:",
        [
            "O verbo harmonizou-se com o numeral singular 'um'.",
            "A palavra proposta atua como núcleo do predicado verbal.",
            "O termo eleitores foi considerado palavra invariável.",
            "Houve erro crasso de concordância segundo o padrão oficial.",
            "O verbo rejeitar não aceita flexão na terceira pessoa do plural."
        ],
        "Em expressões percentuais com especificador, o verbo pode concordar com o numeral da porcentagem ('um' -> 'rejeitou')."
    ),
    # Q15 (B)
    (
        "Assinale a frase que preenche adequadamente a frase: 'Hoje _____ primeiro de setembro'.",
        [
            "são",
            "é",
            "serão",
            "fizeram",
            "estão sendo"
        ],
        "Na indicação de datas com a palavra 'dia' expressa ou implícita no singular ('dia primeiro'), o verbo ser fica no singular: 'é primeiro de setembro'."
    ),
    # Q16 (D)
    (
        "Em 'Daqui até a praia _____ dois quilômetros de descida', o verbo ser deve ser conjugado como:",
        [
            "é",
            "era",
            "seria",
            "são",
            "foi"
        ],
        "Na indicação de distâncias numéricas plurais, o verbo ser concorda com a expressão numérica: 'são dois quilômetros'."
    ),
    # Q17 (E)
    (
        "Observe: 'A diretora ou a coordenadora atenderá a família'. O verbo ficou no singular porque a conjunção 'ou' indica:",
        [
            "Soma cumulativa das duas profissionais na mesma tarefa.",
            "Incerteza semântica sobre a profissão das personagens.",
            "Tempo decorrido de atendimento na secretaria escolar.",
            "Concessão contrária à vontade dos familiares do aluno.",
            "Exclusão, pois apenas uma das duas pessoas realizará o atendimento."
        ],
        "Quando a conjunção 'ou' tem sentido de exclusão (apenas um dos seres praticará a ação), o verbo fica obrigatoriamente no singular."
    ),
    # Q18 (A)
    (
        "No caso de 'Fui eu quem _____ a verdade', quais formas verbais a norma culta autoriza?",
        [
            "falou (na 3ª pessoa) ou falei (concordando com o pronome 'eu').",
            "Apenas falaste, na segunda pessoa do singular.",
            "Apenas falaram, na terceira pessoa do plural.",
            "Apenas falaria, no futuro do pretérito.",
            "Apenas falasse, no pretérito imperfeito do subjuntivo."
        ],
        "Com o pronome relativo 'quem', o verbo pode concordar na 3ª pessoa do singular ('quem falou') ou com o antecedente ('quem falei')."
    ),
    # Q19 (B)
    (
        "Por que o verbo 'quebrar' foi flexionado no singular na sentença 'Mais de um atleta quebrou o recorde'?",
        [
            "Porque recorde é um substantivo masculino singular que atrai o verbo.",
            "Porque a expressão 'mais de um' exige normalmente o verbo no singular.",
            "Porque atleta é uma palavra que não admite concordância no plural.",
            "Porque a palavra quebrou sofreu elipse da terminação plural.",
            "Porque a preposição de impede o verbo de flexionar no pretérito."
        ],
        "Com a locução 'mais de um', a regra geral determina o verbo no singular, concordando com o numeral 'um'."
    ),
    # Q20 (C)
    (
        "Considere: 'Tudo _____ alegrias na infância daquelas crianças'. Pela regra clássica com o verbo ser, a forma é:",
        [
            "era",
            "foi",
            "eram",
            "será",
            "havia sido"
        ],
        "Quando o sujeito é pronome indefinido neutro ('tudo', 'aquilo', 'isso') e o predicativo está no plural ('alegrias'), o verbo ser concorda com o predicativo ('eram')."
    ),

    # -------------------------------------------------------------
    # INTERMEDIÁRIO (Q21 - Q40)
    # -------------------------------------------------------------
    # Q21 (E)
    (
        "Analise a locução verbal: '_____ haver muitos inscritos para a corrida rústica'. Qual forma preenche a lacuna com rigor?",
        [
            "Devem",
            "Vão",
            "Podem",
            "Haviam de",
            "Deve"
        ],
        "Em locuções com o verbo impessoal 'haver' (sentido de existir), o verbo auxiliar herda a impessoalidade e fica no singular ('Deve haver')."
    ),
    # Q22 (A)
    (
        "Compare com a oração: '_____ existir muitos inscritos para a corrida'. Como deve flexionar o verbo auxiliar?",
        [
            "Devem, pois o verbo existir é pessoal e transmite a flexão ao auxiliar.",
            "Deve, pois todo verbo auxiliar permanece inflexível no singular.",
            "Havia de, pois a preposição de bloqueia o número plural.",
            "Deveria de, concordando apenas com a corrida rústica.",
            "Deveriam de haver, combinando as duas regências verbais."
        ],
        "Com o verbo 'existir', a locução é pessoal e concorda plenamente com o sujeito plural 'muitos inscritos' ('Devem existir')."
    ),
    # Q23 (B)
    (
        "Em 'A maioria dos deputados votou (ou votaram) contra a medida', como a linguística classifica a concordância plural?",
        [
            "Solecismo crasso inaceitável em qualquer nível de linguagem.",
            "Concordância atrativa ou ideológica com o especificador plural 'deputados'.",
            "Concordância passiva sintética de sujeito indeterminado.",
            "Concordância irregular motivada pela preposição contra.",
            "Figura de linguagem denominada metonímia parlamentar."
        ],
        "A concordância de expressões partitivas no plural é motivada pela proximidade semântica com o especificador plural (concordância atrativa)."
    ),
    # Q24 (C)
    (
        "Observe: 'Um terço dos livros _____ danificado pela umidade'. Qual a melhor concordância segundo a norma culta?",
        [
            "estavam",
            "foram",
            "foi (ou foram)",
            "seriam",
            "tinham sendo"
        ],
        "Frações numéricas com especificador admitem concordância com o numerador ('um terço' -> foi) ou com o termo plural ('livros' -> foram)."
    ),
    # Q25 (D)
    (
        "Considere: '80% da população _____ com a nova lei de trânsito'. Qual forma verbal respeita a norma?",
        [
            "concordaram compulsoriamente",
            "haviam concordado",
            "estão concordando",
            "concordou (ou concordaram)",
            "concordará apenas no futuro"
        ],
        "A concordância pode ser feita com o número percentual ('80%' -> concordaram) ou com o substantivo singular coletivo ('população' -> concordou)."
    ),
    # Q26 (A)
    (
        "Na sentença 'Tu e ele _____ a apresentação amanhã à noite', a concordância culta tradicional orienta:",
        [
            "fareis (segunda pessoa do plural) ou farão (terceira pessoa do plural com vocês).",
            "fará, concordando no singular com a pessoa mais próxima.",
            "faremos, puxando a concordância para a primeira pessoa.",
            "faria, mantendo o verbo invariável no modo hipotético.",
            "fazem, concordando exclusivamente com o pronome ele."
        ],
        "Tu + Ele = Vós ('fareis') na tradição clássica; no português brasileiro contemporâneo, equipara-se a 'vocês' ('farão')."
    ),
    # Q27 (C)
    (
        "Em qual das opções o verbo 'haver' foi empregado em DESACORDO com as regras de concordância da norma culta?",
        [
            "Houve muitos elogios à apresentação dos estudantes.",
            "Deve haver soluções pacíficas para o conflito comunitário.",
            "Haviam muitas pessoas esperando o ônibus na estação rodoviária.",
            "Há meses não temos notícias da expedição científica.",
            "Vai haver novas oportunidades de inscrição no projeto cultural."
        ],
        "'Houveram' ou 'haviam' no sentido de existir é erro crasso; por ser impessoal, deve manter-se no singular: 'Havia muitas pessoas'."
    ),
    # Q28 (E)
    (
        "Observe o período: 'Fomos nós que _____ a limpeza da praça'. A forma adequada do verbo fazer é:",
        [
            "fez",
            "fizeram",
            "fazeis",
            "havia feito",
            "fizemos"
        ],
        "O sujeito é o pronome relativo 'que'; o verbo concorda obrigatoriamente com o antecedente 'nós' -> 'fizemos'."
    ),
    # Q29 (B)
    (
        "No caso de 'Fomos nós quem _____ a limpeza da praça', quais flexões são gramaticalmente aceitas?",
        [
            "Apenas fizeram, na terceira pessoa do plural.",
            "fez (na 3ª pessoa do singular) ou fizemos (concordando com 'nós').",
            "Apenas fizeste, na segunda pessoa do singular.",
            "Apenas faremos, no tempo futuro do presente.",
            "Apenas façamos, no modo subjuntivo afirmativo."
        ],
        "Com 'quem', é legítimo concordar na 3ª pessoa do singular ('quem fez') ou harmonizar com o antecedente ('quem fizemos')."
    ),
    # Q30 (D)
    (
        "Em 'A poluição ou a pesca predatória _____ a fauna marinha', o verbo deve ir ao plural porque:",
        [
            "Poluição é um substantivo abstrato invariável.",
            "Pesca predatória atua como adjunto adverbial de meio.",
            "Fauna marinha é o sujeito paciente da oração.",
            "A conjunção 'ou' indica soma de fatores que cooperam para o mesmo resultado.",
            "O verbo prejudicar só admite sujeito no grau aumentativo."
        ],
        "Quando a conjunção 'ou' não exclui nenhum dos sujeitos, mas indica soma ou efeito conjunto, o verbo vai para o plural ('prejudicam')."
    ),
    # Q31 (B)
    (
        "Considere: 'Já _____ dez horas da noite quando o espetáculo terminou'. A flexão do verbo ser é:",
        [
            "era",
            "eram",
            "foi",
            "seria",
            "havia sido"
        ],
        "Na indicação de horas, o verbo ser concorda com o predicativo numeral plural ('dez horas' -> 'eram dez horas')."
    ),
    # Q32 (D)
    (
        "Em 'Hoje _____ dia quinze de março', a forma do verbo ser deve ser singular porque:",
        [
            "Março é um mês do primeiro trimestre civil.",
            "Quinze é um número ímpar que recusa o plural.",
            "Hoje atua como sujeito substantivado feminino.",
            "A palavra 'dia' está explicitamente presente no enunciado singular.",
            "O verbo ser não aceita predicativos numerais no pretérito."
        ],
        "Havendo a palavra 'dia' antes do numeral da data, a concordância faz-se obrigatoriamente no singular ('é dia quinze')."
    ),
    # Q33 (A)
    (
        "Qual das frases abaixo apresenta concordância verbal em conformidade com a norma culta?",
        [
            "Mais de um estudante se abraçaram comovidos após a premiação.",
            "Fazem três semanas que os novos computadores chegaram à escola.",
            "Haviam muitos candidatos aguardando o início da seleção.",
            "Devem haver maneiras mais eficientes de economizar água.",
            "Vai fazerem dois meses que as aulas do semestre começaram."
        ],
        "Com 'mais de um', o verbo fica no singular, exceto quando há ideia de reciprocidade ('se abraçaram mutuamente'). Aqui a reciprocidade é clara."
    ),
    # Q34 (C)
    (
        "Em 'Um bando de pássaros coloridos _____ sobre as copas das árvores', a concordância pode ser:",
        [
            "Apenas no futuro do subjuntivo.",
            "Exclusivamente no plural por atração fonética.",
            "pousou (concordando com 'bando') ou pousaram (concordando com 'pássaros').",
            "pousava-se com pronome apassivador.",
            "havia pousado apenas no gênero feminino."
        ],
        "Coletivos acompanhados de especificador plural ('bando de pássaros') admitem concordância no singular ou no plural."
    ),
    # Q35 (E)
    (
        "Considere: '_____ haver motivos de sobra para comemorar'. A lacuna deve ser preenchida por:",
        [
            "Devem",
            "Hão de",
            "Vão",
            "Podem",
            "Deve (ou Há de)"
        ],
        "Sendo 'haver' o verbo principal com sentido existencial, a locução inteira torna-se impessoal e fica no singular ('Deve haver')."
    ),
    # Q36 (C)
    (
        "No enunciado 'Cerca de cem torcedores _____ no aeroporto para receber o time', o verbo deve flexionar-se em:",
        [
            "compareceu no singular absoluto.",
            "havia comparecido com verbo impessoal.",
            "compareceram no plural, concordando com o numeral cem.",
            "comparecesse no pretérito imperfeito.",
            "comparecendo no gerúndio contínuo."
        ],
        "Com expressões aproximativas ('cerca de', 'mais de', 'menos de'), o verbo concorda com o numeral que a sucede ('cem' -> 'compareceram')."
    ),
    # Q37 (E)
    (
        "Em 'Qual de nós _____ a coragem de assumir o desafio?', a concordância culta recomenda:",
        [
            "teremos na primeira pessoa do plural.",
            "terão na terceira pessoa do plural.",
            "tinham tido no pretérito composto.",
            "têm com acento circunflexo diferencial.",
            "terá no singular, concordando com o pronome interrogativo 'Qual'."
        ],
        "Quando o pronome interrogativo/indefinido está no singular ('Qual de nós'), o verbo fica compulsoriamente na 3ª pessoa do singular ('terá')."
    ),
    # Q38 (B)
    (
        "Diante do enunciado 'Muitos de nós _____ o projeto comunitário', quais flexões do verbo apoiar a norma autoriza?",
        [
            "Apenas apoiava no singular imperfeito.",
            "apoiamos (concordando com 'nós') ou apoiaram (concordando com o pronome 'Muitos').",
            "Apenas apoiaste na segunda pessoa singular.",
            "Apenas apoiassem no pretérito do subjuntivo.",
            "Apenas apoiarás no tempo futuro simples."
        ],
        "Com pronome indefinido no plural ('Muitos de nós'), o verbo pode ir para a 1ª pessoa ('apoiamos') ou para a 3ª do plural ('apoiaram')."
    ),
    # Q39 (D)
    (
        "Analise: 'Nem a chuva nem o vento frio _____ a animação da torcida'. O verbo que preenche a oração no plural é:",
        [
            "diminuiu",
            "havia diminuído",
            "ia diminuir",
            "diminuíram",
            "tinha diminuído"
        ],
        "Com sujeitos associados pela correlação aditiva 'nem... nem', a norma gramatical preconiza preferencialmente o verbo no plural ('diminuíram')."
    ),
    # Q40 (A)
    (
        "De acordo com a norma culta, como devemos flexionar o verbo haver no período: 'Naquela reunião, só _____ notícias desanimadoras'?",
        [
            "havia",
            "haviam",
            "houveram",
            "tinham havido",
            "haviam havido"
        ],
        "O verbo haver com sentido existencial permanece invariável na 3ª pessoa do singular, independentemente de notícias estar no plural."
    ),

    # -------------------------------------------------------------
    # DIFÍCIL (Q41 - Q60) - Resoluções em Etapa 1 e Etapa 2
    # -------------------------------------------------------------
    # Q41 (D)
    (
        "Analise: (1) 'Devem existir alternativas' e (2) 'Deve haver alternativas'. Como explicar a diferença de flexão entre os verbos auxiliares?",
        [
            "Em (1) o verbo auxiliar cometeu erro de concordância e em (2) está correto.",
            "Em (2) alternativas é sujeito e em (1) é adjunto adnominal de modo.",
            "O verbo dever nunca poderia flexionar no plural em textos científicos.",
            "Em (1) o verbo existir é pessoal e exige auxiliar plural; em (2) haver é impessoal e impõe singular.",
            "Ambas as frases são condenadas pelos gramáticos contemporâneos."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** Em (1), o verbo 'existir' possui sujeito gramatical legítimo ('alternativas'); como verbo pessoal pleno, transmite sua flexão de plural ao verbo auxiliar ('devem existir').\n>\n"
            "> - **Etapa 2:** Em (2), o verbo 'haver' no sentido existencial é impessoal; não possui sujeito gramatical ('alternativas' é objeto direto) e contamina o verbo auxiliar com sua impessoalidade ('deve haver')."
        )
    ),
    # Q42 (A)
    (
        "Considere: 'Fui eu que _____ a proposta, mas foste tu quem a _____ aos diretores'. As formas verbais adequadas são:",
        [
            "apresentei / apresentou (ou apresentaste)",
            "apresentou / apresentei",
            "apresentou / apresentaste",
            "apresentamos / apresentou",
            "apresentou / apresentaram"
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** Na primeira oração com o pronome relativo 'que', a concordância dá-se compulsoriamente com o antecedente 'eu' -> 'apresentei'.\n>\n"
            "> - **Etapa 2:** Na segunda oração com o pronome 'quem', admite-se a concordância na 3ª pessoa do singular ('apresentou') ou com o antecedente 'tu' ('apresentaste')."
        )
    ),
    # Q43 (C)
    (
        "Observe: '1% dos entrevistados _____ favorável às mudanças'. Como se justificam as formas 'declarou-se' e 'declararam-se'?",
        [
            "Ambas são formas arcaicas proibidas nos relatórios estatísticos do IBGE.",
            "A forma plural decorre de atração estilística pelo verbo ser no presente.",
            "O singular concorda com o numeral '1%' e o plural concorda com o especificador 'entrevistados'.",
            "O singular é a única forma aceita por se tratar de voz passiva sintética.",
            "O plural é mandatório porque porcentagens sempre implicam pluralidade física."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** Na concordância de porcentagens seguidas de especificador substantivo, abrem-se duas vias legítimas de estruturação sintática na norma-padrão.\n>\n"
            "> - **Etapa 2:** Pode-se concordar estritamente com a base numérica ('1%' -> 'declarou-se') ou optar pela concordância atrativa com o substantivo no plural ('entrevistados' -> 'declararam-se')."
        )
    ),
    # Q44 (E)
    (
        "Em 'A maioria dos manifestantes protestou (ou protestaram) pacificamente', qual a explicação para a legitimidade de ambas as formas?",
        [
            "O verbo protestar é intransitivo e anula as regras de concordância.",
            "Trata-se de uma licença poética restrita a hinos cívicos e bandeiras.",
            "O plural é resultado de uma concordância por silepse de gênero com a cidade.",
            "O singular decorre de uma oração subordinada adjetiva explicativa implícita.",
            "O singular concorda com o núcleo partitivo ('maioria'); o plural concorda por atração com 'manifestantes'."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A expressão 'A maioria de' atua como sujeito partitivo cujo núcleo gramatical morfológico é a palavra singular feminina 'maioria' -> 'protestou'.\n>\n"
            "> - **Etapa 2:** O sintagma preposicionado 'dos manifestantes' traz ideia de multiplicidade de pessoas; a concordância no plural ('protestaram') é legitimada pela força atrativa do termo plural."
        )
    ),
    # Q45 (B)
    (
        "Considere: 'Faziam muitos anos que a cidade não presenciava tais tempestades'. Qual é o diagnóstico normativo dessa frase?",
        [
            "A frase está correta, pois anos é sujeito no plural que flexiona o verbo fazer.",
            "A frase contém erro de concordância: fazer indicando tempo decorrido é impessoal e deve ficar em 'Fazia'.",
            "A frase só estaria correta se o verbo presenciar estivesse no modo subjuntivo.",
            "O verbo fazer deveria ser substituído compulsoriamente pelo verbo haver no plural.",
            "Trata-se de uma figura de linguagem de personificação do tempo cronológico."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O verbo 'fazer', quando empregado na acepção de tempo decorrido ou condições meteorológicas, classifica-se sintaticamente como verbo impessoal.\n>\n"
            "> - **Etapa 2:** Por ser oração sem sujeito, o verbo é defectivo e deve permanecer fixo na 3ª pessoa do singular; logo, a forma culta é 'Fazia muitos anos'."
        )
    ),
    # Q46 (E)
    (
        "Observe: 'Nenhum de nós _____ os verdadeiros motivos do cancelamento'. Qual forma verbal preenche a frase segundo o padrão culto?",
        [
            "souberam no plural indeterminado.",
            "soubemos concordando com o pronome nós.",
            "sabem na terceira pessoa do plural.",
            "tinham sabido no tempo composto.",
            "soube no singular, concordando obrigatoriamente com 'Nenhum'."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** A estrutura do sujeito é encabeçada pelo pronome indefinido singular 'Nenhum', seguido do pronome pessoal preposicionado 'de nós'.\n>\n"
            "> - **Etapa 2:** Quando o pronome indefinido ou interrogativo que antecede a preposição está no singular ('Nenhum / Qual / Algum'), a concordância do verbo é compulsoriamente no singular ('soube')."
        )
    ),
    # Q47 (B)
    (
        "Na oração 'Quais de vós _____ a iniciativa de falar?', como justificar as opções 'tereis' e 'terão'?",
        [
            "São duas formas erradas decorrentes da influência do latim vulgar arcaico.",
            "Estando o pronome 'Quais' no plural, pode concordar com a 2ª pessoa ('vós' -> tereis) ou com a 3ª ('Quais' -> terão).",
            "O verbo deveria estar sempre no singular para não ofender os interlocutores.",
            "A flexão na 2ª pessoa é proibida em qualquer correspondência institucional brasileira.",
            "A forma 'terão' decorre de uma voz passiva recíproca entre os membros do grupo."
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O pronome interrogativo 'Quais' encontra-se no plural, antecedendo o termo preposicionado 'de vós'.\n>\n"
            "> - **Etapa 2:** A tradição gramatical aceita que o verbo harmonize-se com o pronome pessoal preposicionado ('vós' -> 'tereis') ou concorde em 3ª pessoa do plural com o pronome inicial ('quais' -> 'terão')."
        )
    ),
    # Q48 (D)
    (
        "Considere: 'Tudo na vida daquele homem _____ memórias de tempos felizes'. Qual é a concordância preferencial do verbo ser?",
        [
            "era, concordando exclusivamente com o tempo presente.",
            "foi, concordando apenas com o substantivo vida.",
            "havia sido, na forma composta invariável.",
            "eram, concordando com o predicativo no plural 'memórias'.",
            "seria, por se tratar de uma ação irrealizável no passado."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O sujeito da oração é o pronome indefinido neutro 'Tudo', enquanto o predicativo do sujeito é o substantivo plural 'memórias'.\n>\n"
            "> - **Etapa 2:** Na sintaxe do verbo de ligação 'ser', quando o sujeito é pronome indefinido/demonstrativo neutro e o predicativo é plural, o verbo concorda preferencialmente com o predicativo ('eram memórias')."
        )
    ),
    # Q49 (A)
    (
        "Examine o anúncio: 'Vendem-se terrenos na praia' versus 'Precisa-se de jardineiros'. Como analisar a concordância verbal?",
        [
            "Em (1) terrenos é sujeito paciente (VTD + se -> plural); em (2) o sujeito é indeterminado (VTI + se -> singular).",
            "Em ambas as orações o verbo deveria estar compulsoriamente flexionado no plural.",
            "Em ambas as orações o verbo deveria permanecer obrigatoriamente no singular neutro.",
            "Em (1) o pronome se é reflexivo e em (2) é partícula apassivadora de valor locativo.",
            "Em (1) terrenos é objeto direto e em (2) jardineiros é sujeito agente da passiva."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** Em (1), o verbo 'vender' é VTD; com a partícula apassivadora 'se', 'terrenos' atua como sujeito paciente no plural, exigindo verbo no plural ('Vendem-se').\n>\n"
            "> - **Etapa 2:** Em (2), 'precisar de' é VTI com preposição; o 'se' funciona como índice de indeterminação do sujeito, mantendo o verbo fixo no singular ('Precisa-se')."
        )
    ),
    # Q50 (C)
    (
        "Em 'Mais de um atleta se agrediram após o término da partida', a concordância do verbo no plural justifica-se porque:",
        [
            "Houve erro de digitação do jornalista esportivo que cobria o evento.",
            "O numeral um foi flexionado mentalmente como número par pelo redator.",
            "A expressão 'mais de um' veio acompanhada de ideia de reciprocidade ('agrediram-se mutuamente').",
            "A palavra atleta é um substantivo sobrecomum que anula a regra do singular.",
            "O termo após o término da partida funciona como sujeito oculto composto."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A regra geral para a locução 'mais de um' determina que o verbo fique no singular concordando com o numeral 'um'.\n>\n"
            "> - **Etapa 2:** Contudo, quando o verbo exprime ação recíproca mútua (um agrediu o outro reciprocamente), o verbo vai obrigatoriamente para o plural ('se agrediram')."
        )
    ),
    # Q51 (A)
    (
        "Considere: 'A professora, os alunos e eu _____ um projeto interdisciplinar'. Qual é a flexão verbal apropriada?",
        [
            "elaboramos (primeira pessoa do plural, pois a 1ª pessoa prevalece sobre as demais).",
            "elaboraram (concordando apenas com a terceira pessoa mais frequente).",
            "elaborou (concordando atrativamente com o sujeito inicial mais distante).",
            "elaborareis (concordando na segunda pessoa do plural clássico).",
            "elaboraria (mantendo a forma verbal neutra no futuro do pretérito)."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** O sujeito composto reúne diferentes pessoas gramaticais: 3ª pessoa ('A professora, os alunos') e 1ª pessoa ('eu').\n>\n"
            "> - **Etapa 2:** Na hierarquia das pessoas do discurso, a 1ª pessoa ('eu') prevalece sobre todas as outras; a soma equivale ao pronome 'nós' ('elaboramos')."
        )
    ),
    # Q52 (B)
    (
        "Observe: 'Não _____ haver dúvidas quanto à seriedade da pesquisa científica'. A forma que completa o período na norma culta é:",
        [
            "devem",
            "deve",
            "hão de",
            "vão",
            "tinham de"
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O verbo principal da locução é 'haver', empregado no sentido de existir (verbo impessoal desprovido de sujeito gramatical).\n>\n"
            "> - **Etapa 2:** Em locuções verbais, a impessoalidade do verbo principal transfere-se integralmente para o verbo auxiliar; logo, o correto é 'Não deve haver'."
        )
    ),
    # Q53 (D)
    (
        "Analise: 'O sol abrasador e o calor intenso _____ a plantação de hortaliças'. O verbo flexiona-se no plural porque:",
        [
            "O calor intenso é uma palavra da classe feminina coletiva.",
            "O sol abrasador funciona como aposto explicativo do calor.",
            "A plantação de hortaliças exerce o papel de sujeito agente.",
            "São dois núcleos substantivos singulares reunidos em sujeito composto aditivo anteposto.",
            "O verbo prejudicar pertence à conjugação dos verbos defectivos unilineares."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** O sujeito composto é formado pelos núcleos 'sol' e 'calor', ambos no singular e posicionados antes do verbo (ordem direta).\n>\n"
            "> - **Etapa 2:** Quando o sujeito composto anteposto é formado por termos ligados pela conjunção aditiva 'e', a regra geral determina o verbo no plural ('prejudicaram')."
        )
    ),
    # Q54 (C)
    (
        "Em 'Cerca de vinte por cento da produção agrícola _____ na última safra', quais formas verbais são aceitas?",
        [
            "Apenas perdeu-se no singular absoluto.",
            "Apenas perderam-se no plural compulsoriamente.",
            "perdeu-se (concordando com 'produção') ou perderam-se (concordando com 'vinte por cento').",
            "havia perdido apenas na voz passiva analítica com ser.",
            "tinha sido perdido concordando com a palavra safra."
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** A porcentagem 'vinte por cento' encontra-se no plural, enquanto o substantivo que a especifica ('produção agrícola') é singular.\n>\n"
            "> - **Etapa 2:** A norma-padrão admite duas concordâncias: com o número percentual ('vinte por cento' -> 'perderam-se') ou com o núcleo especificador ('produção' -> 'perdeu-se')."
        )
    ),
    # Q55 (E)
    (
        "Examine a concordância no período: 'Fui eu quem _____ o relatório e fomos nós que o _____ para a diretoria'. Preenchem as lacunas:",
        [
            "escreveu / enviou",
            "escrevi / enviaram",
            "escreveu / enviaram",
            "escrevemos / enviou",
            "escreveu (ou escrevi) / enviamos"
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** Na oração regida por 'quem', aceita-se tanto a 3ª pessoa do singular ('escreveu') quanto a concordância com o antecedente 'eu' ('escrevi').\n>\n"
            "> - **Etapa 2:** Na oração regida por 'que', a concordância com o antecedente 'nós' é obrigatória e inflexível -> 'enviamos'."
        )
    ),
    # Q56 (E)
    (
        "Observe: 'Durante a tempestade, _____ quedas de energia em toda a região'. A forma culta do verbo é:",
        [
            "aconteceu no singular por atração de tempestade.",
            "haviam no plural concordando com quedas de energia.",
            "houveram no plural por se tratar de fatos passados múltiplos.",
            "existiu no singular por ser verbo existencial impessoal.",
            "houve (verbo haver impessoal) ou ocorreram (verbo ocorrer pessoal concordando com o sujeito)."
        ],
        (
            "Alternativa (E).\n>\n"
            "> - **Etapa 1:** O verbo 'haver' no sentido de ocorrer é impessoal e não admite plural ('houve quedas de energia').\n>\n"
            "> - **Etapa 2:** Verbos como 'ocorrer' ou 'acontecer' são pessoais e devem concordar obrigatoriamente com o sujeito plural ('ocorreram quedas de energia')."
        )
    ),
    # Q57 (D)
    (
        "Em 'A vitória ou a derrota na competição escolar _____ exclusivamente do esforço de vocês', o verbo fica no singular porque:",
        [
            "A vitória é um substantivo feminino abstrato incontável.",
            "Esforço é uma palavra que exige a preposição de em regime estrito.",
            "O pronome vocês atua como sujeito paciente em ordem inversa.",
            "A conjunção 'ou' exprime exclusão mútua (não é possível vencer e perder ao mesmo tempo).",
            "O verbo depender recusa formas plurais quando posposto ao sujeito."
        ],
        (
            "Alternativa (D).\n>\n"
            "> - **Etapa 1:** Os termos 'vitória' e 'derrota' são reciprocamente excludentes no contexto de uma partida esportiva competitiva.\n>\n"
            "> - **Etapa 2:** Quando a conjunção 'ou' indica ideia de exclusão irreconciliável entre os elementos do sujeito, o verbo flexiona-se no singular ('depende')."
        )
    ),
    # Q58 (C)
    (
        "Considere: 'Daqui até o centro da cidade _____ exatamente três quilômetros'. A conjugação correta do verbo ser é:",
        [
            "é",
            "era",
            "são",
            "seria",
            "foi"
        ],
        (
            "Alternativa (C).\n>\n"
            "> - **Etapa 1:** Na indicação de distâncias físicas ou geográficas, o verbo de ligação 'ser' atua sem sujeito determinado substancial.\n>\n"
            "> - **Etapa 2:** A norma culta determina que ele concorde diretamente com a expressão numérica que indica a distância ('três quilômetros' -> 'são')."
        )
    ),
    # Q59 (B)
    (
        "Analise: 'Pouco _____ os recursos destinados à preservação do patrimônio histórico'. A concordância verbal culta é:",
        [
            "era",
            "eram",
            "foi",
            "seria",
            "havia sido"
        ],
        (
            "Alternativa (B).\n>\n"
            "> - **Etapa 1:** O sujeito gramatical da oração em ordem inversa é o sintagma nominal 'os recursos destinados à preservação'.\n>\n"
            "> - **Etapa 2:** Sendo o núcleo do sujeito o substantivo masculino plural 'recursos', o verbo de ligação deve flexionar-se no plural ('Pouco eram os recursos')."
        )
    ),
    # Q60 (A)
    (
        "Em 'Mais de um atleta se abraçaram emocionados no pódio', por que a forma plural do verbo é obrigatória?",
        [
            "Porque a presença do pronome reflexivo recíproco 'se' expressa ação mútua entre os atletas.",
            "Porque mais de um sempre exige verbo no plural segundo a gramática contemporânea.",
            "Porque o substantivo atleta está oculto em sua forma plural no predicado.",
            "Porque a preposição de transforma o sujeito composto em sujeito indeterminado.",
            "Porque pódio é um substantivo que atrai os verbos para a terceira pessoa plural."
        ],
        (
            "Alternativa (A).\n>\n"
            "> - **Etapa 1:** Embora a expressão 'mais de um' habitualmente leve o verbo ao singular, essa regra cessa diante de verbos que indicam reciprocidade.\n>\n"
            "> - **Etapa 2:** Como o ato de abraçar-se envolve a mútua troca de carinho entre os atletas, a forma verbal plural torna-se estritamente obrigatória ('se abraçaram')."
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
objeto_de_conhecimento: "Concordância Verbal Avançada: Expressões Partitivas, Porcentagens, Pronomes Relativos (Que/Quem), Verbos Impessoais Complexos e Pessoas Gramaticais Heterogêneas"
habilidades: "EF07LP06, EF07LP10"
ebook_fonte: "ef07lp06-ef07lp10-concordancia-verbal.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Concordância Verbal Avançada e Casos Particulares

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
    tag = f"<!-- id: q{q_num:02d} | tipo: multipla-escolha | habilidade: EF07LP06 | dificuldade: {dif} | objeto: concordancia-verbal-casos-particulares -->\n"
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
3. CASTILHO, Ataliba Teixeira de. **Nova Gramática do Português Brasileiro**. São Paulo: Contexto, 2010.
4. CEGALLA, Domingos Paschoal. **Novíssima Gramática da Língua Portuguesa**. 48. ed. São Paulo: Companhia Editora Nacional, 2008.
5. CUNHA, Celso; CINTRA, Lindley. **Nova Gramática do Português Contemporâneo**. 7. ed. Rio de Janeiro: Lexikon, 2017.
"""

full_content = header + "".join(body) + footer

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gerado com sucesso para o Cap 07!")

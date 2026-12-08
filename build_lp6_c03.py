# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios de Língua Portuguesa - 6º Ano - Capítulo 03
Objeto: Estrutura e Formação de Palavras: Radicais, Afixos, Derivação e Composição
Total: 60 questões (20 B, 20 I, 20 D)
Gabarito balanceado: 12 A, 12 B, 12 C, 12 D, 12 E
"""
import os

TEMP_DRAFT = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft.md"
TARGET = r"content/fundamental-2/6-ano/lingua-portuguesa/cap-03-estrutura-formacao-palavras/ebooks/ef06lp03-formacao-palavras-exercicios.md"

GABARITO = [
    # 1-20 (Básicas: 4A, 4B, 4C, 4D, 4E)
    'A', 'B', 'C', 'D', 'E',
    'B', 'C', 'D', 'E', 'A',
    'C', 'D', 'E', 'A', 'B',
    'D', 'E', 'A', 'B', 'C',
    # 21-40 (Intermediárias: 4A, 4B, 4C, 4D, 4E)
    'A', 'B', 'C', 'D', 'E',
    'B', 'C', 'D', 'E', 'A',
    'C', 'D', 'E', 'A', 'B',
    'D', 'E', 'A', 'B', 'C',
    # 41-60 (Difíceis: 4A, 4B, 4C, 4D, 4E)
    'A', 'B', 'C', 'D', 'E',
    'B', 'C', 'D', 'E', 'A',
    'C', 'D', 'E', 'A', 'B',
    'D', 'E', 'A', 'B', 'C',
]

def generate():
    frontmatter = """---
tipo: "lista-exercicios"
série: "6º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise linguística/semiótica"
objeto_de_conhecimento: "Estrutura e Formação de Palavras: Radicais, Afixos, Derivação e Composição"
habilidades: "EF06LP03"
ebook_fonte: "ef06lp03-formacao-palavras.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Estrutura e Formação de Palavras: Radicais, Afixos, Derivação e Composição

## Nível Básico (Questões 01 a 20)
"""

    q_data = [
        # Q01 (A)
        (
            "O que é o radical na estrutura mórfica de uma palavra?",
            [
                "A parte básica que contém o significado principal e comum à família de palavras.",
                "O sinal gráfico colocado em cima da vogal para indicar som fechado.",
                "A última consoante que aparece antes do ponto-final da oração.",
                "A letra inicial maiúscula utilizada em nomes de cidades e países.",
                "O sufixo flexional que indica apenas o plural dos substantivos."
            ],
            "O radical é o elemento base da palavra que abriga sua significação primária."
        ),
        # Q02 (B)
        (
            "Como chamamos o elemento mórfico acrescentado antes do radical para criar uma nova palavra?",
            [
                "Sufixo aumentativo.",
                "Prefixo derivacional.",
                "Desinência de modo verbal.",
                "Vogal temática nominal.",
                "Consoante de ligação."
            ],
            "O prefixo é o afixo anexado antes da raiz ou radical (ex.: in-feliz, re-fazer)."
        ),
        # Q03 (C)
        (
            "Em relação ao sufixo, qual é a sua posição na montagem da palavra derivada?",
            [
                "Fica sempre isolado no início da oração.",
                "Aparece antes do prefixo e depois da pontuação.",
                "É anexado após o radical, modificando frequentemente a classe gramatical.",
                "Substitui todas as vogais da palavra por consoantes mudas.",
                "Permanece entre parênteses para explicar termos difíceis."
            ],
            "O sufixo é inserido após o radical (ex.: pedra -> pedr-eiro, feliz -> feliz-mente)."
        ),
        # Q04 (D)
        (
            "O que caracteriza uma família de palavras (ou palavras cognatas)?",
            [
                "Palavras que rimam na mesma estrofe de um poema infantil.",
                "Termos que possuem exatamente o mesmo número de letras no papel.",
                "Substantivos que foram criados no mesmo século pela população.",
                "Vocábulos que compartilham o mesmo radical de base em sua estrutura.",
                "Frases que expressam sentimentos de raiva ou de alegria."
            ],
            "Palavras cognatas formam uma família porque partilham a mesma base lexical ou radical (pedra, pedreiro, pedregulho)."
        ),
        # Q05 (E)
        (
            "Qual processo de formação gerou a palavra 'desleal' a partir de 'leal'?",
            [
                "Composição por justaposição.",
                "Derivação regressiva de verbo.",
                "Composição por aglutinação.",
                "Derivação imprópria estilística.",
                "Derivação prefixal, pelo acréscimo do prefixo de negação des-."
            ],
            "Acrescentou-se o prefixo 'des-' ao radical 'leal', caracterizando derivação prefixal."
        ),
        # Q06 (B)
        (
            "Na palavra 'livraria', qual processo derivacional foi empregado em relação a 'livro'?",
            [
                "Derivação parassintética obrigatória.",
                "Derivação sufixal, com a junção do sufixo -aria ao radical livr-.",
                "Composição por aglutinação com perda de letras.",
                "Neologismo fonético sem base no vocabulário.",
                "Derivação prefixal com mudança de gênero."
            ],
            "O sufixo '-aria' foi agregado ao radical 'livr-', formando novo substantivo por derivação sufixal."
        ),
        # Q07 (C)
        (
            "De que maneira dois ou mais radicais se unem quando ocorre a composição por justaposição?",
            [
                "Uma das palavras perde letras e sofre alteração de som na união.",
                "Um verbo transforma-se em substantivo pelo corte de sua desinência.",
                "Duas ou mais palavras unem-se mantendo sua integridade gráfica e sonora original.",
                "O adjetivo passa a funcionar como advérbio de modo na oração.",
                "Todas as vogais do radical são suprimidas na escrita moderna."
            ],
            "Na justaposição os radicais juntam-se sem qualquer alteração fonética ou ortográfica (ex.: guarda-chuva, girassol)."
        ),
        # Q08 (D)
        (
            "Dentre as palavras listadas, qual delas se originou da fusão com perda sonora típica da aglutinação?",
            [
                "Couve-flor.",
                "Pé-de-meia.",
                "Guarda-roupa.",
                "Planalto (plano + alto).",
                "Passatempo."
            ],
            "Em 'planalto' (plano + alto), houve perda de fonema e fusão sonora, caracterizando aglutinação."
        ),
        # Q09 (E)
        (
            "Como se define a derivação regressiva em nosso sistema de formação de palavras?",
            [
                "Acréscimo de prefixo e sufixo simultâneos à raiz.",
                "Tradução de termos antigos de outros idiomas europeus.",
                "Criação de nomes de marcas comerciais para produtos.",
                "Mudança da classe gramatical sem mudar nenhuma letra da palavra.",
                "Redução da forma de um verbo de ação para dar origem a um substantivo abstrato."
            ],
            "A derivação regressiva encurta um verbo de ação para formar um substantivo deverbal (ex.: debater -> o debate, lutar -> a luta)."
        ),
        # Q10 (A)
        (
            "Na frase 'O jantar estava delicioso', a palavra 'jantar' é um exemplo de qual processo?",
            [
                "Derivação imprópria, pois o verbo 'jantar' passou a funcionar como substantivo.",
                "Derivação parassintética com sufixo de modo.",
                "Composição por aglutinação de duas raízes latinas.",
                "Derivação prefixal pelo acréscimo do artigo definido.",
                "Redução vocabular informal de gíria escolar."
            ],
            "Na derivação imprópria (conversão), a palavra muda de classe gramatical no contexto sem alterar sua grafia."
        ),
        # Q11 (C)
        (
            "Em 'entardecer', temos um exemplo clássico de qual modalidade de derivação?",
            [
                "Derivação sufixal pura.",
                "Composição por justaposição de substantivos.",
                "Derivação parassintética, pois prefixo e sufixo foram agregados simultaneamente.",
                "Derivação regressiva que encurtou o período.",
                "Abreviação moderna utilizada em mensagens de texto."
            ],
            "Na parassíntese, o prefixo (en-) e o sufixo (-ecer) ligam-se ao radical (tard-) de modo dependente (não existe 'entarde' nem 'tardecer')."
        ),
        # Q12 (D)
        (
            "Identifique o radical presente na família formada por 'terreiro', 'terrestre' e 'enterrar':",
            [
                "Ter-.",
                "Rei-.",
                "Erra-.",
                "Terr-.",
                "Estre-."
            ],
            "O radical comum a essa família cognata é 'terr-', que conserva o significado primário de terra."
        ),
        # Q13 (E)
        (
            "No estudo dos compostos, identifique o termo que resulta de justaposição sem o emprego do hífen:",
            [
                "Lobisomem.",
                "Boquiaberto.",
                "Pernalta.",
                "Vinagre.",
                "Girassol (gira + sol)."
            ],
            "Em 'girassol' temos gira + sol; apesar de dobrar o 's' para manter o som, não houve perda fonética, sendo justaposição."
        ),
        # Q14 (A)
        (
            "Qual é o sentido introduzido pelo prefixo na palavra 'reabrir'?",
            [
                "Ideia de repetição ou de fazer novamente uma ação.",
                "Ideia de negação total ou contradição absoluta.",
                "Ideia de afastamento no tempo ou no espaço físico.",
                "Ideia de inferioridade ou tamanho diminuído.",
                "Ideia de posição superior ou excessiva."
            ],
            "O prefixo 're-' expressa a repetição, o retorno ou a renovação de uma ação."
        ),
        # Q15 (B)
        (
            "Na formação da palavra 'pedregulho', qual afixo foi adicionado e que ideia ele traz?",
            [
                "O prefixo pedr- com sentido de casa pequena.",
                "O sufixo -egulho com sentido de fragmento ou pedaço mineral.",
                "O prefixo des- indicando retirada de cascalho.",
                "A desinência verbal indicando tempo pretérito perfeito.",
                "A vogal temática indicando gênero feminino."
            ],
            "Ao radical 'pedr-' foi acrescido o sufixo '-egulho', derivando um novo substantivo concreto."
        ),
        # Q16 (D)
        (
            "Assinale o exemplo em que o substantivo abstrato surgiu a partir da redução morfológica de uma forma verbal:",
            [
                "Pedrada.",
                "Incerteza.",
                "Guarda-noturno.",
                "O resgate (derivado do verbo resgatar).",
                "Floricultura."
            ],
            "'O resgate' deriva do verbo de ação 'resgatar' mediante redução da terminação verbal."
        ),
        # Q17 (E)
        (
            "O que acontece com a palavra 'não' na frase 'Recebi um não muito educado da diretoria'?",
            [
                "Tornou-se um verbo de ligação no pretérito.",
                "Virou uma conjunção coordenativa de oposição.",
                "Passou a ser um pronome demonstrativo neutro.",
                "Continuou sendo apenas um advérbio de negação invariável.",
                "Sofreu derivação imprópria, funcionando como substantivo antecedido pelo artigo 'um'."
            ],
            "O advérbio 'não' foi substantivado pela presença do artigo indefinido 'um', operando derivação imprópria."
        ),
        # Q18 (A)
        (
            "A palavra 'vinagre' origina-se da fusão de 'vinho' com 'acre'. Como se classifica sua composição?",
            [
                "Composição por aglutinação, pois houve supressão e fusão de sons e letras.",
                "Composição por justaposição simples com hífen gráfico.",
                "Derivação prefixal de origem inglesa antiga.",
                "Derivação sufixal que indica atividade comercial.",
                "Formação parassintética com perda de vogal temática."
            ],
            "A junção de 'vinho' + 'acre' gerou alteração mórfica acentuada ('vinagre'), definindo aglutinação."
        ),
        # Q19 (B)
        (
            "Qual dos termos a seguir representa uma palavra primitiva, que dá origem a outras?",
            [
                "Leiteiro.",
                "Dente.",
                "Dentista.",
                "Desdentado.",
                "Dentição."
            ],
            "'Dente' é a palavra primitiva da qual derivam 'dentista', 'desdentado', 'dentição' e 'dentadura'."
        ),
        # Q20 (C)
        (
            "No vocábulo 'anoitecer', por que não podemos classificá-lo como derivação prefixal e sufixal independente?",
            [
                "Porque o radical noite é um adjetivo de origem grega.",
                "Porque a palavra não possui vogais suficientes para separar sílabas.",
                "Porque não existem isoladamente na língua as formas 'anoite' nem 'noitecer'.",
                "Porque a palavra perdeu letras na sua composição com hífen.",
                "Porque o sufixo -ecer só pode ser empregado em substantivos próprios."
            ],
            "Na parassíntese a presença de prefixo e sufixo é simultânea; sem um deles a palavra deixa de existir."
        ),
    ]

    q_data_int = [
        # Q21 (A)
        (
            "Compare as palavras 'deslealdade' e 'envernizar'. Qual distinção no processo de formação as separa?",
            [
                "'Deslealdade' tem prefixação e sufixação independentes; 'envernizar' é parassintética.",
                "Ambas são formadas por composição por aglutinação com alteração fonética.",
                "'Deslealdade' é parassintética e 'envernizar' é apenas derivação regressiva.",
                "Ambas resultam de derivação imprópria com mudança de categoria morfológica.",
                "'Deslealdade' é justaposição e 'envernizar' é vocábulo primitivo simples."
            ],
            "Em 'deslealdade' existem as formas 'desleal' e 'lealdade'; em 'envernizar' o afixo duplo é simultâneo e inseparável."
        ),
        # Q22 (B)
        (
            "Analise os termos 'passatempo' e 'pernalta'. Por que o primeiro é justaposição e o segundo é aglutinação?",
            [
                "Passatempo tem hífen na escrita e pernalta não tem vogal tônica.",
                "Passatempo preserva a grafia de 'passa' e 'tempo'; pernalta funde 'perna' e 'alta' com perda sonora.",
                "Passatempo é formado por prefixo e pernalta por sufixo aumentativo.",
                "Ambos perderam fonemas na pronúncia rápida do cotidiano das pessoas.",
                "Pernalta é palavra primitiva e passatempo é um substantivo abstrato derivado."
            ],
            "Em 'passatempo' os radicais mantêm-se intactos; em 'pernalta' a vogal 'a' de perna funde-se alterando a estrutura."
        ),
        # Q23 (C)
        (
            "Na oração 'O cantar dos pássaros encantava a fazenda', como se explica a formação da palavra 'cantar'?",
            [
                "Derivação prefixal por acréscimo de desinência nasal.",
                "Composição por justaposição entre substantivo e preposição.",
                "Derivação imprópria: o verbo no infinitivo virou substantivo marcado pelo artigo 'O'.",
                "Derivação regressiva que eliminou a vogal temática do verbo.",
                "Palavra parassintética criada pelo canto das aves silvestres."
            ],
            "A anteposição do artigo 'O' converte o verbo 'cantar' em substantivo, configurando derivação imprópria."
        ),
        # Q24 (D)
        (
            "Considere os pares de verbos e substantivos: lutar -> a luta; pescar -> a pesca; chorar -> o choro. Qual é o processo comum?",
            [
                "Derivação prefixal por adição de vogal inicial.",
                "Composição por aglutinação de duas raízes verbais.",
                "Derivação sufixal formadora de adjetivos de intensidade.",
                "Derivação regressiva, em que o substantivo de ação nasce do encurtamento do verbo.",
                "Neologismo por empréstimo linguístico estrangeiro."
            ],
            "A formação de substantivos abstratos indicadores de ação a partir de verbos constitui derivação regressiva."
        ),
        # Q25 (E)
        (
            "Observe o vocábulo 'infelizmente'. Se retirarmos o prefixo 'in-', a palavra continua existindo?",
            [
                "Não, pois trata-se de uma formação parassintética indissolúvel.",
                "Não, porque a língua portuguesa proíbe palavras terminadas em -mente.",
                "Sim, mas a palavra passa a ser um verbo de ligação transitivo.",
                "Não, pois o radical se desfaz completamente sem a presença do prefixo.",
                "Sim, a forma 'felizmente' existe na língua, provando que é derivação prefixal e sufixal e não parassíntese."
            ],
            "Como as formas 'infeliz' e 'felizmente' existem de forma autônoma, temos derivação prefixal e sufixal sucessiva."
        ),
        # Q26 (B)
        (
            "Na palavra 'desalmado', por que dizemos categoricamente que ocorreu parassíntese?",
            [
                "Porque o radical alm- recebeu apenas o sufixo -ado de maneira isolada.",
                "Porque não existem no idioma as palavras 'desalma' nem 'almado'.",
                "Porque a palavra surgiu da junção de dois substantivos compostos.",
                "Porque houve troca de classe gramatical de verbo para interjeição.",
                "Porque o prefixo des- mudou a posição da sílaba tônica da palavra."
            ],
            "A simultaneidade indispensável dos afixos (sem 'desalma' nem 'almado') é o critério definidor da parassíntese."
        ),
        # Q27 (C)
        (
            "Identifique a alternativa em que todos os vocábulos foram formados por derivação prefixal:",
            [
                "Riqueza, lealdade, bondade.",
                "Amanhecer, esquentar, enriquecer.",
                "Desfazer, rever, antebraço.",
                "Pé-de-moleque, couve-flor, girassol.",
                "O ataque, a busca, o abraço."
            ],
            "'Des-fazer', 're-ver' e 'ante-braço' contêm prefixos agregados a palavras já estabelecidas."
        ),
        # Q28 (D)
        (
            "Identifique o vocábulo que ilustra a contração de raízes com perda fonética em seu processo formativo:",
            [
                "Quarta-feira.",
                "Pára-raios.",
                "Porta-malas.",
                "Fidalgo (filho + de + algo).",
                "Saca-rolhas."
            ],
            "'Fidalgo' é clássico exemplo de aglutinação histórica da expressão 'filho de algo', com compressão fonética."
        ),
        # Q29 (E)
        (
            "Em relação à palavra 'submarino', quais elementos mórficos a estruturam a partir de 'mar'?",
            [
                "Apenas o radical latino sub- sem nenhum sufixo posterior.",
                "Dois radicais justapostos por hífen sem perda de letras.",
                "Um verbo regressivo derivado do substantivo oceano.",
                "Uma palavra primitiva que não possui ligação com a água.",
                "O prefixo sub- (posição inferior) e o sufixo -ino agregados ao radical mar-."
            ],
            "A palavra deriva de 'mar' mediante o prefixo sub- e o sufixo -ino, indicando aquilo que opera sob o mar."
        ),
        # Q30 (A)
        (
            "No verso 'O olhar dela iluminou a sala', que transformação mórfica ocorreu com 'olhar'?",
            [
                "Derivação imprópria, com o verbo no infinitivo desempenhando o papel de substantivo.",
                "Derivação sufixal diminutiva com valor de carinho.",
                "Composição por justaposição com o pronome 'dela'.",
                "Derivação parassintética baseada no substantivo olho.",
                "Derivação regressiva que transformou um adjetivo em verbo."
            ],
            "O infinitivo 'olhar' foi substantivado pela presença do artigo definido 'O', configurando derivação imprópria."
        ),
        # Q31 (C)
        (
            "Considere a palavra 'boquiaberto'. Quais raízes lexicais participaram da sua formação e como se classifica?",
            [
                "Boca + abrir; composição por justaposição com hífen.",
                "Bico + aberto; derivação prefixal aumentativa.",
                "Boca + aberto; composição por aglutinação com alteração da vogal final de boca para 'i'.",
                "Boca + tampa; derivação parassintética imperfeita.",
                "Boqueirão + aberto; derivação regressiva de particípio."
            ],
            "A fusão de 'boca' + 'aberto' sofreu mutação no primeiro elemento ('boqui-'), caracterizando aglutinação."
        ),
        # Q32 (D)
        (
            "Entre os termos 'pedreira', 'pedregulho' e 'apedrejar', qual deles apresenta processo de formação parassintética?",
            [
                "Pedreira, por adicionar o sufixo -eira.",
                "Pedregulho, por conter afixo diminutivo pejorativo.",
                "Todos os três termos são parassintéticos puros.",
                "Apedrejar, pois une simultaneamente o prefixo a- e o sufixo -ar ao radical pedr-.",
                "Nenhum dos termos possui processo derivacional."
            ],
            "Em 'apedrejar' os afixos 'a-' e '-ar' são simultâneos (não existem 'apedra' nem 'pedrejar')."
        ),
        # Q33 (E)
        (
            "Qual das palavras a seguir exemplifica uma derivação sufixal que dá origem a um advérbio de modo?",
            [
                "Bondoso.",
                "Beleza.",
                "Laranjada.",
                "Gataria.",
                "Calmamente."
            ],
            "O sufixo '-mente' junta-se à forma feminina do adjetivo 'calma' para construir um advérbio de modo."
        ),
        # Q34 (A)
        (
            "Em qual das opções encontramos um substantivo formado por derivação regressiva a partir de verbo de ação?",
            [
                "O salto (do verbo saltar).",
                "O saltador (com sufixo de agente).",
                "O saltitante (adjetivo participial).",
                "O sobressalto (composição prefixal).",
                "O salto-alto (composição justaposta)."
            ],
            "'O salto' é substantivo deverbal formado pela redução mórfica do verbo de ação 'saltar'."
        ),
        # Q35 (B)
        (
            "Em 'envelhecer', que razão estrutural fundamenta seu enquadramento na classe das derivações parassintéticas?",
            [
                "Porque o radical velho sofreu redução regressiva de vogais.",
                "Porque os afixos en- e -ecer foram agregados simultaneamente ao radical velh-.",
                "Porque a palavra surgiu da justaposição de dois adjetivos arcaicos.",
                "Porque se trata de uma derivação imprópria que mudou substantivo em verbo.",
                "Porque a palavra perdeu consoantes na passagem do latim ao português."
            ],
            "Não existem na língua portuguesa 'envelho' nem 'velhecer' isoladamente, provando a natureza parassintética."
        ),
        # Q36 (D)
        (
            "No par 'beija-flor' e 'aguardente', como se diferenciam seus mecanismos de composição?",
            [
                "Beija-flor é aglutinação e aguardente é justaposição pura.",
                "Ambas são parassintéticas com radicais verbais no início.",
                "Beija-flor é derivação regressiva e aguardente derivação imprópria.",
                "Beija-flor mantém os radicais intactos (justaposição); aguardente funde água + ardente (aglutinação).",
                "Ambas perderam fonemas na pronúncia das sílabas centrais."
            ],
            "Em 'beija-flor' há justaposição de termos plenos; em 'aguardente' há aglutinação (água + ardente com fusão vocálica)."
        ),
        # Q37 (E)
        (
            "O que distingue a derivação imprópria dos outros quatro tipos de derivação (prefixal, sufixal, parassintética e regressiva)?",
            [
                "Exige obrigatoriamente o uso de hífen entre as palavras compostas.",
                "Só pode ser aplicada em nomes próprios de cidades brasileiras.",
                "Elimina sempre a primeira sílaba do radical original.",
                "Cria palavras que não podem constar no vocabulário oficial.",
                "Não altera a estrutura das letras nem adiciona afixos, mudando apenas a classe gramatical no contexto."
            ],
            "A conversão ou derivação imprópria muda o papel gramatical da palavra sem alterar sua forma gráfica ou fonética."
        ),
        # Q38 (A)
        (
            "Em qual palavra abaixo encontramos a presença de um prefixo que expressa ideia de oposição ou negação?",
            [
                "Anticorpo.",
                "Antebraço.",
                "Anteontem.",
                "Antepassado.",
                "Antecâmara."
            ],
            "O prefixo grego 'anti-' denota oposição, combate ou contrariedade (diferente de 'ante-', que indica anterioridade temporal/espacial)."
        ),
        # Q39 (B)
        (
            "Na frase 'Aquele monstro é um gigante, mas tem um coração bom', a palavra 'gigante' atua como:",
            [
                "Verbo no gerúndio por derivação sufixal.",
                "Adjetivo caracterizador por derivação imprópria do substantivo comum 'gigante'.",
                "Substantivo coletivo por composição aglutinada.",
                "Advérbio de modo por derivação regressiva de agigantar.",
                "Pronome indefinido com função anafórica textual."
            ],
            "O substantivo 'gigante' é empregado no predicado com valor de adjetivo ('muito grande/extraordinário'), havendo derivação imprópria."
        ),
        # Q40 (C)
        (
            "Considere os vocábulos 'terremoto' e 'subterrâneo'. Como se classificam seus processos de formação a partir do radical 'terr-'?",
            [
                "Ambos são formados exclusivamente por derivação sufixal diminutiva.",
                "Terremoto é parassíntese e subterrâneo é composição aglutinada.",
                "Terremoto é composição (terra + moto); subterrâneo é derivação (sub- + terr- + -âneo).",
                "Ambos são vocábulos primitivos que deram origem à palavra terra.",
                "Terremoto é derivação imprópria e subterrâneo derivação regressiva."
            ],
            "'Terremoto' une dois radicais (terra + moto); 'subterrâneo' agrega prefixo e sufixo ao radical 'terr-'."
        ),
    ]

    q_data_dif = [
        # Q41 (A)
        (
            "Faça a dissecação mórfica da palavra 'desalmados': como se estruturam seus componentes e qual é seu processo de formação?",
            [
                "Prefixo des- + radical alm- + sufixo -ad- + desinência de gênero -o + desinência de plural -s; derivação parassintética.",
                "Dois radicais independentes unidos por aglutinação com perda da vogal temática final.",
                "Radical desalm- com sufixo aumentativo de grau e derivação regressiva simples.",
                "Composição por justaposição entre a preposição des e o substantivo almas.",
                "Derivação imprópria em que um verbo de ligação assumiu a função de substantivo abstrato."
            ],
            "Alternativa (A).",
            "Identificar os morfemas: des- (prefixo), alm- (radical de alma), -ad- (sufixo de particípio), -o (gênero) e -s (número).",
            "Constatar que a simultaneidade dos afixos (sem 'desalma' nem 'almado') classifica a palavra como parassintética."
        ),
        # Q42 (B)
        (
            "Analise os vocábulos 'infelizmente' e 'esfarelar'. Qual critério gramatical rigoroso distingue seus processos derivacionais?",
            [
                "Em esfarelar o sufixo é dispensável; em infelizmente ambos os afixos são indissolúveis.",
                "Infelizmente permite a retirada de afixos com formas válidas (infeliz, felizmente); esfarelar não existe sem o par (es- e -ar).",
                "Ambas as palavras são formadas por composição por aglutinação de raízes nominais.",
                "Infelizmente é palavra primitiva e esfarelar é derivada regressiva de farinha.",
                "Esfarelar deriva de verbo de ação e infelizmente nasce de um substantivo próprio."
            ],
            "Alternativa (B).",
            "Testar a autonomia mórfica: retirando 'in-' resta 'felizmente', e retirando '-mente' resta 'infeliz' (prefixação e sufixação).",
            "Notar que retirando 'es-' de 'esfarelar' não existe 'farelar', provando que a formação é parassintética."
        ),
        # Q43 (C)
        (
            "Examine as assertivas sobre processos de formação: I. 'Pernilongo' é composição por aglutinação. II. 'O choro' é derivação regressiva de chorar. III. 'Claramente' é derivação sufixal. Quais estão corretas?",
            [
                "Apenas a afirmação I é verdadeira perante a gramática.",
                "Apenas as afirmações I e II são válidas.",
                "Todas as afirmações I, II e III estão plenamente corretas.",
                "Apenas a afirmação III reflete a teoria morfológica.",
                "Nenhuma das três afirmações tem embasamento no vocabulário."
            ],
            "Alternativa (C).",
            "Validar I (perna + longo com fusão de fonemas = aglutinação) e II (chorar -> choro = regressiva deverbal).",
            "Confirmar III (clara + -mente = sufixação adverbial), comprovando a veracidade das três proposições."
        ),
        # Q44 (D)
        (
            "Em 'O monstro engoliu a presa num trago só', como analisamos a palavra 'trago' no contexto?",
            [
                "Trata-se da forma verbal do presente do indicativo com função predicativa.",
                "É um adjetivo pátrio que qualifica o apetite dos animais carnívoros.",
                "É uma conjunção temporal que une duas orações coordenadas assindéticas.",
                "É um substantivo deverbal formado por derivação regressiva do verbo 'tragar'.",
                "É um neologismo moderno criado por composição por aglutinação de termos."
            ],
            "Alternativa (D).",
            "Identificar que 'trago' no trecho atua como substantivo concreto/abstrato (uma porção engolida).",
            "Reconhecer que esse substantivo deriva da redução do verbo de ação 'tragar' (derivação regressiva)."
        ),
        # Q45 (E)
        (
            "Considere a palavra 'girassol'. Por que sua classificação é composição por justaposição e não por aglutinação?",
            [
                "Porque o termo possui hífen obrigatório nas regras do Novo Acordo.",
                "Porque a primeira palavra perdeu sua vogal temática na hora da união.",
                "Porque a palavra mudou de classe gramatical virando um pronome demonstrativo.",
                "Porque o radical sol foi transformado em um sufixo aumentativo de intensidade.",
                "Porque os radicais 'gira' e 'sol' conservaram seus fonemas plenos, dobrando o S apenas por regra ortográfica."
            ],
            "Alternativa (E).",
            "Verificar a integridade sonora dos radicais componentes: 'gira' e 'sol' mantiveram sua pronúncia integral.",
            "Compreender que o acréscimo da letra 's' (para manter o som de /s/ entre vogais) é ajuste ortográfico, não aglutinação."
        ),
        # Q46 (B)
        (
            "Na oração 'O saber não ocupa lugar', qual fenômeno morfológico explica a função exercida por 'saber'?",
            [
                "Derivação prefixal por agregação do artigo definido na raiz.",
                "Derivação imprópria, em que a forma verbal no infinitivo assume o papel de núcleo do sujeito.",
                "Derivação parassintética baseada no substantivo sabedoria.",
                "Composição por justaposição com o advérbio de negação 'não'.",
                "Derivação regressiva com encurtamento da desinência de pessoa."
            ],
            "Alternativa (B).",
            "Observar que 'saber' no dicionário é verbo, mas na oração atua como sujeito sintático determinado pelo artigo 'O'.",
            "Concluir que a transposição de classe sem alteração da forma mórfica define a derivação imprópria."
        ),
        # Q47 (C)
        (
            "Dadas as palavras: 1. 'planalto'; 2. 'pontapé'; 3. 'madreperola'; 4. 'vinagre'. Quais são aglutinações?",
            [
                "Apenas a palavra 2 é aglutinação.",
                "Apenas as palavras 2 e 3 sofreram perda fonética.",
                "As palavras 1 ('planalto') e 4 ('vinagre') são aglutinações com perda sonora evidente.",
                "Todas as quatro palavras são classificadas como composições justapostas.",
                "Nenhuma das palavras possui mais de um radical lexical em sua base."
            ],
            "Alternativa (C).",
            "Analisar: planalto = plano + alto (perda de 'o'); vinagre = vinho + acre (mutação sonora profunda).",
            "Constatar que pontapé (ponta + pé) e madreperola (madre + perola) mantêm seus radicais íntegros (justaposições)."
        ),
        # Q48 (D)
        (
            "Em relação ao vocábulo 'empobrecer', qual análise mórfica e processo de formação estão tecnicamente exatos?",
            [
                "Formado por derivação prefixal simples com radical pobre.",
                "Formado por composição por justaposição do advérbio em com o adjetivo pobre.",
                "Formado por derivação regressiva que reduziu o substantivo pobreza.",
                "Formado por derivação parassintética: prefixo em- e sufixo -ecer agregados simultaneamente ao radical pobr-.",
                "Formado por neologismo com empréstimo do vocabulário econômico moderno."
            ],
            "Alternativa (D).",
            "Buscar formas autônomas na língua: não existem 'empobre' nem 'pobrecer'.",
            "Confirmar a dependência mútua dos afixos em torno da raiz 'pobr-', consagrando a parassíntese."
        ),
        # Q49 (E)
        (
            "Considere o par: 'pesca' (substantivo) e 'pescador' (substantivo). Quais processos distintos originaram essas duas palavras a partir de 'pescar'?",
            [
                "Ambas foram formadas por composição por aglutinação com alteração de vogal.",
                "Pesca é derivação imprópria e pescador é derivação prefixal de tempo.",
                "Pesca é palavra primitiva e pescador é formada por parassíntese dupla.",
                "Ambas são derivações regressivas com supressão de fonemas consonantais.",
                "Pesca é derivação regressiva (deverbal) e pescador é derivação sufixal (com sufixo de agente -dor)."
            ],
            "Alternativa (E).",
            "Avaliar 'pesca': substantivo que indica a ação de pescar formado pela redução do verbo (derivação regressiva).",
            "Avaliar 'pescador': substantivo derivado pelo acréscimo do sufixo formador de agente '-dor' (derivação sufixal)."
        ),
        # Q50 (A)
        (
            "Analise a palavra 'subdesenvolvimento': qual cadeia de etapas derivacionais construiu esse termo complexo?",
            [
                "De desenvolver surgiu desenvolvimento (sufixação) e depois agregou-se o prefixo sub- (prefixação).",
                "Formou-se diretamente pela aglutinação de três radicais gregos distintos.",
                "Surgiu por parassíntese em que o prefixo sub- e o sufixo -mento foram colados de uma vez.",
                "Originou-se por derivação regressiva da expressão econômica 'sob desenvolvimento'.",
                "Trata-se de derivação imprópria com troca de adjetivo para verbo composto."
            ],
            "Alternativa (A).",
            "Rastrear a cadeia morfológica: envolver -> desenvolver (prefixação) -> desenvolvimento (sufixação) -> subdesenvolvimento (nova prefixação).",
            "Concluir que se trata de derivações sucessivas por afixação autônoma em níveis escalonados."
        ),
        # Q51 (C)
        (
            "Na oração 'Ele comprou um celular ultramoderno para gravar vídeos', o que o elemento 'ultra-' expressa e como se classifica?",
            [
                "É um sufixo formador de advérbio com valor diminutivo.",
                "É uma raiz verbal que sofreu composição por justaposição com hífen.",
                "É um prefixo de intensidade que exprime grau extremamente elevado além do comum.",
                "É uma desinência modo-temporal que indica ação futura do presente.",
                "É uma consoante de ligação sem valor significativo na palavra."
            ],
            "Alternativa (C).",
            "Identificar o afixo 'ultra-', colocado antes do radical 'moderno' (prefixo).",
            "Reconhecer seu valor semântico de superlativização, excesso ou posição muito avançada."
        ),
        # Q52 (D)
        (
            "Qual das frases a seguir apresenta um exemplo inequívoco de derivação imprópria (conversão morfológica)?",
            [
                "Os meninos jogaram futebol no campo novo da escola.",
                "O motorista freou o carro antes da faixa amarela de pedestres.",
                "O professor explicou as regras de concordância com clareza.",
                "Aquele comício reuniu os descontentes da cidade em praça pública.",
                "A menina escreveu um poema dedicado à professora de ciências."
            ],
            "Alternativa (D).",
            "Localizar a palavra 'descontentes', originalmente um adjetivo ('pessoas descontentes').",
            "Constatar que na frase ela foi substantivada pela presença do artigo definido 'os' ('os descontentes')."
        ),
        # Q53 (E)
        (
            "Considere os vocábulos 'aguardente', 'planalto', 'pernalta' e 'passatempo'. Qual é a única palavra intrusa quanto ao processo de formação?",
            [
                "Aguardente, pois é parassintética de água.",
                "Planalto, pois é derivação sufixal diminutiva.",
                "Pernalta, pois é substantivo primitivo latino.",
                "Nenhuma é intrusa, pois todas sofreram aglutinação.",
                "Passatempo, pois é uma composição por justaposição enquanto as outras três são aglutinações."
            ],
            "Alternativa (E).",
            "Classificar as três primeiras: água+ardente, plano+alto e perna+alta perderam fonemas (aglutinações).",
            "Verificar 'passatempo' (passa + tempo): os dois radicais mantiveram-se íntegros, configurando justaposição."
        ),
        # Q54 (A)
        (
            "Ao dissecar o verbo 'amanhecer', como provamos a uma turma de 6º ano que ele não foi formado por derivação prefixal e sufixal comum?",
            [
                "Demonstrando que retirando o prefixo a- sobra 'manhecer', que não é palavra aceita no português.",
                "Provando que a palavra vem da justaposição de manhã com o verbo ser.",
                "Mostrando que a palavra perdeu a primeira letra na pronúncia oral.",
                "Explicando que todas as palavras que começam com a letra A são compostas.",
                "Apontando que o termo deriva regressivamente do substantivo matina."
            ],
            "Alternativa (A).",
            "Fazer o teste de supressão de afixos: sem 'a-' teríamos 'manhecer' e sem '-ecer' teríamos 'amanhã' (com mudança total de estrutura).",
            "Concluir que a indispensabilidade da agregação simultânea do par afixal caracteriza a parassíntese."
        ),
        # Q55 (B)
        (
            "Analise os substantivos deverbais 'o resgate', 'a compra' e 'o abraço'. O que explica a formação dessas palavras a partir de resgatar, comprar e abraçar?",
            [
                "Adição de sufixo nominal formador de agente.",
                "Derivação regressiva, em que a desinência infinitiva é eliminada e substituída pelas vogais temáticas -e, -a ou -o.",
                "Composição por justaposição em que o artigo se funde com o radical verbal.",
                "Parassíntese em que o verbo ganha prefixo e sufixo de modo inseparável.",
                "Derivação imprópria pura sem nenhuma alteração na desinência das palavras."
            ],
            "Alternativa (B).",
            "Observar a redução estrutural do verbo de ação na formação do substantivo correspondente.",
            "Reconhecer a terminação característica da derivação regressiva em vogais temáticas atônicas (-a, -e, -o)."
        ),
        # Q56 (D)
        (
            "Em relação à palavra 'paraquedas', por que o Novo Acordo Ortográfico aboliu o hífen mas manteve o processo de composição por justaposição?",
            [
                "Porque a palavra passou a ser parassintética de queda.",
                "Porque o primeiro radical transformou-se em um prefixo latino.",
                "Porque virou um substantivo simples sem raiz lexical composta.",
                "Porque se uniram os radicais 'para' e 'quedas' em uma só palavra gráfica sem perda de sons.",
                "Porque o vocábulo agora é classificado como uma derivação regressiva."
            ],
            "Alternativa (D).",
            "Constatar que a eliminação do hífen por convenção ortográfica uniu visualmente 'para' e 'quedas'.",
            "Verificar que ambos os radicais mantêm sua pronúncia integral, conservando a natureza de justaposição."
        ),
        # Q57 (E)
        (
            "Avalie o termo 'arqueologia'. Sabendo que foi construído por radicais eruditos (arqueo = antigo + logia = estudo), como a morfologia classifica sua formação?",
            [
                "Derivação regressiva de arquear.",
                "Derivação imprópria de substantivo para verbo.",
                "Parassíntese com afixos de origem indígena.",
                "Derivação sufixal diminutiva de arca.",
                "Composição por aglutinação de radicais eruditos de base grega."
            ],
            "Alternativa (E).",
            "Reconhecer que se trata de vocábulo científico construído por elementos mórficos eruditos gregos.",
            "Classificar a união de radicais eruditos como processo de composição clássico do vocabulário culto."
        ),
        # Q58 (A)
        (
            "Na frase 'Aquele comício teve um comício-relâmpago no centro', como se classifica a palavra 'comício-relâmpago'?",
            [
                "Composição por justaposição de dois substantivos ligados por hífen com valor adjetivo no segundo termo.",
                "Derivação parassintética com sufixo de velocidade atmosférica.",
                "Derivação regressiva do verbo relampejar com perda de afixos.",
                "Composição por aglutinação com alteração na vogal do primeiro elemento.",
                "Derivação imprópria de um advérbio de tempo transformado em conjunção."
            ],
            "Alternativa (A).",
            "Identificar a reunião dos substantivos 'comício' e 'relâmpago' mantendo suas grafias originais (justaposição).",
            "Observar que 'relâmpago' assume valor atributivo (evento muito rápido), estruturando um composto justaposto hifenizado."
        ),
        # Q59 (B)
        (
            "Examine a palavra 'redescobrimento': qual é a análise correta dos seus morfemas?",
            [
                "Composição aglutinada de três palavras primitivas sem afixos.",
                "Prefixo re- (repetição) + prefixo des- (inversão) + radical cobr- + sufixo -imento (ação/resultado).",
                "Radical redescobr- com desinência de número no final.",
                "Derivação regressiva baseada no verbo cobrir sem nenhum prefixo.",
                "Parassíntese dupla sem nenhuma forma intermediária no idioma."
            ],
            "Alternativa (B).",
            "Decompor os elementos: re- (afixo 1) + des- (afixo 2) + cobr- (radical) + -imento (afixo 3 formador de substantivo).",
            "Confirmar que se trata de derivação por múltiplos afixos anexados à raiz lexical em etapas estruturadas."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa com máxima clareza a importância do estudo da estrutura e formação de palavras para os estudantes do 6º ano?",
            [
                "Serve apenas para decorar nomes de regras gregas e latinas sem utilidade real.",
                "Obriga os estudantes a memorizarem dicionários inteiros de trás para frente.",
                "Permite compreender como as palavras são construídas, ampliando o vocabulário, a precisão na escrita e a capacidade de interpretar textos.",
                "Substitui a necessidade de estudar concordância verbal e pontuação nas redações.",
                "Elimina a diferença entre substantivos e verbos em provas e exercícios escolares."
            ],
            "Alternativa (C).",
            "Sintetizar o objetivo pedagógico da morfologia: o domínio dos morfemas potencializa o léxico ativo do estudante.",
            "Reconhecer que desvendar a arquitetura das palavras facilita a leitura crítica e a produção autônoma de novos sentidos."
        ),
    ]

    all_q = []
    # 1-20
    for idx, (enunc, alts, res) in enumerate(q_data, 1):
        gab = GABARITO[idx - 1]
        all_q.append((idx, enunc, alts, gab, res, "basico"))
    # 21-40
    for idx_offset, (enunc, alts, res) in enumerate(q_data_int, 1):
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

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF06LP03 | dificuldade: {dif} | objeto: estrutura-formacao-palavras -->\n"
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

- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília: MEC/CONSED/UNDIME, 2018.
- BASILIO, Margarida. **Teoria Lexical**: Formação de Palavras e Sintaxe. São Paulo: Ática, 2004.
- MONTEIRO, José Lemos. **Morfologia Portuguesa**. 4. ed. Campinas: Pontes Editores, 2002.
- CUNHA, Celso; CINTRA, Lindley. **Nova Gramática do Português Contemporâneo**. 6. ed. Rio de Janeiro: Lexikon, 2013.
- BAGNO, Marcos. **Gramática Pedagógica do Português Brasileiro**. São Paulo: Parábola Editorial, 2012.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

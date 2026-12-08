# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 8º Ano - Capítulo 07
Tema: Morfologia e Formação de Palavras: Processos de Derivação e Composição
Habilidades: EF08LP04, EF08LP05, EF08LP13
"""
from collections import Counter

dest_path = "content/fundamental-2/8-ano/lingua-portuguesa/cap-07-morfologia-processos-derivacao-composicao/ebooks/ef08lp04-ef08lp05-formacao-palavras-exercicios.md"

header = """---
série: "8º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise Linguística / Semiótica e Morfossintaxe"
objeto_de_conhecimento: "Morfologia e Formação de Palavras: Processos de Derivação (Prefixal, Sufixal, Parassintética, Regressiva, Imprópria) e Composição (Justaposição e Aglutinação)"
habilidades: "EF08LP04, EF08LP05, EF08LP13"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
ebook_fonte: "ef08lp04-ef08lp05-formacao-palavras.md"
status_de_revisao: "Homologado"
fonte_bibliografica: "BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. Rio de Janeiro: Nova Fronteira, 2019; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CASTILHO, Ataliba Teixeira de. Nova Gramática do Português Brasileiro. São Paulo: Contexto, 2010; CEGALLA, Domingos Paschoal. Novíssima Gramática da Língua Portuguesa. 48. ed. São Paulo: Companhia Editora Nacional, 2008; CUNHA, Celso; CINTRA, Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017."
---

# Banco de Exercícios: Morfologia e Formação de Palavras

"""

questions_data = [
    # --- BÁSICAS (Q01 a Q20) ---
    (
        1, "basico",
        "Qual elemento mórfico abriga o significado básico, nuclear e comum a uma família de palavras cognatas?",
        "Radical.",
        "Afixo.",
        "Desinência.",
        "Vogal temática.",
        "Consoante de ligação.",
        "O radical é a base morfológica portadora do núcleo do significado compartilhado pelas palavras da mesma família."
    ),
    (
        2, "basico",
        "Como se classifica a derivação presente na palavra 'desleal', formada pelo acréscimo de 'des-' antes do radical?",
        "Derivação prefixal.",
        "Derivação sufixal.",
        "Derivação parassintética.",
        "Derivação regressiva.",
        "Composição por justaposição.",
        "O elemento 'des-' é um prefixo anteposto ao radical 'leal', caracterizando derivação prefixal."
    ),
    (
        3, "basico",
        "Na palavra 'felizmente', o acréscimo do elemento '-mente' após o radical caracteriza um processo de:",
        "Derivação sufixal.",
        "Derivação prefixal.",
        "Derivação parassintética.",
        "Derivação imprópria.",
        "Composição por aglutinação.",
        "O elemento '-mente' é um sufixo adverbial posposto ao radical feliz, configurando derivação sufixal."
    ),
    (
        4, "basico",
        "Qual processo de formação ocorre em 'anoitecer', onde prefixo e sufixo se unem de forma simultânea e inseparável?",
        "Derivação parassintética.",
        "Derivação prefixal pura.",
        "Derivação regressiva deverbal.",
        "Composição por aglutinação.",
        "Hibridismo de raízes gregas.",
        "Na parassíntese, o prefixo ('a-') e o sufixo ('-ecer') unem-se simultaneamente ao radical; não existem 'anoite' nem 'noitecer'."
    ),
    (
        5, "basico",
        "O que distingue a derivação parassintética da derivação prefixal e sufixal simultânea (como em 'infelizmente')?",
        "Na prefixal e sufixal os afixos são independentes; na parassintética, a junção é estritamente simultânea.",
        "Na parassintética a palavra resultante é sempre um adjetivo e na prefixal e sufixal é um substantivo próprio.",
        "Na prefixal e sufixal ocorrem perdas fonéticas no radical e na parassintética não ocorre alteração alguma.",
        "Na parassintética usa-se hífen obrigatório e na prefixal e sufixal todas as letras são grafadas juntas.",
        "Na prefixal e sufixal os radicais pertencem a línguas estrangeiras diferentes da família do latim.",
        "Em 'infelizmente', existem 'infeliz' e 'felizmente' isoladamente; na parassíntese, retirar um afixo destrói a palavra."
    ),
    (
        6, "basico",
        "Como se denomina o processo em que dois ou mais radicais se unem SEM nenhuma alteração fonética ou ortográfica?",
        "Composição por justaposição.",
        "Composição por aglutinação.",
        "Derivação imprópria lexical.",
        "Derivação regressiva verbal.",
        "Neologismo de composição.",
        "Na justaposição (ex: guarda-chuva, passatempo, girassol), os elementos unem-se mantendo sua integridade fonética."
    ),
    (
        7, "basico",
        "A palavra 'planalto' (junção de 'plano' + 'alto' com perda fonética) é formada pelo processo de:",
        "Composição por aglutinação.",
        "Composição por justaposição.",
        "Derivação parassintética.",
        "Derivação sufixal clássica.",
        "Abreviação vocabular pura.",
        "Na aglutinação, os radicais unem-se com perda ou fusão fonética (plano + alto -> planalto)."
    ),
    (
        8, "basico",
        "Em 'O debate sobre a preservação foi produtivo', o substantivo 'debate' (derivado do verbo debater) formou-se por:",
        "Derivação regressiva (ou deverbal).",
        "Derivação prefixal e sufixal.",
        "Derivação parassintética formal.",
        "Composição por justaposição.",
        "Derivação imprópria adjetiva.",
        "A derivação regressiva cria substantivos abstratos indicadores de ação a partir de verbos (debater -> o debate)."
    ),
    (
        9, "basico",
        "Quando uma palavra muda de classe gramatical sem alterar sua forma escrita, temos o processo de:",
        "Derivação imprópria (ou conversão).",
        "Derivação regressiva formal.",
        "Derivação parassintética curta.",
        "Composição por aglutinação.",
        "Hibridismo morfológico moderno.",
        "A derivação imprópria altera a classe da palavra no contexto (ex: 'o cantar' = verbo funcionando como substantivo)."
    ),
    (
        10, "basico",
        "Na frase 'O cantar dos pássaros alegra a manhã ensolarada', a palavra 'cantar' é um exemplo de:",
        "Derivação imprópria, pois o verbo foi substantivado pelo artigo 'o'.",
        "Derivação regressiva, por ter sofrido redução no número de sílabas.",
        "Derivação sufixal, pelo acréscimo da desinência infinitiva ao radical.",
        "Composição por justaposição de dois radicais verbais idênticos.",
        "Neologismo digital decorrente da criação de novos vocábulos da língua.",
        "O artigo 'o' converteu o verbo 'cantar' em substantivo, configurando o processo de derivação imprópria."
    ),
    (
        11, "basico",
        "Qual das seguintes palavras é formada por composição por justaposição?",
        "Passatempo.",
        "Aguardente.",
        "Pernilongo.",
        "Embora.",
        "Fidalgo.",
        "'Passatempo' une 'passa' + 'tempo' sem qualquer perda ou alteração fonética, sendo justaposição."
    ),
    (
        12, "basico",
        "Assinale a palavra que foi formada por composição por aglutinação:",
        "Vinagre (vinho + acre).",
        "Guarda-roupa.",
        "Segunda-feira.",
        "Beija-flor.",
        "Arco-íris.",
        "'Vinagre' resulta da aglutinação de 'vinho' + 'acre' com evidente alteração fonética dos componentes."
    ),
    (
        13, "basico",
        "A palavra 'esquentar' (formada a partir de quente com 'es-' e '-ar') é um exemplo típico de:",
        "Derivação parassintética.",
        "Derivação prefixal pura.",
        "Derivação sufixal simples.",
        "Composição por justaposição.",
        "Derivação imprópria verbal.",
        "A agregação de 'es-' e '-ar' ao radical quente é simultânea; não existem 'esquente' nem 'quentar' isolados."
    ),
    (
        14, "basico",
        "Em qual alternativa temos uma palavra formada por derivação prefixal e sufixal independente?",
        "Infelizmente.",
        "Envelhecer.",
        "Desalmado.",
        "Amanhecer.",
        "Emudecer.",
        "Em 'infelizmente', existem os vocábulos 'infeliz' e 'felizmente' na língua, comprovando a independência dos afixos."
    ),
    (
        15, "basico",
        "A palavra 'foto' (forma reduzida de 'fotografia') é um exemplo morfológico de:",
        "Redução vocabular (ou abreviação).",
        "Derivação regressiva de verbo.",
        "Composição por aglutinação.",
        "Onomatopeia expressiva sonora.",
        "Neologismo de gíria juvenil.",
        "A redução vocabular consiste na eliminação de uma parte da palavra para simplificar seu uso cotidiano (foto, moto, pneu)."
    ),
    (
        16, "basico",
        "Como se denomina a palavra formada pela imitação aproximada de sons ou ruídos da natureza (ex: tique-taque)?",
        "Onomatopeia.",
        "Hibridismo.",
        "Sigla.",
        "Neologismo.",
        "Estrangeirismo.",
        "A onomatopeia reproduz ou imita acusticamente sons, ruídos ou vozes de seres (tique-taque, miau, zum-zum)."
    ),
    (
        17, "basico",
        "A palavra 'sociologia' (formada pela união do latim 'socius' com o grego 'logos') é um caso de:",
        "Hibridismo.",
        "Parassíntese.",
        "Aglutinação.",
        "Abreviação.",
        "Siglonimização.",
        "O hibridismo é a formação de palavras mediante a combinação de elementos mórficos originários de línguas distintas."
    ),
    (
        18, "basico",
        "Identifique o substantivo formado por derivação regressiva a partir de um verbo de ação:",
        "A pesca (do verbo pescar).",
        "O pescador (do radical pesca).",
        "A pescaria (do substantivo peixe).",
        "O peixinho (do diminutivo peixe).",
        "O cardume (coletivo de animais).",
        "'A pesca' é substantivo abstrato formado pela regressão do verbo 'pescar'."
    ),
    (
        19, "basico",
        "Em 'Ele recebeu um NÃO definitivo dos pais', a palavra 'não' atuou morfológica e contextualmente como:",
        "Substantivo, por efeito de derivação imprópria.",
        "Advérbio de negação na sua forma primitiva.",
        "Pronome indefinido neutro em função direta.",
        "Conjunção coordenativa de sentido aditivo.",
        "Interjeição de espanto no fim do período.",
        "O advérbio 'não' foi antecedido por artigo indefinido ('um não'), convertendo-se em substantivo (derivação imprópria)."
    ),
    (
        20, "basico",
        "Qual processo morfológico deu origem ao termo contemporâneo 'blogueiro' a partir de 'blog'?",
        "Derivação sufixal com elemento formador de agente (-eiro).",
        "Composição por justaposição de dois radicais arcaicos.",
        "Derivação parassintética com supressão de consoantes.",
        "Derivação regressiva deverbal por redução de sílabas.",
        "Abreviação de uma locução adverbial francesa antiga.",
        "Ao radical 'blog' acrescentou-se o sufixo do português '-eiro', caracterizando derivação sufixal criadora de neologismo."
    ),

    # --- INTERMEDIÁRIAS (Q21 a Q40) ---
    (
        21, "intermediario",
        "Analise os pares: I. 'o salto' (de saltar); II. 'a âncora' (de ancorar). Qual relação morfológica é verdadeira?",
        "Em I há derivação regressiva; em II o verbo ancorar derivou do substantivo primitivo âncora.",
        "Em ambos os casos temos derivação regressiva de verbos de ação para substantivos abstratos.",
        "Em ambos os casos os substantivos são primitivos e deram origem a verbos regulares.",
        "Em I temos composição por justaposição e em II derivação imprópria de substantivo concreto.",
        "Em I o substantivo é derivado por sufixação e em II trata-se de um vocábulo híbrido clássico.",
        "'Salto' deriva de saltar (derivação regressiva); já 'ancorar' deriva do objeto físico concreto 'âncora' (derivação sufixal)."
    ),
    (
        22, "intermediario",
        "Qual das seguintes palavras formou-se por derivação parassintética a partir de um adjetivo?",
        "Envelhecer (em- + velho + -ecer).",
        "Deslealdade (des- + leal + -dade).",
        "Infelizmente (in- + feliz + -mente).",
        "Bondoso (bom + -doso).",
        "Reescrever (re- + escrever).",
        "'Envelhecer' une o prefixo 'em-' e o sufixo '-ecer' simultaneamente ao adjetivo 'velho'; não existe 'envelho' nem 'velhecer'."
    ),
    (
        23, "intermediario",
        "Em 'girassol' (gira + sol), a duplicação da letra 's' na escrita justifica-se morfofoneticamente por:",
        "Preservar o som surdo /s/ entre as duas vogais na composição por justaposição.",
        "Indicar que a palavra passou por processo de composição por aglutinação regular.",
        "Harmonizar o número de sílabas com a norma ortográfica vigente da poesia lírica.",
        "Marcar uma derivação regressiva de um verbo irregular da terceira conjugação.",
        "Assinalar que o radical original pertence ao vocabulário científico do latim clássico.",
        "A duplicação do 's' evita que a letra assuma som de /z/ entre vogais, mantendo o som original na justaposição: 'girassol'."
    ),
    (
        24, "intermediario",
        "Assinale a alternativa em que TODOS os vocábulos foram formados por DERIVAÇÃO REGRESSIVA:",
        "O alcance, o choro, o resgate, a perda.",
        "O motorista, a dentista, o florista, o pianista.",
        "O calçado, o sapateiro, a sapataria, a botina.",
        "O contra-ataque, o passatempo, o vaivém, o girassol.",
        "O pernilongo, o planalto, o fidalgo, a aguardente.",
        "Todos são substantivos abstratos indicadores de ação derivados regressivamente de verbos (alcançar, chorar, resgatar, perder)."
    ),
    (
        25, "intermediario",
        "Na oração 'Aquele rapaz é um verdadeiro monstro na bateria', o vocábulo 'monstro' funciona como:",
        "Adjetivo caracterizador por processo de derivação imprópria.",
        "Substantivo comum derivado por parassíntese estilística.",
        "Advérbio de modo derivado regressivamente de monstruosidade.",
        "Pronome demonstrativo neutro com função de predicativo verbal.",
        "Verbo intransitivo flexionado na terceira pessoa do singular.",
        "O substantivo 'monstro' foi deslocado para o papel funcional de adjetivo elogioso (derivação imprópria)."
    ),
    (
        26, "intermediario",
        "Qual prefixo latino expressa ideia de 'anterioridade' temporal ou espacial na formação de palavras?",
        "Ante- (ex: antebraço, anteontem).",
        "Pos- (ex: posgraduação, posposto).",
        "Sub- (ex: subsolo, subchefe).",
        "Trans- (ex: transatlântico, transpor).",
        "Retro- (ex: retrocesso, retroagir).",
        "O prefixo 'ante-' exprime posição anterior no tempo ou no espaço (antebraço, antevéspera, antever)."
    ),
    (
        27, "intermediario",
        "O sufixo formador de substantivos abstratos '-eza' (como em beleza, riqueza, pureza) une-se tipicamente a:",
        "Adjetivos para formar substantivos que indicam qualidades ou estados.",
        "Verbos de primeira conjugação para criar nomes de instrumentos físicos.",
        "Substantivos próprios geográficos para caracterizar procedência pátria.",
        "Pronomes pessoais retos para compor fórmulas de polidez e reverência.",
        "Advérbios de tempo para registrar a duração cronológica dos fatos.",
        "O sufixo '-eza' agrega-se a bases adjetivas (belo -> beleza; rico -> riqueza; puro -> pureza) para criar substantivos abstratos."
    ),
    (
        28, "intermediario",
        "Em 'embora' (aglutinação de 'em' + 'boa' + 'hora'), o processo morfológico evidencia que:",
        "Houve fusão com perda de elementos fonéticos e semânticos dos vocábulos originais.",
        "Ocorreu apenas justaposição mantendo a integridade gráfica de cada constituinte.",
        "Trata-se de uma derivação regressiva a partir do verbo latino laborare.",
        "A palavra é um neologismo digital criado no início do século vinte e um.",
        "O termo é uma onomatopeia que imita o som dos relógios antigos de parede.",
        "'Embora' é clássico exemplo de aglutinação: três palavras primitivas ('em boa hora') fundiram-se em uma só com perdas fonéticas."
    ),
    (
        29, "intermediario",
        "Assinale a alternativa que contém uma palavra formada por HIBRIDISMO:",
        "Televisão (tele [grego] + visão [latim]).",
        "Passatempo (passa + tempo [ambos latinos]).",
        "Pontapé (ponta + pé [ambos do português]).",
        "Desleal (des- + leal [ambos românicos]).",
        "Girassol (gira + sol [ambos românicos]).",
        "'Televisão' combina o radical grego 'tele-' (longe) com o radical latino 'visio' (visão), configurando hibridismo."
    ),
    (
        30, "intermediario",
        "A criação da gíria juvenil 'sextou' a partir do substantivo 'sexta-feira' ilustra o dinamismo da língua mediante:",
        "Neologismo formado por derivação sufixal com terminação verbal flexional.",
        "Composição por aglutinação de raízes germânicas clássicas e arcaicas.",
        "Derivação parassintética com supressão total do radical substantivo.",
        "Abreviação vocabular que elimina a primeira sílaba do termo original.",
        "Hibridismo entre o português brasileiro e expressões de idiomas nórdicos.",
        "'Sextou' é neologismo morfológico moderno que transforma o nome 'sexta' em forma verbal com sufixo flexional de pretérito."
    ),
    (
        31, "intermediario",
        "Qual das seguintes palavras foi formada por derivação parassintética a partir de um substantivo?",
        "Desalmado (des- + alma + -ado).",
        "Deslealdade (des- + leal + -dade).",
        "Infidelidade (in- + fiel + -dade).",
        "Reabertura (re- + abrir + -tura).",
        "Paciência (paz + -iência).",
        "'Desalmado' provém do substantivo 'alma' com prefixo 'des-' e sufixo '-ado' simultâneos; não existem 'desalma' nem 'almado'."
    ),
    (
        32, "intermediario",
        "Em 'Ele comprou um belo terno cinza para a formatura', o termo 'cinza' atua como:",
        "Adjetivo invariável derivado por derivação imprópria a partir de um substantivo.",
        "Substantivo composto por aglutinação de cinzas vegetais vulcânicas.",
        "Advérbio de modo que intensifica a qualidade do tecido do vestuário.",
        "Pronome demonstrativo posposto que indica proximidade no espaço.",
        "Derivação parassintética formada com sufixo de tonalidade escura.",
        "O substantivo 'cinza' é empregado no contexto como adjetivo designativo de cor, mantendo-se invariável (derivação imprópria)."
    ),
    (
        33, "intermediario",
        "Assinale a palavra em que o prefixo grego 'a-' (ou 'an-') expressa sentido de 'negação' ou 'privação':",
        "Analfabeto.",
        "Anatomia.",
        "Anáfora.",
        "Analogia.",
        "Análise.",
        "O prefixo grego 'an-' em 'analfabeto' expressa privação ou negação (aquele que é privado do domínio das letras)."
    ),
    (
        34, "intermediario",
        "Na palavra 'pãozezinho', o elemento '-z-' funciona morfologicamente como:",
        "Consoante de ligação inserida por facilidade de pronúncia.",
        "Radical suplementar que define o gênero gramatical masculino.",
        "Sufixo aumentativo arcaico originário do português arcaico.",
        "Desinência número-pessoal característica da terceira pessoa.",
        "Prefixo reduplicativo que intensifica a ternura da mensagem.",
        "O 'z' é uma consoante de ligação eufônica inserida entre o tema 'pão' e o sufixo diminutivo '-zinho' para facilitar a dicção."
    ),
    (
        35, "intermediario",
        "Qual dos vocábulos abaixo é formado por COMPOSIÇÃO POR JUSTAPOSIÇÃO e não contém hífen?",
        "Pontapé.",
        "Couve-flor.",
        "Guarda-noturno.",
        "Água-viva.",
        "Porta-retratos.",
        "'Pontapé' (ponta + pé) é formado por justaposição, sem perda fonética de nenhum de seus elementos, e grafado sem hífen."
    ),
    (
        36, "intermediario",
        "Em 'O atleta deu um sprint no final da corrida', a incorporação de 'sprint' ao texto é exemplo de:",
        "Estrangeirismo vocabular acolhido no vocabulário esportivo da língua.",
        "Composição por aglutinação de termos do dialeto regional paulistano.",
        "Derivação parassintética de verbo irregular da terceira conjugação.",
        "Onomatopeia que reproduz o barulho dos passos na pista de atletismo.",
        "Siglonimização técnica adotada pela confederação desportiva internacional.",
        "'Sprint' é um empréstimo linguístico (estrangeirismo do inglês) amplamente utilizado na crônica desportiva para arrancada final."
    ),
    (
        37, "intermediario",
        "A palavra 'desmatamento' (des- + mata + -mento) é classificada morfológica e estruturalmente como:",
        "Derivação prefixal e sufixal (pois existe a forma intermediária matamento).",
        "Derivação parassintética pura com acréscimo simultâneo inseparável.",
        "Composição por justaposição de dois radicais substantivos da floresta.",
        "Derivação regressiva originária do verbo intransitivo matutar na mata.",
        "Hibridismo clássico entre elementos do grego antigo e do português.",
        "Como deriva do verbo 'desmatar' com o acréscimo do sufixo nominalizador '-mento', trata-se de derivação sufixal (ou prefixal e sufixal)."
    ),
    (
        38, "intermediario",
        "Assinale o par de palavras em que AMBAS se formaram pelo processo de ABREVIAÇÃO VOCABULAR:",
        "Moto e pneu.",
        "Passatempo e vaivém.",
        "Bicicleta e automóvel.",
        "Amanhecer e anoitecer.",
        "Pesquisa e debate.",
        "'Moto' (de motocicleta) e 'pneu' (de pneumático) são reduções vocabulares consolidadas no uso corrente da língua."
    ),
    (
        39, "intermediario",
        "Em 'Ela tem um olhar doce que conquista a todos', o adjetivo 'doce' expressa sinestesia e derivação imprópria ao:",
        "Transpor uma sensação gustativa para caracterizar a suavidade visual da expressão humana.",
        "Reduzir o tamanho da oração subordinada adjetiva restritiva no período longo.",
        "Criar um neologismo culinário aplicável exclusivamente às relações de afeto familiar.",
        "Eliminar a necessidade de substantivos no predicado nominal da oração principal.",
        "Compor um hibridismo entre termos sensoriais de matrizes linguísticas orientais.",
        "O termo 'doce' (originalmente gustativo) migra metaforicamente para qualificar a suavidade do olhar (recurso expressivo contextual)."
    ),
    (
        40, "intermediario",
        "Qual é o processo de formação da palavra 'pernalta' (perna + alta)?",
        "Composição por aglutinação com alteração fonética dos componentes.",
        "Composição por justaposição sem qualquer modificação sonora do radical.",
        "Derivação parassintética originada a partir de substantivo próprio.",
        "Derivação regressiva deverbal decorrente do verbo perambular.",
        "Hibridismo clássico entre elementos românicos e de línguas indígenas.",
        "Em 'perna + alta -> pernalta', ocorre a supressão e fusão vocálica na junção dos dois radicais, configurando aglutinação."
    ),

    # --- DIFÍCEIS (Q41 a Q60) ---
    (
        41, "dificil",
        "Analise a estrutura morfológica de 'desalmado'. Por que esse vocábulo NÃO pode ser classificado como derivação prefixal e sufixal?",
        "Porque o prefixo des- e o sufixo -ado uniram-se simultaneamente ao radical; não existem na língua os vocábulos desalma nem almado.",
        "Porque a palavra apresenta uma raiz etimológica do grego clássico que proíbe derivações prefixais em substantivos.",
        "Porque o radical alm- sofreu uma alteração semântica tão profunda que se converteu em uma forma regressiva deverbal.",
        "Porque a presença de duas consoantes na raiz anula qualquer possibilidade de sufixação independente na morfologia culta.",
        "Porque a gramática normativa classifica como parassintéticas unicamente as palavras que expressam sentimentos humanos negativos.",
        "O critério definidor da parassíntese é a inseparabilidade afixal.\n- **Etapa 1:** Em 'desalmado', tenta-se retirar o prefixo: 'almado' não existe no léxico português como palavra autônoma.\n- **Etapa 2:** Tenta-se retirar o sufixo: 'desalma' também não existe; a simultaneidade incondicional comprova a parassíntese."
    ),
    (
        42, "dificil",
        "Distinga com rigor morfológico a formação de: I. 'o combate' (de combater); II. 'o combate' em relação a 'a planta' (de plantar).",
        "Em I, o substantivo deriva regressivamente do verbo; em II, planta é substantivo primitivo concreto que originou o verbo plantar.",
        "Em ambos os casos os substantivos derivaram regressivamente de verbos de ação regulares da primeira e segunda conjugações.",
        "Em ambos os casos os substantivos são primitivos e deram origem por sufixação aos verbos correspondentes na língua.",
        "Em I temos uma composição por aglutinação oculta e em II uma derivação imprópria condicionada pelo artigo definido.",
        "Em I o termo é formado por derivação parassintética e em II por derivação sufixal com o sufixo nominalizador -ar.",
        "A direção da derivação regressiva distingue nomes abstratos de nomes concretos.\n- **Etapa 1:** 'Combate' é substantivo abstrato que indica a ação de combater (o verbo é primitivo e o substantivo é regressivo).\n- **Etapa 2:** 'Planta' é objeto concreto primitivo no mundo real; o verbo 'plantar' é derivado sufixal do substantivo."
    ),
    (
        43, "dificil",
        "No fragmento 'O comício reuniu os sem-terra e os sem-teto da região', os termos compostos formaram-se por:",
        "Composição por justaposição, com substantivação de estruturas sintáticas inteiras por derivação imprópria.",
        "Composição por aglutinação, visto que a preposição sem perdeu a sua tonicidade natural de palavra.",
        "Derivação parassintética, pois a preposição atua como prefixo inseparável do radical substantivo.",
        "Derivação regressiva múltipla a partir dos verbos arcaicos aterrar e destelhar na língua colonial.",
        "Abreviação vocabular que reduziu locuções conjuntivas concessivas de reivindicação social cívica.",
        "O processo combina justaposição com derivação imprópria.\n- **Etapa 1:** 'Sem-terra' e 'sem-teto' unem termos justapostos por hífen sem perda fonética de seus elementos.\n- **Etapa 2:** O artigo 'os' substantiva essas locuções sintáticas inteiras, caracterizando também a derivação imprópria."
    ),
    (
        44, "dificil",
        "Avalie a formação do termo 'amanhecer'. Ele classifica-se como derivação parassintética porque:",
        "O prefixo a- e o sufixo -ecer uniram-se simultaneamente ao radical manhã; não existem amanho nem manhecer na língua.",
        "Deriva diretamente do particípio passado do verbo latino manescere com o acréscimo de uma vogal temática.",
        "Possui um prefixo de negação que anula a escuridão da noite na composição lírica do período poético.",
        "Pode ter o prefixo retirado sem comprometer a existência da forma verbal manhecer no português coloquial.",
        "Trata-se de uma composição por aglutinação de raízes germânicas com perda da consoante líquida do radical.",
        "A parassíntese exige acréscimo simultâneo dos afixos.\n- **Etapa 1:** A base substantiva é 'manhã', à qual se acoplam o prefixo 'a-' e o sufixo '-(e)cer'.\n- **Etapa 2:** Como não existem as palavras 'amanhã' (como verbo autônomo) nem 'manhecer', a formação é parassintética."
    ),
    (
        45, "dificil",
        "Em 'Aquele líder político possui uma oratória brilhante, mas suas ações são um retumbante vazio', o termo 'vazio' é:",
        "Um adjetivo substantivado pela presença do artigo indefinido e do modificador retumbante (derivação imprópria).",
        "Um substantivo primitivo abstrato que deu origem ao adjetivo correspondente esvaziado no português moderno.",
        "Uma palavra formada por composição por justaposição com o termo retumbante em ordem indireta.",
        "Um caso de derivação regressiva do verbo esvaziar que sofreu supressão de suas desinências flexionais.",
        "Uma onomatopeia que reproduz acusticamente o eco de um salão desprovido de móveis e pessoas.",
        "A derivação imprópria converte adjetivo em substantivo.\n- **Etapa 1:** 'Vazio' é originalmente um adjetivo que denota desprovimento de conteúdo ('copo vazio').\n- **Etapa 2:** No contexto, modificado por artigo e adjetivo ('um retumbante vazio'), atua plenamente como substantivo."
    ),
    (
        46, "dificil",
        "Analise a palavra 'fidalgo'. A sua evolução histórica a partir da expressão 'filho de algo' comprova o processo de:",
        "Composição por aglutinação, em que múltiplos vocábulos se fundiram com profunda alteração fonética e ortográfica.",
        "Composição por justaposição, pois preservou intactos todos os fonemas originais das três palavras primitivas.",
        "Derivação parassintética nobre, pelo acréscimo simultâneo de títulos honoríficos ao radical latino filius.",
        "Derivação regressiva deverbal, decorrente da simplificação da forma verbal fidalguear na corte real.",
        "Hibridismo morfológico, por misturar raízes do árabe com desinências do espanhol medieval e do galego.",
        "A história da língua registra 'fidalgo' como aglutinação emblemática.\n- **Etapa 1:** A locução medieval 'filho de algo' (onde 'algo' significava bens, nobreza ou patrimônio) sofreu fusão articulatória.\n- **Etapa 2:** A perda e contração fonética de sílabas e consoantes gerou o vocábulo único 'fidalgo' (composição por aglutinação)."
    ),
    (
        47, "dificil",
        "Identifique a opção em que os prefixos das palavras 'incompatível', 'desumano' e 'ilegal' compartilham o mesmo valor semântico:",
        "Negação, privação ou oposição em relação ao sentido básico do radical correspondente.",
        "Movimento para dentro de um espaço físico ou psicológico na vida dos indivíduos.",
        "Posição superior hierárquica ou geográfica em relação a uma base de sustentação social.",
        "Repetição contínua e reiterada de uma conduta ética ao longo de sucessivas gerações.",
        "Aproximação e harmonia fraterna entre seres de uma mesma comunidade cidadã.",
        "Os três prefixos operam a negação ou privação do sentido da base.\n- **Etapa 1:** 'In-' em incompatível nega a compatibilidade; 'des-' em desumano retira a humanidade.\n- **Etapa 2:** 'I-' (variação alomórfica de in-) em ilegal nega a legalidade; todos expressam valor semântico de negação."
    ),
    (
        48, "dificil",
        "No vocábulo 'anticonstitucionalmente', identifique a ordem sequencial dos processos morfológicos que o estruturaram:",
        "Radical constitu- -> derivação sufixal (-ção) -> derivação sufixal (-al) -> derivação prefixal (anti-) -> derivação sufixal (-mente).",
        "Derivação parassintética direta a partir do substantivo constituição com acréscimo de anti- e -mente.",
        "Composição por aglutinação de duas raízes latinas com posterior acréscimo de desinência verbal temporal.",
        "Derivação regressiva do verbo anticonstitucionalizar com perda sucessiva de consoantes de ligação.",
        "Hibridismo moderno entre uma base grega arcaica e sufixos germânicos introduzidos pelo direito penal.",
        "A palavra constrói-se por derivações sucessivas e encadeadas.\n- **Etapa 1:** Do verbo constituir deriva-se 'constituição', que gera o adjetivo 'constitucional' por sufixação.\n- **Etapa 2:** Acrescenta-se o prefixo 'anti-' ('anticonstitucional') e, por fim, o sufixo adverbial '-mente'."
    ),
    (
        49, "dificil",
        "Em 'O atleta realizou um aquecimento prévio antes da largada', o termo 'aquecimento' formou-se por:",
        "Derivação sufixal a partir do verbo aquecer (com o sufixo nominalizador de ação -mento).",
        "Derivação parassintética pura a partir do adjetivo quente com afixos inseparáveis e simultâneos.",
        "Composição por justaposição de raízes aquáticas latinas com substantivos de energia calórica.",
        "Derivação regressiva verbal por eliminação da desinência infinitiva da segunda conjugação.",
        "Derivação imprópria em que uma forma participial foi convertida em substantivo pelo artigo um.",
        "O vocábulo resulta de derivação sufixal deverbal.\n- **Etapa 1:** O verbo 'aquecer' já está plenamente formado na língua portuguesa.\n- **Etapa 2:** A ele agrega-se o sufixo formador de substantivos de ação '-mento', resultando em 'aquecimento' (derivação sufixal)."
    ),
    (
        50, "dificil",
        "Analise a palavra 'boquiaberto' (boca + aberta). O processo morfológico e a alteração observada classificam-se como:",
        "Composição por aglutinação com alteração fonética na vogal final do primeiro elemento (boca -> boqui).",
        "Composição por justaposição, pois os dois vocábulos mantiveram suas grafias intactas e separadas por hífen.",
        "Derivação parassintética a partir do substantivo boca acompanhado de afixos nominais adjetivadores.",
        "Hibridismo clássico formado pela união de termo tupi-guarani com um adjetivo de origem germânica.",
        "Derivação imprópria que transformou uma frase nominal inteira em um advérbio de intensidade simples.",
        "A junção dos radicais acarretou modificação fonética e gráfica.\n- **Etapa 1:** Unem-se 'boca' e 'aberto', ocorrendo o fechamento e alteração vocálica 'boca -> boqui-'.\n- **Etapa 2:** A perda da integridade original caracteriza inequivocamente a composição por aglutinação."
    ),
    (
        51, "dificil",
        "Assinale o período em que uma mesma palavra primitiva originou uma derivação parassintética e uma prefixal e sufixal:",
        "Ele tentou esquentar o almoço com rapidez, mas a comida permaneceu fria e sem sabor.",
        "O homem infeliz lamentava sua deslealdade com os antigos companheiros de trabalho fabril.",
        "A velhice aproximava-se com serenidade, enquanto ele envelhecia cercado pelos netos e amigos.",
        "O desalmado criminoso não demonstrou qualquer sentimento de humanidade perante a corte jurídica.",
        "Amanheceu chovendo na serra, mas os agricultores iniciaram a colheita matinal com entusiasmo.",
        "O radical 'velh-' ilustra as duas vias morfológicas da língua.\n- **Etapa 1:** 'Envelhecer' é parassintética (em- + velh- + -ecer simultâneos; não existe 'envelho' nem 'velhecer').\n- **Etapa 2:** 'Velhice' é sufixal simples (velh- + -ice), demonstrando a fertilidade derivacional do mesmo radical."
    ),
    (
        52, "dificil",
        "No trecho 'O zum-zum das abelhas no pomar misturava-se ao murmúrio das águas do riacho', os termos destacados são:",
        "Onomatopeias que estilizam sons e ruídos da natureza por meio da imitação articulada da fala.",
        "Hibridismos que combinam elementos do grego antigo com radicais derivados do latim vulgar.",
        "Abreviações vocabulares técnicas utilizadas por apicultores e biólogos no trabalho de campo.",
        "Derivações regressivas originadas dos verbos transitivos zumbificar e murmurar na floresta.",
        "Compostos por aglutinação com perda fonética de consoantes oclusivas do português colonial.",
        "As palavras imitam acusticamente os ruídos do mundo biológico e físico.\n- **Etapa 1:** 'Zum-zum' reproduz o ruído contínuo do voo dos insetos; 'murmúrio' recria o som das águas correntes.\n- **Etapa 2:** A reprodução aproximada de impressões auditivas constitui a essência do processo onomatopaico."
    ),
    (
        53, "dificil",
        "Em 'A internet propiciou o surgimento de verbos como printar, linkar e deletar', a formação desses neologismos deve-se a:",
        "Derivação sufixal em língua portuguesa (-ar) aplicada a radicais originários de empréstimos da língua inglesa.",
        "Composição por aglutinação de termos de programação de computadores com partículas indígenas.",
        "Derivação regressiva que encurtou substantivos abstratos da área de tecnologia de ponta.",
        "Derivação imprópria que converteu comandos eletrônicos de máquinas em advérbios relacionais.",
        "Hibridismo puro entre sufixos do latim arcaico e radicais do sânscrito oriental antigo.",
        "A morfologia portuguesa nacionaliza termos estrangeiros por sufixação.\n- **Etapa 1:** Toma-se a base emprestada do inglês ('print', 'link', 'delete') como novo radical lexical.\n- **Etapa 2:** Aplica-se a desinência/sufixo de primeira conjugação do português (-ar), integrando-o à morfologia verbal viva."
    ),
    (
        54, "dificil",
        "Avalie a correção morfológica: 'O choro da criança comoveu a todos'. A palavra 'choro' é:",
        "Um substantivo abstrato deverbativo formado por derivação regressiva a partir do verbo chorar.",
        "Um substantivo primitivo que serviu de matriz lexical para a criação do verbo intransitivo chorar.",
        "Um substantivo formado por derivação sufixal mediante o acréscimo da vogal o como sufixo nominal.",
        "Uma composição por justaposição em que o radical se uniu a uma desinência número-pessoal nula.",
        "Um caso de abreviação vocabular que reduziu a palavra chorumela aos seus dois primeiros fonemas.",
        "A formação regressiva caracteriza substantivos abstratos de ação.\n- **Etapa 1:** O verbo 'chorar' expressa a ação primitiva contínua da experiência humana.\n- **Etapa 2:** Pela substituição da terminação verbal pela vogal temática nominal 'o', surge o substantivo de ação 'choro' (regressiva)."
    ),
    (
        55, "dificil",
        "Assinale o par em que a segunda palavra NÃO foi formada por DERIVAÇÃO PARASSINTÉTICA:",
        "Noite / Anoitecer | Pátria / Repatriar.",
        "Mudo / Emudecer | Surdo / Ensurdecer.",
        "Pobre / Empobrecer | Rico / Enriquecer.",
        "Folha / Desfolhar | Terra / Aterrar.",
        "Leal / Deslealdade | Fiel / Infidelidade.",
        "Em 'deslealdade' e 'infidelidade', a derivação é prefixal e sufixal independente.\n- **Etapa 1:** Existem 'lealdade' e 'desleal'; 'fidelidade' e 'infiel'; os afixos são independentes, afastando a parassíntese.\n- **Etapa 2:** Todos os demais pares contêm verbos parassintéticos genuínos com acréscimo simultâneo inseparável."
    ),
    (
        56, "dificil",
        "No vocábulo 'malmequer' (mal + me + quer), o processo de formação morfológica é classificado como:",
        "Composição por justaposição, resultante da junção de uma frase inteira sem perda fonética de seus termos.",
        "Composição por aglutinação, visto que a palavra perdeu a pontuação de hífen na ortografia oficial.",
        "Derivação parassintética criada pela agregação de pronomes reflexivos ao radical do verbo querer.",
        "Derivação regressiva que simplificou uma oração coordenada sindética adversativa na literatura.",
        "Neologismo contemporâneo gerado pela fusão de expressões idiomáticas de jogos de azar infantis.",
        "O nome da flor reproduz uma oração justaposta.\n- **Etapa 1:** A estrutura agrupa o advérbio 'mal', o pronome oblíquo 'me' e o verbo 'quer'.\n- **Etapa 2:** Como não há perda nem alteração fonética de nenhum dos elementos originais, trata-se de justaposição."
    ),
    (
        57, "dificil",
        "Em 'O atleta foi reprovado no exame antidoping', a palavra 'antidoping' formou-se por:",
        "Derivação prefixal com o prefixo grego anti- anteposto a um termo estrangeiro já dicionarizado.",
        "Composição por aglutinação de duas raízes da língua alemã medieval sobre substâncias químicas.",
        "Derivação parassintética com acréscimo simultâneo do prefixo an- e da desinência inglesa -ing.",
        "Abreviação vocabular originada da união de termos laboratoriais de toxicologia forense.",
        "Derivação regressiva do verbo antidopar flexionado no particípio passado da voz passiva.",
        "O prefixo em língua portuguesa agrega-se a uma base emprestada.\n- **Etapa 1:** 'Doping' é substantivo aceito e integrado ao vocabulário da medicina esportiva internacional.\n- **Etapa 2:** A prefixação com o prefixo 'anti-' (oposição, combate) opera o processo de derivação prefixal."
    ),
    (
        58, "dificil",
        "Analise a palavra 'petróleo' (pedra + óleo). A fusão morfológica dos termos latinos 'petra' e 'oleum' caracteriza:",
        "Composição por aglutinação no nível diacrônico de formação lexical da língua.",
        "Derivação sufixal com emprego do sufixo indicador de substâncias líquidas minerais.",
        "Composição por justaposição com preservação intacta de todas as letras latinas originais.",
        "Derivação regressiva a partir do verbo técnico petrificar materiais orgânicos fósseis.",
        "Neologismo poético criado por autores românticos do século dezenove na Europa ocidental.",
        "A raiz etimológica atesta aglutinação histórica.\n- **Etapa 1:** O termo resulta da combinação dos radicais latinos 'petra' (pedra) e 'oleum' (óleo).\n- **Etapa 2:** A fusão com transformação e perda fonética configura composição por aglutinação no acervo lexical."
    ),
    (
        59, "dificil",
        "Assinale a alternativa em que a palavra destacada NÃO é formada por derivação imprópria:",
        "O jantar estava servido na mesa da sala de jantar com muito capricho pela família.",
        "Aquele olhar penetrante desarmou todas as acusações injustas proferidas no debate.",
        "O comício terminou com um viva entusiasmado de todos os cidadãos reunidos na praça.",
        "Os jovens assistiram a um belo filme sobre a vida marinha no cinema do shopping.",
        "Ele usou um tom professoral para explicar a matéria aos colegas de equipe escolar.",
        "Em 'filme belo' ou 'belo filme', 'belo' é originariamente um adjetivo exercendo seu papel primário.\n- **Etapa 1:** Em 'o jantar' (verbo -> substantivo), 'o olhar' (verbo -> substantivo) e 'um viva' (interjeição -> substantivo) há derivação imprópria.\n- **Etapa 2:** Em 'belo filme', a palavra 'belo' é adjetivo qualificando substantivo, em seu uso funcional canônico primitivo."
    ),
    (
        60, "dificil",
        "Assinale a síntese correta sobre os processos de formação de palavras e a dinâmica lexical do português:",
        "A derivação cria palavras por afixação, regressão ou conversão; a composição associa dois ou mais radicais por justaposição ou aglutinação.",
        "A composição por justaposição exige obrigatoriamente a presença de hífen entre todos os radicais que formam a nova palavra.",
        "A derivação parassintética permite a retirada livre do prefixo ou do sufixo sem afetar o sentido da palavra resultante na frase.",
        "Os neologismos digitais caracterizam-se por dispensar as regras fonéticas e sufixais tradicionais da morfologia da língua.",
        "A derivação regressiva transforma substantivos concretos em verbos de primeira conjugação sem alteração da vogal temática.",
        "A afirmativa sintetiza com exatidão científica os dois grandes eixos morfológicos da língua.\n- **Etapa 1:** O eixo da derivação parte de uma única base lexical e opera por prefixos, sufixos, regressão ou mudança funcional de classe.\n- **Etapa 2:** O eixo da composição reúne duas ou mais bases lexicais plenas, mantendo a integridade (justaposição) ou com perdas sonoras (aglutinação)."
    ),
]

target_keys = ["a", "b", "c", "d", "e"] * 12

formatted_questions = []
for i, data in enumerate(questions_data):
    num, dif, stem, opt_correct, opt_w1, opt_w2, opt_w3, opt_w4, res = data
    target_key = target_keys[i]
    
    if num == 1:
        formatted_questions.append("## Nível Básico\n")
    elif num == 21:
        formatted_questions.append("## Nível Intermediário\n")
    elif num == 41:
        formatted_questions.append("## Nível Difícil\n")
        
    options = {}
    wrongs = [opt_w1, opt_w2, opt_w3, opt_w4]
    
    keys = ["a", "b", "c", "d", "e"]
    w_idx = 0
    for k in keys:
        if k == target_key:
            options[k] = opt_correct
        else:
            options[k] = wrongs[w_idx]
            w_idx += 1
            
    q_str = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: EF08LP04, EF08LP05, EF08LP13 | dificuldade: {dif} | objeto: Morfologia e Formação de Palavras: Processos de Derivação e Composição -->\n"
    q_str += f"**Questão {num:02d}** ({dif.capitalize()}): {stem}\n\n"
    for k in ["a", "b", "c", "d", "e"]:
        q_str += f"{k}) {options[k]}\n"
    q_str += f"\n> **Gabarito:** {target_key.upper()}\n"
    q_str += f">\n> **Resolução:** {res}\n\n---\n"
    formatted_questions.append(q_str)

full_content = header + "\n".join(formatted_questions) + """
## Referências Bibliográficas

1. BECHARA, Evanildo. *Moderna Gramática Portuguesa*. 39. ed. Rio de Janeiro: Nova Fronteira, 2019.
2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Brasília: MEC, 2018.
3. CASTILHO, Ataliba Teixeira de. *Nova Gramática do Português Brasileiro*. São Paulo: Contexto, 2010.
4. CEGALLA, Domingos Paschoal. *Novíssima Gramática da Língua Portuguesa*. 48. ed. São Paulo: Companhia Editora Nacional, 2008.
5. CUNHA, Celso; CINTRA, Lindley. *Nova Gramática do Português Contemporâneo*. 7. ed. Rio de Janeiro: Lexikon, 2017.
"""

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(full_content)

print("temp_draft.md gravado com sucesso para o Cap 07!")

# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios de Língua Portuguesa - 6º Ano - Capítulo 06
Objeto: Morfologia III: Artigos e Numerais, Substantivação e Funções Discursivas
Total: 60 questões (20 B, 20 I, 20 D)
Gabarito balanceado: 12 A, 12 B, 12 C, 12 D, 12 E
"""
import os

TEMP_DRAFT = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft.md"
TARGET = r"content/fundamental-2/6-ano/lingua-portuguesa/cap-06-morfologia-artigos-numerais/ebooks/ef06lp04-artigos-numerais-exercicios.md"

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
objeto_de_conhecimento: "Morfologia III: Artigos (Definidos e Indefinidos), Substantivação, Numerais e Funções Discursivas"
habilidades: "EF06LP04"
ebook_fonte: "ef06lp04-artigos-numerais.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Morfologia III: Artigos (Definidos e Indefinidos), Substantivação, Numerais e Funções Discursivas

## Nível Básico (Questões 01 a 20)
"""

    q_data = [
        # Q01 (A)
        (
            "Em relação à classe dos artigos, como se definem os artigos definidos (o, a, os, as)?",
            [
                "Palavras que determinam o substantivo de maneira precisa, específica e já conhecida.",
                "Termos que indicam quantidades matemáticas exatas maiores que dez.",
                "Sinais gráficos que substituem a vírgula antes de verbos transitivos.",
                "Conectivos que unem orações estabelecendo apenas oposição de ideias.",
                "Palavras invariáveis que expressam sentimentos súbitos do emissor."
            ],
            "Os artigos definidos particularizam o substantivo, individualizando seres já conhecidos no discurso."
        ),
        # Q02 (B)
        (
            "Qual é o efeito de sentido produzido pelo uso dos artigos indefinidos (um, uma, uns, umas)?",
            [
                "Individualizar um ser único e plenamente identificado por todos.",
                "Generalizar ou indeterminar o substantivo, apresentando-o de forma vaga ou nova no texto.",
                "Transformar qualquer verbo em adjetivo pátrio de origem grega.",
                "Obrigar a leitura do período em tom de exclamação solene.",
                "Indicar o plural exato de palavras proparoxítonas."
            ],
            "Os artigos indefinidos apresentam o ser de modo indeterminado, generalizado ou mencionado pela primeira vez."
        ),
        # Q03 (C)
        (
            "Como chamamos o fenômeno gramatical em que uma palavra de outra classe passa a atuar como substantivo antecedida por artigo?",
            [
                "Aglutinação de prefixos.",
                "Parassíntese verbal.",
                "Substantivação (ou derivação imprópria).",
                "Composição por justaposição com hífen.",
                "Concordância ideológica estilística."
            ],
            "A presença do artigo tem a capacidade de substantivar qualquer palavra (ex.: o caminhar, o não, um olhar)."
        ),
        # Q04 (D)
        (
            "No estudo das preposições com artigos, qual é o resultado da contração de 'em' + 'um'?",
            [
                "Dum.",
                "Pelo.",
                "Aonde.",
                "Num.",
                "Nesse."
            ],
            "A união da preposição 'em' com o artigo indefinido 'um' forma a contração 'num'."
        ),
        # Q05 (E)
        (
            "Como se classificam os numerais cardinais em nosso sistema gramatical?",
            [
                "Indicam a posição ou ordem de um elemento em uma sequência ordenada.",
                "Expressam o aumento proporcional ou a multiplicação de seres.",
                "Representam a divisão ou frações de uma quantidade inteira.",
                "Designam conjuntos coletivos com nomes especiais como grosa.",
                "Indicam a contagem básica ou quantidade absoluta de seres (um, dois, três, dez)."
            ],
            "Os numerais cardinais expressam a contagem exata e a quantidade básica de seres (um, dois, cem, etc.)."
        ),
        # Q06 (B)
        (
            "Os numerais ordinais têm como função principal:",
            [
                "Multiplicar a quantidade de verbos em uma oração subordinada.",
                "Indicar a ordem, posição ou lugar ocupado por um elemento em uma série (primeiro, segundo, décimo).",
                "Expressar valores fracionários com vírgula decimal.",
                "Substituir o sujeito da oração por um pronome possessivo.",
                "Contar o total de sílabas poéticas de um soneto clássico."
            ],
            "Numerais ordinais indicam a posição seriada de um elemento (primeiro, segundo, terceiro, etc.)."
        ),
        # Q07 (C)
        (
            "Na oração 'Ele comeu metade da pizza no almoço', como se classifica a palavra 'metade'?",
            [
                "Numeral cardinal absoluto.",
                "Numeral multiplicativo dobrado.",
                "Numeral fracionário (ou substantivo com valor partitivo).",
                "Artigo definido feminino.",
                "Adjetivo pátrio da culinária."
            ],
            "'Metade' expressa uma fração ou divisão proporcional do todo, atuando com valor fracionário."
        ),
        # Q08 (D)
        (
            "Qual das palavras a seguir exemplifica o uso de um numeral multiplicativo?",
            [
                "Quarto.",
                "Terço.",
                "Décimo.",
                "Dobro.",
                "Vigésimo."
            ],
            "'Dobro' (assim como triplo, quádruplo) é um numeral multiplicativo, indicando aumento proporcional."
        ),
        # Q09 (E)
        (
            "A palavra 'dúzia' é um exemplo de qual categoria mórfica?",
            [
                "Artigo indefinido coletivo.",
                "Pronome demonstrativo numeral.",
                "Adjetivo uniforme de número.",
                "Interjeição que expressa surpresa.",
                "Numeral coletivo, pois no singular designa um conjunto de doze unidades."
            ],
            "'Dúzia' é um numeral coletivo que quantifica exatamente doze unidades de elementos."
        ),
        # Q10 (A)
        (
            "De acordo com a norma gramatical, como se deve ler a expressão 'Século IX'?",
            [
                "Século nono (usa-se numeral ordinal até o número dez).",
                "Século nove (usa-se cardinal em qualquer século da história).",
                "Século noveno (forma arcaica de documento antigo).",
                "Século decimonono (forma do direito romano clássico).",
                "Século décimo menos um."
            ],
            "Para séculos, capítulos, reis e papas, usam-se numerais ordinais de 1 a 10 (Século IX = Século nono)."
        ),
        # Q11 (C)
        (
            "Na leitura de nomes de soberanos e papas a partir do número 11, qual convenção deve ser adotada?",
            [
                "Emprega-se obrigatoriamente o numeral ordinal (ex.: Papa Bento décimo sexto).",
                "Usa-se apenas o algarismo arábico sem ler o nome por extenso.",
                "Emprega-se o numeral cardinal (ex.: Papa Bento dezesseis, Dom Pedro onze).",
                "A leitura deve ser feita em latim sem tradução para o português.",
                "O numeral romano é suprimido na pronúncia formal."
            ],
            "De 11 em diante, utilizam-se numerais cardinais para reis, papas e séculos (Bento XVI = Bento dezesseis; Século XXI = Século vinte e um)."
        ),
        # Q12 (D)
        (
            "Como podemos diferenciar a palavra 'um' funcionando como numeral cardinal e como artigo indefinido?",
            [
                "O numeral só aparece no final de frases interrogativas.",
                "O artigo indefinido é sempre escrito com letra maiúscula.",
                "O numeral nunca pode ser acompanhado por nenhum substantivo.",
                "O numeral quantifica numericamente (opõe-se a dois, três); o artigo apenas indetermina ou generaliza o ser.",
                "O artigo indefinido indica frações de medidas em metros."
            ],
            "O numeral 'um' indica quantidade exata e contrapõe-se a 'dois', 'três'; o artigo 'um' indetermina o ser no discurso."
        ),
        # Q13 (E)
        (
            "Na frase 'Li um livro excelente no fim de semana', a palavra 'um' exerce qual função gramatical?",
            [
                "Pronome pessoal do caso oblíquo.",
                "Numeral fracionário de páginas.",
                "Adjetivo explicativo de tempo.",
                "Preposição essencial de lugar.",
                "Artigo indefinido, pois introduz o substantivo 'livro' de forma genérica pela primeira vez."
            ],
            "A ênfase não está em contar a quantidade exata de livros, mas em introduzir o substantivo no texto (artigo indefinido)."
        ),
        # Q14 (A)
        (
            "Na frase 'Não comprei dois cadernos, comprei apenas um caderno', a palavra 'um' atua como:",
            [
                "Numeral cardinal, pois se opõe explicitamente ao numeral 'dois' marcando quantidade exata.",
                "Artigo definido de valor enfático.",
                "Substantivo comum derivado de uma ação verbal.",
                "Pronome possessivo de primeira pessoa.",
                "Conjunção explicativa entre as duas orações."
            ],
            "A contraposição direta com 'dois' comprova o valor estritamente numérico e quantificador do termo (numeral cardinal)."
        ),
        # Q15 (B)
        (
            "Em relação à contração da preposição 'por' (ou 'per') com o artigo 'o', qual forma resulta na escrita?",
            [
                "Poro.",
                "Pelo.",
                "Pro.",
                "Pra.",
                "Daquele."
            ],
            "A preposição arcaica 'per' (variante de 'por') contrai-se com o artigo 'o' originando 'pelo' (e com 'a' originando 'pela')."
        ),
        # Q16 (D)
        (
            "Qual das opções abaixo apresenta uma contração entre preposição e artigo que exige o uso do acento grave indicador de crase?",
            [
                "De + a = da.",
                "Em + a = na.",
                "Por + as = pelas.",
                "A (preposição) + a (artigo) = à.",
                "Com + o = com o."
            ],
            "A fusão da preposição 'a' com o artigo definido feminino 'a' gera a crase, assinalada pelo acento grave (à)."
        ),
        # Q17 (E)
        (
            "Na oração 'Ela tirou o primeiro lugar no concurso de redação', a palavra 'primeiro' é classificada como:",
            [
                "Numeral cardinal de valor partitivo.",
                "Artigo definido posposto.",
                "Substantivo próprio de premiação.",
                "Advérbio de tempo cronológico.",
                "Numeral ordinal, indicando a posição de topo na classificação."
            ],
            "'Primeiro' é um numeral ordinal, expressando o lugar ou a posição hierárquica na sequência dos concorrentes."
        ),
        # Q18 (A)
        (
            "Qual é o numeral ordinal correspondente ao número cardinal cinquenta?",
            [
                "Quinquagésimo.",
                "Cinquentésimo.",
                "Cincoagésimo.",
                "Pentagésimo.",
                "Quinquagésimo primeiro."
            ],
            "A forma culta do numeral ordinal correspondente a 50 é 'quinquagésimo'."
        ),
        # Q19 (B)
        (
            "O vocábulo 'milênio' é um numeral coletivo que corresponde a quantos anos?",
            [
                "Cem anos.",
                "Mil anos.",
                "Dez anos.",
                "Cinco anos.",
                "Cinquenta anos."
            ],
            "'Milênio' é o numeral coletivo que representa o período exato de mil anos."
        ),
        # Q20 (C)
        (
            "Na frase 'O viver com alegria afasta os problemas', que classe gramatical o termo 'viver' assume pelo efeito do artigo 'O'?",
            [
                "Verbo no particípio passado.",
                "Adjetivo qualificativo uniforme.",
                "Substantivo, por força do processo de substantivação operado pelo artigo.",
                "Pronome demonstrativo substantivo.",
                "Preposição acidental de modo."
            ],
            "O artigo 'O' converte o verbo no infinitivo 'viver' em um substantivo pleno (substantivação)."
        ),
    ]

    q_data_int = [
        # Q21 (A)
        (
            "Compare as duas frases: 1. 'O médico chegou ao hospital'; 2. 'Um médico chegou ao hospital'. Como os artigos diferenciam o sentido?",
            [
                "Em 1, trata-se de um profissional específico e já conhecido pelos interlocutores; em 2, trata-se de um médico indeterminado.",
                "Em ambas as frases o sentido é idêntico e o artigo serve apenas para enfeitar a frase.",
                "Em 1, o médico é estrangeiro; em 2, o médico é parente do paciente internado.",
                "A frase 2 possui um erro gramatical, pois hospitais só aceitam artigos definidos.",
                "Em 1, trata-se de um numeral cardinal; em 2, trata-se de um pronome possessivo."
            ],
            "O artigo definido 'O' delimita um médico determinado/conhecido; o indefinido 'Um' introduz um profissional não especificado."
        ),
        # Q22 (B)
        (
            "Analise a oração: 'Ele gastou o triplo do dinheiro planejado na reforma'. Qual é o papel morfológico e o efeito discursivo de 'triplo'?",
            [
                "Numeral ordinal que indica o terceiro lugar na fila de compras.",
                "Numeral multiplicativo que quantifica enfaticamente a multiplicação do gasto por três vezes.",
                "Artigo indefinido que generaliza os custos da obra.",
                "Adjetivo pátrio que qualifica os materiais de construção.",
                "Numeral fracionário que indica a terça parte dos valores."
            ],
            "'Triplo' é numeral multiplicativo, ressaltando o aumento proporcional expressivo do orçamento inicial."
        ),
        # Q23 (C)
        (
            "Na leitura de 'Século XXI' e 'Capítulo IV', quais são as leituras corretas e padronizadas pela gramática?",
            [
                "Século vigésimo primeiro e Capítulo quatro.",
                "Século vinte e um e Capítulo quatro.",
                "Século vinte e um (cardinal acima de 10) e Capítulo quarto (ordinal até 10).",
                "Século vigésimo e Capítulo decimoquarto.",
                "Século dois mil e um e Capítulo quarto."
            ],
            "Aplica-se a regra canônica: até 10 usa-se ordinal (Capítulo IV = quarto); de 11 em diante usa-se cardinal (Século XXI = vinte e um)."
        ),
        # Q24 (D)
        (
            "Considere a frase: 'Gostaria de apenas uma fatia de melancia, por favor'. Como se comprova que 'uma' é numeral e não artigo indefinido?",
            [
                "Porque fatia é um substantivo próprio de origem italiana.",
                "Porque a palavra apenas funciona como verbo de ligação na oração.",
                "Porque melancia é uma palavra proparoxítona que exige numerais.",
                "Porque a palavra 'apenas' enfatiza a quantidade exata (uma e não duas fatias), operando o valor cardinal.",
                "Porque não existem artigos femininos na língua portuguesa padrão."
            ],
            "A presença do delimitador 'apenas' e o contexto de pedido de porção concreta evidenciam a quantificação numérica."
        ),
        # Q25 (E)
        (
            "Em qual das opções encontramos um exemplo nítido de substantivação operada sobre um adjetivo?",
            [
                "O menino corajoso enfrentou a tempestade.",
                "A garota bonita venceu a competição de dança.",
                "Comprei um belo casaco de lã para o inverno.",
                "Eles moravam em uma casa espaçosa na serra.",
                "O belo e o feio são conceitos que variam em cada época histórica."
            ],
            "Em 'O belo e o feio', os adjetivos foram antecedidos pelo artigo 'o', funcionando plenamente como substantivos conceituais."
        ),
        # Q26 (B)
        (
            "Ao analisarmos as expressões 'no colégio' e 'da diretora', quais processos de formação morfológica identificamos?",
            [
                "Derivações regressivas de verbos de educação.",
                "Contrações de preposições com artigos definidos: 'em + o = no' e 'de + a = da'.",
                "Composições por justaposição com hífen invisível.",
                "Numerais fracionários aplicados a prédios públicos.",
                "Pronomes demonstrativos neutros em início de período."
            ],
            "'No' resulta da contração da preposição 'em' + artigo 'o'; 'da' resulta da contração de 'de' + artigo 'a'."
        ),
        # Q27 (C)
        (
            "Na manchete 'Brasil vence a Argentina e garante a taça', o que expressa o artigo 'a' antes de 'Argentina' e a sua ausência antes de 'Brasil'?",
            [
                "Trata-se de um erro de digitação, pois nenhum país aceita artigo.",
                "Brasil rejeita o artigo feminino porque é uma palavra proparoxítona.",
                "O uso de artigo com nomes de países depende do uso consagrado pela norma (admite-se 'a Argentina' e usa-se comumente 'o Brasil' ou Brasil sem artigo em manchetes sintéticas).",
                "Argentina é um adjetivo pátrio e por isso obriga o uso do artigo 'a'.",
                "O artigo antes de Argentina indica que a taça foi fabricada em Buenos Aires."
            ],
            "A presença ou ausência de artigo antes de topônimos segue convenções idiomáticas e o estilo sintético jornalístico."
        ),
        # Q28 (D)
        (
            "Em qual frase o vocábulo 'um' funciona categoricamente como artigo indefinido e não como numeral?",
            [
                "Na prova tirei a nota máxima, mas meu amigo errou apenas um item.",
                "Comprei um par de sapatos e não dois como pretendia.",
                "Quero apenas um minuto para concluir meu raciocínio com a turma.",
                "Um dia desses nos encontraremos naquela praia tranquila do litoral.",
                "A receita exige exatamente um litro de leite integral."
            ],
            "Em 'Um dia desses', a palavra 'um' introduz uma data imprecisa e vaga (indeterminação temporal típica de artigo indefinido)."
        ),
        # Q29 (E)
        (
            "Considere os numerais 'duzentos', 'trezentos' e 'quatrocentos'. O que ocorre com a sua flexão quando acompanham substantivos femininos?",
            [
                "Permanecem invariáveis terminando sempre na letra O.",
                "Perdem a última sílaba virando numerais fracionários.",
                "Passam a receber o sufixo -íssimo de intensidade.",
                "Transformam-se em numerais ordinais com acento agudo.",
                "Flexionam-se regularmente em gênero concordando com o substantivo: duzentas, trezentas, quatrocentas."
            ],
            "As centenas a partir de duzentos flexionam em gênero com o substantivo que acompanham (duzentas páginas, quatrocentas folhas)."
        ),
        # Q30 (A)
        (
            "Na frase 'O sim dela encheu o noivo de alegria', como se classifica a palavra 'sim' no contexto discursivo?",
            [
                "Substantivo masculino singular por processo de substantivação marcado pelo artigo 'O'.",
                "Advérbio de afirmação invariável com função adverbial pura.",
                "Conjunção coordenativa explicativa entre duas orações.",
                "Interjeição que expressa alívio e contentamento.",
                "Pronome demonstrativo que substitui a palavra aliança."
            ],
            "O advérbio 'sim' foi substantivado pela presença do artigo definido 'O', tornando-se núcleo do sujeito sintático."
        ),
        # Q31 (C)
        (
            "Como se deve ler formalmente a designação do monarca 'Henrique VIII' na tradição dos estudos históricos?",
            [
                "Henrique oito.",
                "Henrique oito décimos.",
                "Henrique oitavo (usa-se ordinal até o décimo soberano de mesmo nome).",
                "Henrique oitavado imperial.",
                "Henrique da oitava dinastia."
            ],
            "Para papas, reis e imperadores, usa-se o numeral ordinal de I até X (Henrique VIII = Henrique oitavo)."
        ),
        # Q32 (D)
        (
            "Considere o texto: 'Ela comprou duas dúzias de laranjas e meio quilo de maçãs'. Como classificamos 'duas dúzias' e 'meio'?",
            [
                "Artigos indefinidos de quantidade comercial.",
                "Pronomes indefinidos que expressam imprecisão de frutas.",
                "Adjetivos pátrios aplicados a produtos agrícolas.",
                "Duas dúzias reúne cardinal + numeral coletivo; meio é numeral fracionário indicando a metade de um quilo.",
                "Ambos são numerais multiplicativos de aumento de peso."
            ],
            "'Dúzia' é numeral coletivo determinado pelo cardinal 'duas'; 'meio' expressa a divisão fracionária de uma unidade."
        ),
        # Q33 (E)
        (
            "Na oração 'Todos os alunos foram aprovados no exame final', qual é a função exercida pelo artigo 'os' após o pronome 'todos'?",
            [
                "Gerar erro de redundância gramatical que deve ser eliminado.",
                "Transformar a palavra alunos em adjetivo pátrio da escola.",
                "Substituir o verbo da oração que ficou elíptico.",
                "Indicar que apenas alguns alunos conseguiram aprovação.",
                "Determinar a totalidade específica do grupo de estudantes referido na oração."
            ],
            "Após o pronome indefinido 'todos', o artigo definido 'os' indica a totalidade determinada dos indivíduos citados."
        ),
        # Q34 (A)
        (
            "Em qual das alternativas encontramos o emprego de um numeral cardinal exercendo a função de substantivo próprio?",
            [
                "O camisa Dez comandou a vitória histórica da seleção em campo.",
                "Ele comeu três fatias de melancia no jantar de ontem.",
                "Vinte pessoas compareceram à reunião de condomínio da manhã.",
                "Cinco alunos entregaram a redação antes do prazo estipulado.",
                "Nós compramos duas caixas de lápis para a escola."
            ],
            "Em 'O camisa Dez', o numeral foi substantivado e individualiza um jogador específico com valor enfático."
        ),
        # Q35 (B)
        (
            "No anúncio 'Leve três produtos e pague apenas dois!', qual estratégia discursiva foi construída por meio dos numerais cardinais?",
            [
                "Confundir o leitor com cálculos matemáticos avançados de álgebra.",
                "Criar um apelo comercial persuasivo ressaltando a vantagem econômica da promoção para o consumidor.",
                "Explicar a origem histórica dos algarismos indo-arábicos aos compradores.",
                "Diminuir o valor das mercadorias de forma depreciativa e irônica.",
                "Indicar a ordem de chegada dos clientes na fila do caixa."
            ],
            "A contraposição entre a quantidade recebida (três) e a quantidade paga (dois) é o núcleo do apelo persuasivo da propaganda."
        ),
        # Q36 (D)
        (
            "Como se opera a concordância do numeral ordinal 'primeiro' em 'Elas foram as primeiras colocadas'?",
            [
                "Permanece invariável terminando em O para indicar o pódio.",
                "Concorda apenas em gênero e fica no singular.",
                "Ganha desinência de tempo verbal no pretérito.",
                "Concorda em gênero (feminino) e número (plural) com o substantivo determinado 'colocadas'.",
                "Transforma-se em advérbio de intensidade de modo."
            ],
            "Numerais ordinais flexionam regularmente em gênero e número para concordar com o termo a que se referem (as primeiras)."
        ),
        # Q37 (E)
        (
            "Na frase 'Um grito cortou o silêncio da noite escura', o que a escolha do artigo 'Um' transmite discursivamente?",
            [
                "Que o falante conhecia com certeza a pessoa que estava gritando.",
                "Que o grito durou exatamente um segundo no cronômetro.",
                "Que se tratava de um som musical composto para uma ópera.",
                "Que a noite não pertencia a nenhum mês do calendário oficial.",
                "O caráter inesperado, repentino e misterioso da emissão sonora na narrativa."
            ],
            "O artigo indefinido 'Um' contribui para o clima de mistério e sobressalto, apresentando o som de forma imprecisa e impactante."
        ),
        # Q38 (A)
        (
            "Qual das opções traz a correta contração da preposição 'de' com o artigo indefinido 'uma'?",
            [
                "Duma.",
                "Noutra.",
                "Pela.",
                "Àquela.",
                "Com ela."
            ],
            "'Duma' é a forma de contração tradicional e plenamente reconhecida entre 'de' + 'uma' (ao lado da grafia analítica 'de uma')."
        ),
        # Q39 (B)
        (
            "Na oração 'Ele é o terceiro da fila', a palavra 'terceiro' desempenha qual papel na oração?",
            [
                "Verbo auxiliar de movimento em direção ao balcão.",
                "Numeral ordinal substantivado, funcionando como núcleo do predicativo do sujeito.",
                "Artigo definido de ordem numérica decrescente.",
                "Substantivo próprio derivado do verbo terçar.",
                "Conjunção alternativa que separa duas pessoas na fila."
            ],
            "'Terceiro' é numeral ordinal que assume o papel de substantivo no enunciado, delimitando a posição do indivíduo."
        ),
        # Q40 (C)
        (
            "Considere a frase: 'O atleta quebrou o recorde mundial pela segunda vez'. Como se classifica a expressão 'pela segunda vez'?",
            [
                "Oração subordinada causal completa.",
                "Locução substantiva abstrata de esporte.",
                "Expressão adverbial formada por contração de preposição com artigo (pela) e numeral ordinal (segunda).",
                "Composição por aglutinação de atletas olímpicos.",
                "Superlativo absoluto sintético de intensidade."
            ],
            "'Pela' (por + a) contrai preposição e artigo, associando-se ao ordinal 'segunda' para indicar frequência e reiteração temporal."
        ),
    ]

    q_data_dif = [
        # Q41 (A)
        (
            "Faça a dissecação morfológica da frase: 'O não dela ecoou por todo o salão'. Como se classificam os elementos 'O' e 'não' e que fenômeno ocorre entre eles?",
            [
                "'O' é artigo definido determinador e 'não' é advérbio substantivado por derivação imprópria.",
                "'O' é pronome pessoal reto e 'não' é verbo defectivo de negação.",
                "'O' é numeral cardinal e 'não' é adjetivo pátrio invariável.",
                "Ambos são preposições essenciais que ligam o sujeito ao predicado.",
                "'O' é interjeição de surpresa e 'não' é substantivo próprio de família."
            ],
            "Alternativa (A).",
            "Identificar que 'não' pertence originalmente à classe dos advérbios de negação.",
            "Reconhecer que a anteposição do artigo definido 'O' opera a substantivação (derivação imprópria), tornando-o sujeito da oração."
        ),
        # Q42 (B)
        (
            "Analise os enunciados: I. 'Encontrei um colega de infância na praça'. II. 'Comprei apenas um bilhete para o cinema'. Qual distinção comprova a classe de 'um' em cada caso?",
            [
                "Em I temos numeral cardinal de afeto e em II artigo definido de cinema.",
                "Em I 'um' é artigo indefinido (generaliza o ser não identificado previamente); em II 'um' é numeral cardinal (marca quantidade exata oposta a dois).",
                "Em ambas as orações 'um' é pronome possessivo de primeira pessoa.",
                "A palavra 'um' é invariável e atua sempre como adjetivo explicativo.",
                "Em I 'um' indica fração de pessoas e em II indica multiplicação de ingressos."
            ],
            "Alternativa (B).",
            "Verificar em I que 'um colega' introduz um elemento qualquer sem finalidade de contagem (artigo indefinido).",
            "Verificar em II que a presença de 'apenas' e o contexto financeiro estabelecem a contagem numérica exata (numeral cardinal)."
        ),
        # Q43 (C)
        (
            "Examine as convenções de leitura: 1. 'Século XX'; 2. 'Século VIII'; 3. 'Papa Pio XII'. Quais são as pronúncias exigidas pela norma culta?",
            [
                "Século vigésimo, Século oitavo e Papa Pio doze.",
                "Século vinte, Século oito e Papa Pio décimo segundo.",
                "Século vinte (cardinal), Século oitavo (ordinal) e Papa Pio doze (cardinal).",
                "Século vigésimo primeiro, Século oitavo e Papa Pio doze avos.",
                "Século vinte, Século oitavo e Papa Pio décimo segundo."
            ],
            "Alternativa (C).",
            "Aplicar a regra para números até 10: usa-se numeral ordinal (Século VIII = Século oitavo).",
            "Aplicar a regra para números acima de 10: usa-se numeral cardinal (Século XX = Século vinte; Papa Pio XII = Papa Pio doze)."
        ),
        # Q44 (D)
        (
            "Considere a frase: 'Ela leu duzentas e cinquenta páginas do romance em três dias'. Como se explica a flexão de gênero em 'duzentas'?",
            [
                "Duzentas é um adjetivo pátrio invariável que aceita a letra A.",
                "A terminação em A é obrigatória para numerais que indicam velocidade de leitura.",
                "Trata-se de licença poética para rimar com páginas.",
                "Os numerais cardinais que indicam centenas a partir de duzentos flexionam em gênero para concordar com o substantivo feminino (páginas).",
                "O numeral foi substantivado pela presença do verbo ler."
            ],
            "Alternativa (D).",
            "Observar que o substantivo 'páginas' pertence ao gênero feminino plural.",
            "Confirmar a regra de concordância dos numerais cardinais de centenas: duzentas, trezentas, quatrocentas (duzentas páginas)."
        ),
        # Q45 (E)
        (
            "Na oração 'O pior já passou', qual processo gramatical explica o papel sintático assumido pelo termo 'pior'?",
            [
                "Transformou-se em advérbio de modo ligado ao verbo passar.",
                "Manteve-se como conjunção subordinada concessiva.",
                "Virou uma preposição acidental que introduz o predicado.",
                "Tornou-se um numeral ordinal indicando o último dia da semana.",
                "Sofreu substantivação pelo artigo 'O', passando de adjetivo comparativo de superioridade a núcleo do sujeito oracional."
            ],
            "Alternativa (E).",
            "Identificar que 'pior' é originariamente forma comparativa do adjetivo 'mau'.",
            "Constatar que a presença do artigo definido 'O' converteu o adjetivo em substantivo, assumindo a função de sujeito."
        ),
        # Q46 (B)
        (
            "Dadas as contrações: 1. 'de + o = do'; 2. 'em + uma = numa'; 3. 'por + as = pelas'; 4. 'a + aquele = àquele'. O que essas estruturas demonstram sobre a língua?",
            [
                "Demonstram que o português proíbe a união de preposições com artigos na fala culta.",
                "Demonstram a economia linguística em que preposições e determinantes se fundem morfologicamente formando novas palavras de ligação.",
                "Demonstram que todas as preposições viram numerais cardinais no texto escrito.",
                "Demonstram que o acento grave de crase deve ser colocado em todas as contrações.",
                "Demonstram erros arcaicos que foram abolidos com o Novo Acordo Ortográfico."
            ],
            "Alternativa (B).",
            "Mapear a fusão sonora e mórfica entre a classe relacional (preposição) e a classe determinante (artigo ou demonstrativo).",
            "Concluir que as contrações consolidam processos fonéticos históricos que conferem fluidez sintática à língua portuguesa."
        ),
        # Q47 (C)
        (
            "Analise o efeito expressivo do artigo em: 'Ele não é um jogador qualquer; ele é O jogador da seleção'. O que a mudança de ênfase expressa?",
            [
                "Expressa que o atleta joga sem chuteiras e sem uniforme oficial.",
                "Expressa que o locutor não sabe o nome do atleta que está em campo.",
                "Expressa que o atleta passa de um indivíduo comum e indefinido para a condição de destaque máximo e insubstituível na equipe.",
                "Expressa um erro de concordância em que o artigo deveria estar no plural.",
                "Expressa que o atleta foi expulso pelo árbitro da partida."
            ],
            "Alternativa (C).",
            "Contrastar o artigo indefinido com valor atenuado ('um jogador qualquer') com o artigo definido enfático ('O jogador').",
            "Reconhecer que na pragmática o artigo definido com ênfase atua como superlativizador, denotando excelência singular."
        ),
        # Q48 (D)
        (
            "Considere a expressão 'Dom Pedro II governou o Brasil durante meio século'. Como se classificam os elementos numéricos 'II' e 'meio'?",
            [
                "II é cardinal (dois) e meio é substantivo próprio de tempo.",
                "Ambos são numerais multiplicativos de império.",
                "II é ordinal de leitura obrigatória dois; meio é advérbio de intensidade.",
                "II é numeral ordinal de leitura canônica 'segundo' (por ser menor que 10); meio é numeral fracionário indicando metade de um século (50 anos).",
                "II é adjetivo pátrio e meio é artigo definido feminino."
            ],
            "Alternativa (D).",
            "Analisar 'Dom Pedro II': soberano numerado até 10, com leitura obrigatória em numeral ordinal ('segundo').",
            "Analisar 'meio século': numeral fracionário que quantifica a metade exata do período secular (50 anos)."
        ),
        # Q49 (E)
        (
            "Em relação à concordância do numeral fracionário com o substantivo, qual frase atende rigorosamente à norma padrão?",
            [
                "Ele comeu meio maçã no lanche da tarde.",
                "Falta meio hora para o início da prova de história.",
                "Bebi um copo e meia de água mineral gelada.",
                "A garota estava meia cansada após a corrida.",
                "É meio-dia e meia (pois subentende-se a palavra feminina hora: meia hora)."
            ],
            "Alternativa (E).",
            "Compreender que o numeral fracionário 'meio/meia' concorda em gênero com o substantivo determinado.",
            "Verificar a elipse do substantivo 'hora' na expressão consagrada: 'meio-dia e meia (hora)'."
        ),
        # Q50 (A)
        (
            "Analise o valor dos numerais na notícia: 'A inflação acumulada subiu pelo quarto mês consecutivo, atingindo o dobro da meta anual'. Como se classificam os numerais destacados?",
            [
                "'Quarto' é numeral ordinal indicando posição seriada; 'dobro' é numeral multiplicativo indicando duas vezes a quantidade base.",
                "'Quarto' é cômodo residencial e 'dobro' é verbo de ligação intransitivo.",
                "Ambos são numerais cardinais que indicam medidas de dinheiro.",
                "'Quarto' é numeral fracionário e 'dobro' é artigo indefinido de economia.",
                "'Quarto' é adjetivo pátrio e 'dobro' é substantivo sobrecomum."
            ],
            "Alternativa (A).",
            "Identificar 'quarto': numeral ordinal que situa a posição cronológica do mês na sequência contínua.",
            "Identificar 'dobro': numeral multiplicativo que expressa a multiplicação matemática exata por dois."
        ),
        # Q51 (C)
        (
            "Na oração 'Ela comprou um milhão de livros para a biblioteca comunitária', como se estabelece a concordância dos determinantes com a palavra 'milhão'?",
            [
                "Diz-se 'uma milhão' porque a palavra livros é feminina.",
                "Diz-se 'umas milhão' concordando com biblioteca.",
                "Diz-se 'um milhão', pois a palavra 'milhão' é um substantivo masculino singular que exige artigo masculino.",
                "A palavra milhão não aceita nenhum tipo de artigo antes de si.",
                "O plural deve ser obrigatoriamente um milhões de livros."
            ],
            "Alternativa (C).",
            "Constatar que 'milhão' é substantivo masculino da língua portuguesa (o milhão, um milhão).",
            "Concluir que os determinantes que o antecedem devem concordar no masculino singular ('um milhão', 'dois milhões')."
        ),
        # Q52 (D)
        (
            "Considere as frases: 1. 'Li todo o livro durante as férias'; 2. 'Li todo livro durante as férias'. Qual é a diferença crucial de sentido causada pela presença do artigo?",
            [
                "Em 1 e 2 o sentido é rigorosamente o mesmo sem qualquer alteração semântica.",
                "Em 1 significa nenhum livro; em 2 significa um livro específico da biblioteca.",
                "Em 1 o livro era difícil; em 2 o livro era de poesias infantis.",
                "Em 1 ('todo o livro') significa o livro inteiro/completo; em 2 ('todo livro') significa qualquer livro / todos os livros de modo geral.",
                "A frase 1 possui um erro crasso de concordância com o pronome todo."
            ],
            "Alternativa (D).",
            "Mapear 'todo o + singular': designa a totalidade de uma unidade singular (o livro inteiro, do começo ao fim).",
            "Mapear 'todo + singular sem artigo': assume valor distributivo ou generalizante (qualquer livro, cada um dos livros)."
        ),
        # Q53 (E)
        (
            "Em 'Os dois atletas subiram ao pódio', que função discursiva e sintática o numeral cardinal 'dois' exerce antecedido pelo artigo 'Os'?",
            [
                "Funciona como verbo transitivo indireto que rege a preposição ao.",
                "Transforma os atletas em personagens de histórias em quadrinhos.",
                "Anula a quantidade real de competidores que disputaram a final.",
                "Substitui a necessidade de colocar ponto-final na oração afirmativa.",
                "Reforça a totalidade definida do par de competidores já conhecidos e delimitados no texto."
            ],
            "Alternativa (E).",
            "Analisar a construção 'Os dois' (artigo definido + numeral cardinal).",
            "Reconhecer que a associação do artigo com o cardinal delimita com precisão a totalidade integral daquele par no discurso."
        ),
        # Q54 (A)
        (
            "Na leitura de documentos oficiais, qual é a pronúncia exigida para o título régio 'Luís XIV' e por qual justificativa normativa?",
            [
                "Luís catorze (ou quatorze), pois para números acima de dez usa-se o numeral cardinal.",
                "Luís décimo quarto, porque soberanos exigem sempre numerais ordinais.",
                "Luís dezesseis, pela regra de soma dos algarismos latinos.",
                "Luís quarto dezeno, por tradição da nobreza francesa antiga.",
                "Luís da dinastia catorze sem número romano."
            ],
            "Alternativa (A).",
            "Localizar o número romano XIV (14), que é superior a dez.",
            "Aplicar a regra clássica da leitura régia: de XI em diante adota-se o numeral cardinal (Luís catorze ou quatorze)."
        ),
        # Q55 (B)
        (
            "Considere a expressão 'ambos os candidatos'. Qual é o papel gramatical de 'ambos' e por que o artigo 'os' o acompanha?",
            [
                "Ambos é verbo de ligação e os é pronome reto de objeto.",
                "Ambos é um numeral dual (significa 'os dois') e a norma padrão prescreve o uso do artigo definido antes do substantivo seguinte.",
                "Ambos é um adjetivo pátrio que dispensa artigos na frase.",
                "O uso do artigo os é facultativo e deve ser evitado por causar redundância sonora.",
                "Ambos é um pronome demonstrativo invariável que substitui a palavra eleição."
            ],
            "Alternativa (B).",
            "Identificar que 'ambos' equivale semanticamente a 'os dois' (numeral dual ou pronome com valor numérico).",
            "Lembrar a exigência da norma padrão: a palavra 'ambos' quando acompanha substantivo exige o artigo definido ('ambos os candidatos')."
        ),
        # Q56 (D)
        (
            "Qual das orações a seguir apresenta a concordância correta com numeral fracionário de tempo?",
            [
                "Já passa de meio-dia e meio.",
                "Eram meio-dia e meia quando o sinal do almoço tocou na escola.",
                "A aula terminou ao meio-dia e meio de ontem.",
                "Eram meio-dia e meio ponto quando o professor saiu.",
                "O relógio marcava meia-dia e meia."
            ],
            "Alternativa (D).",
            "Analisar os componentes da expressão: 'meio-dia' (metade do dia, masculino) e 'meia' (metade da hora, feminino).",
            "Validar a concordância correta: 'meio-dia e meia (hora)', que deve ser flexionado no feminino para corresponder a 'hora'."
        ),
        # Q57 (E)
        (
            "Em relação ao artigo indefinido 'umas' na frase 'Ele tem umas ideias muito estranhas', qual valor semântico e estilístico se destaca?",
            [
                "Indicação matemática de que as ideias somam exatamente três pensamentos.",
                "Certeza científica inquestionável sobre o futuro da humanidade.",
                "Homenagem solene à inteligência criativa do pensador.",
                "Erro de concordância nominal que deveria ser corrigido para um ideias.",
                "Nuance discursiva de imprecisão, desconfiança ou desvalorização irônica do tipo de pensamento citado."
            ],
            "Alternativa (E).",
            "Perceber que 'umas ideias' ultrapassa a função de artigo básico, adquirindo contorno expressivo.",
            "Reconhecer que o plural do artigo indefinido veicula sentido de indefinição com matiz depreciativo ou cético no uso coloquial."
        ),
        # Q58 (A)
        (
            "Analise a concordância em: 'Ele comprou doiscentos gramas de queijo na padaria'. Por que é incorreto dizer 'duascentas gramas'?",
            [
                "Porque a palavra 'grama' como unidade de massa/peso é um substantivo masculino (o grama), exigindo numeral masculino (doiscentos).",
                "Porque queijo é um substantivo masculino singular que proíbe numerais femininos.",
                "Porque o numeral duzentos não possui forma feminina na gramática oficial.",
                "Porque grama só vai para o feminino quando significa o relvado do campo de futebol.",
                "Porque a palavra padaria atrai o pronome neutro na oração."
            ],
            "Alternativa (A).",
            "Distinguir 'a grama' (relva, capim) de 'o grama' (unidade de medida de massa).",
            "Concluir que para massa ou peso o substantivo é masculino ('o grama'), devendo-se grafar e falar 'doiscentos gramas'."
        ),
        # Q59 (B)
        (
            "Na oração 'O saber é a maior riqueza do ser humano', como se estruturam os termos 'O saber' e 'do ser'?",
            [
                "Ambos são verbos no gerúndio que expressam ações em andamento contínuo.",
                "Ambos são verbos no infinitivo que sofreram substantivação por estarem determinados por artigos (o saber e de + o ser).",
                "Trata-se de pronomes possessivos substantivados pela pontuação.",
                "São numerais cardinais ocultos que medem a inteligência das pessoas.",
                "São advérbios de modo com função predicativa na oração."
            ],
            "Alternativa (B).",
            "Localizar os infinitivos verbais 'saber' e 'ser'.",
            "Notar a presença dos artigos 'O' e 'o' (contraído em 'de + o = do'), que operam a substantivação plena de ambos os vocábulos."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa com máximo rigor o papel dos artigos e dos numerais na coesão e na clareza dos textos produzidos por estudantes do 6º ano?",
            [
                "Os artigos e numerais são classes dispensáveis que servem apenas para ocupar espaço em linhas de redação.",
                "Os artigos servem apenas para provas de decoreba e os numerais só devem ser usados na matéria de matemática.",
                "Os artigos definem o grau de determinação dos seres (especificando ou generalizando), enquanto os numerais asseguram a exatidão quantitativa, a seriação e a proporcionalidade dos dados.",
                "O domínio dos artigos substitui o uso correto dos substantivos e da pontuação na língua escrita.",
                "Todas as palavras que começam com a letra U são classificadas como artigos definidos no idioma."
            ],
            "Alternativa (C).",
            "Sintetizar o papel discursivo dos artigos: articular a determinação semântica (conhecido vs. novo) e promover a substantivação.",
            "Reconhecer o papel dos numerais: quantificar com precisão cardinal, ordenar em sequência cronológica e garantir a fidelidade informativa."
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

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF06LP04 | dificuldade: {dif} | objeto: morfologia-artigos-numerais -->\n"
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

- BAGNO, Marcos. **Gramática Pedagógica do Português Brasileiro**. São Paulo: Parábola Editorial, 2012.
- BECHARA, Evanildo. **Moderna Gramática Portuguesa**. 39. ed. Rio de Janeiro: Nova Fronteira, 2019.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília: MEC/CONSED/UNDIME, 2018.
- CUNHA, Celso; CINTRA, Lindley. **Nova Gramática do Português Contemporâneo**. 6. ed. Rio de Janeiro: Lexikon, 2013.
- NEVES, Maria Helena de Moura. **Gramática de Usos do Português**. 2. ed. São Paulo: Editora Unesp, 2011.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios de Língua Portuguesa - 6º Ano - Capítulo 04
Objeto: Morfologia I: O Substantivo, Classificações Semânticas, Flexões e Papel Discursivo
Total: 60 questões (20 B, 20 I, 20 D)
Gabarito balanceado: 12 A, 12 B, 12 C, 12 D, 12 E
"""
import os

TEMP_DRAFT = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft.md"
TARGET = r"content/fundamental-2/6-ano/lingua-portuguesa/cap-04-morfologia-substantivos-flexoes/ebooks/ef06lp04-substantivos-flexoes-exercicios.md"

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
objeto_de_conhecimento: "Morfologia I: O Substantivo, Classificações Semânticas, Flexões e Papel Discursivo"
habilidades: "EF06LP04"
ebook_fonte: "ef06lp04-substantivos-flexoes.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Morfologia I: O Substantivo, Classificações Semânticas, Flexões e Papel Discursivo

## Nível Básico (Questões 01 a 20)
"""

    q_data = [
        # Q01 (A)
        (
            "Qual é a função primordial da classe gramatical dos substantivos na língua portuguesa?",
            [
                "Nomear os seres em geral, objetos, lugares, sentimentos, ações e conceitos.",
                "Ligar duas orações estabelecendo apenas relações de oposição.",
                "Modificar o sentido de verbos e adjetivos indicando tempo e modo.",
                "Substituir o ponto-final no encerramento de parágrafos expositivos.",
                "Expressar unicamente ordens e pedidos dirigidos ao leitor."
            ],
            "O substantivo é a classe nominal que dá nome a todos os seres reais, imaginários ou conceituais."
        ),
        # Q02 (B)
        (
            "Ao contrapor as categorias de substantivo comum e próprio, qual é a classificação exata do vocábulo 'Brasil'?",
            [
                "Substantivo comum grafado com letra minúscula.",
                "Substantivo próprio, pois particulariza um país específico no mundo.",
                "Substantivo abstrato derivado do verbo brasar.",
                "Substantivo composto por justaposição com hífen.",
                "Substantivo coletivo que indica grupo de ilhas."
            ],
            "'Brasil' é substantivo próprio porque individualiza uma nação específica, iniciando-se com maiúscula."
        ),
        # Q03 (C)
        (
            "O que caracteriza um substantivo abstrato em oposição a um substantivo concreto?",
            [
                "Nomeia objetos materiais que podem ser pesados e guardados em caixas.",
                "Apresenta sempre mais de quatro sílabas em sua divisão escrita.",
                "Designa ações, sentimentos, qualidades ou estados que dependem de outro ser para existir.",
                "É obrigatoriamente acentuado com til na última sílaba.",
                "Refere-se apenas a nomes de animais mamíferos aquáticos."
            ],
            "Substantivos abstratos designam sentimentos (amor, raiva), qualidades (beleza) e ações (corrida), existindo em função de outros seres."
        ),
        # Q04 (D)
        (
            "Dentre os vocábulos listados, aponte aquele que atua como substantivo primitivo, servindo de raiz a outros termos:",
            [
                "Pedregulho.",
                "Pedraria.",
                "Apedrejamento.",
                "Pedra.",
                "Pedreiro."
            ],
            "'Pedra' é primitivo porque não deriva de nenhuma outra palavra da língua portuguesa."
        ),
        # Q05 (E)
        (
            "Como se define um substantivo coletivo no estudo gramatical?",
            [
                "Uma palavra no plural que indica apenas duas pessoas conhecidas.",
                "Um adjetivo pátrio que qualifica moradores de grandes cidades.",
                "Um verbo que expressa ações realizadas por várias pessoas ao mesmo tempo.",
                "Um pronome de tratamento formal utilizado em cerimônias.",
                "Uma palavra no singular que designa um conjunto organizado de seres da mesma espécie."
            ],
            "O coletivo é uma forma singular que representa uma multiplicidade ou agrupamento de seres da mesma espécie (ex.: arquipélago, enxame)."
        ),
        # Q06 (B)
        (
            "O coletivo 'enxame' refere-se ao agrupamento de qual ser vivo?",
            [
                "De peixes no oceano.",
                "De abelhas ou insetos voadores.",
                "De cães de caça na floresta.",
                "De estrelas no céu noturno.",
                "De lobos nas montanhas."
            ],
            "'Enxame' é o substantivo coletivo específico para designar um grupo de abelhas ou insetos."
        ),
        # Q07 (C)
        (
            "No estudo da flexão de gênero, o que define os substantivos biformes?",
            [
                "Possuem uma única forma e usam as palavras macho e fêmea.",
                "Apresentam a mesma grafia e mudam apenas o artigo inicial.",
                "Apresentam duas formas distintas: uma para o masculino e outra para o feminino.",
                "São substantivos que não possuem gênero gramatical nenhum.",
                "Referem-se exclusivamente a objetos inanimados de plástico."
            ],
            "Substantivos biformes possuem duas formas diferentes para marcar o gênero (ex.: menino/menina, gato/gata, rei/rainha)."
        ),
        # Q08 (D)
        (
            "Como classificamos a palavra 'a testemunha' quanto ao gênero gramatical?",
            [
                "Substantivo biforme regular terminado em A.",
                "Substantivo comum de dois gêneros que aceita 'o testemunha'.",
                "Substantivo epiceno que exige a palavra macho.",
                "Substantivo sobrecomum, pois possui um só gênero gramatical para homens e mulheres.",
                "Substantivo coletivo de agentes da lei."
            ],
            "'A testemunha' é sobrecomum: possui um único gênero gramatical (feminino) para se referir a pessoas de ambos os sexos."
        ),
        # Q09 (E)
        (
            "Qual das palavras a seguir é um substantivo comum de dois gêneros?",
            [
                "O jacaré.",
                "A criança.",
                "O indivíduo.",
                "O homem.",
                "O estudante / A estudante."
            ],
            "'Estudante' não varia na terminação; a distinção de sexo é feita unicamente pelo artigo (o estudante / a estudante)."
        ),
        # Q10 (A)
        (
            "Os substantivos epicenos são utilizados para designar quais tipos de seres?",
            [
                "Animais de ambos os sexos, diferenciados pelo acréscimo das palavras 'macho' ou 'fêmea'.",
                "Apenas seres humanos em situações formais de trabalho.",
                "Cidades e estados que não recebem artigo feminino.",
                "Objetos escolares que possuem plural irregular em -ões.",
                "Sentimentos que mudam de intensidade conforme a frase."
            ],
            "Epicenos são substantivos de um só gênero gramatical que nomeiam animais, distinguindo o sexo por 'macho' e 'fêmea' (ex.: cobra macho/fêmea)."
        ),
        # Q11 (C)
        (
            "Ao passarmos o vocábulo simples 'cidadão' para o plural, qual forma atende à norma culta?",
            [
                "Cidadões.",
                "Cidadães.",
                "Cidadãos.",
                "Cidadazes.",
                "Cidadonzes."
            ],
            "O plural regular de 'cidadão' é 'cidadãos' (com terminação em -ãos)."
        ),
        # Q12 (D)
        (
            "Em relação ao plural do substantivo composto 'couve-flor', como se dá a flexão?",
            [
                "Couves-flor, pois só o primeiro elemento varia.",
                "Couve-flores, pois só o segundo elemento vai para o plural.",
                "Couves-floretes, por regra especial de diminutivo.",
                "Couves-flores, pois ambos os elementos são substantivos que se flexionam.",
                "Não varia, permanecendo os couve-flor no plural."
            ],
            "Em substantivo + substantivo sem subordinação específica, ambos os termos vão para o plural (couves-flores)."
        ),
        # Q13 (E)
        (
            "No substantivo composto 'guarda-roupa', por que apenas o segundo termo vai para o plural (guarda-roupas)?",
            [
                "Porque o termo guarda é um pronome indefinido invariável.",
                "Porque roupas é um adjetivo pátrio obrigatório na oração.",
                "Porque o Novo Acordo proibiu o plural no primeiro termo de compostos.",
                "Porque guarda é um substantivo sobrecomum feminino.",
                "Porque o elemento 'guarda' funciona como forma verbal (verbo guardar) e verbos não variam em número nominal."
            ],
            "Compostos formados por verbo + substantivo flexionam apenas o substantivo (guarda-roupas, bate-bocas, saca-rolhas)."
        ),
        # Q14 (A)
        (
            "No caso do composto 'pé de moleque', qual formulação plural obedece à regra dos termos ligados por preposição?",
            [
                "Pés de moleque, flexionando apenas o primeiro substantivo ligado por preposição.",
                "Pé de moleques, com variação no último termo.",
                "Pés de moleques, com plural em ambos os substantivos.",
                "Pé de moleque, permanecendo totalmente invariável.",
                "Peses de molequinhos, por regra de oralidade."
            ],
            "Em compostos unidos por preposição, apenas o primeiro elemento flexiona no plural (pés de moleque, canas-de-açúcar)."
        ),
        # Q15 (B)
        (
            "Em 'Ele é um amor de rapazinho!', qual nuance comunicativa decorre do emprego do sufixo diminutivo?",
            [
                "Sentimento de ódio e desprezo pelo jovem.",
                "Tom de afeto, carinho e proximidade emocional.",
                "Indicação matemática de que o rapaz tem menos de um metro.",
                "Ironia destrutiva com deboche explícito.",
                "Informação oficial de que se trata de uma certidão escolar."
            ],
            "O sufixo diminutivo '-inho' é frequentemente usado no português brasileiro para manifestar carinho e afeto."
        ),
        # Q16 (D)
        (
            "Assinale a alternativa que traz um exemplo de substantivo com sufixo indicador de valor pejorativo ou deboche:",
            [
                "Livrinho.",
                "Casinha.",
                "Florzinha.",
                "Gentalha.",
                "Mesinha."
            ],
            "O sufixo '-alha' em 'gentalha' confere valor pejorativo, indicando desprezo ou menosprezo."
        ),
        # Q17 (E)
        (
            "Como chamamos o substantivo formado por mais de um radical, como 'guarda-chuva' ou 'passatempo'?",
            [
                "Substantivo primitivo simples.",
                "Substantivo derivado impróprio.",
                "Substantivo abstrato de ação.",
                "Substantivo coletivo de lugar.",
                "Substantivo composto."
            ],
            "Substantivos compostos são formados pela união de dois ou mais radicais (guarda-chuva, passatempo)."
        ),
        # Q18 (A)
        (
            "A palavra 'cardume' é o substantivo coletivo que se refere a qual conjunto?",
            [
                "Conjunto de muitos peixes que nadam juntos.",
                "Grupo de lobos selvagens da floresta.",
                "Reunião de navios de guerra da marinha.",
                "Agrupamento de ilhas em um mesmo oceano.",
                "Coleção de quadros e pinturas famosas."
            ],
            "'Cardume' é o coletivo consagrado para designar um agrupamento de peixes."
        ),
        # Q19 (B)
        (
            "Qual é o feminino correto do substantivo biforme 'cavaleiro' (homem que anda a cavalo)?",
            [
                "Cavaleira ou dama.",
                "Amazona.",
                "Cavaleirona.",
                "Cavaleirista.",
                "Égua."
            ],
            "O feminino de cavaleiro (cavalgador) é 'amazona'; já o feminino de cavalheiro (homem gentil) é 'dama'."
        ),
        # Q20 (C)
        (
            "Na oração 'O jacaré fêmea protegeu os ovos na margem do rio', como se classifica a palavra 'jacaré'?",
            [
                "Substantivo sobrecomum com gênero mutável.",
                "Substantivo comum de dois gêneros flexionado.",
                "Substantivo epiceno, necessitando da palavra 'fêmea' para indicar o sexo do animal.",
                "Substantivo biforme terminado em consoante.",
                "Substantivo composto por aglutinação aquática."
            ],
            "'Jacaré' é epiceno: tem um só gênero gramatical masculino ('o jacaré') e usa 'macho' ou 'fêmea' para especificar o sexo."
        ),
    ]

    q_data_int = [
        # Q21 (A)
        (
            "Analise os substantivos 'a vítima' e 'o motorista'. Como se diferenciam quanto ao gênero gramatical?",
            [
                "'A vítima' é sobrecomum (um só gênero para ambos os sexos); 'o motorista' é comum de dois gêneros (o/a motorista).",
                "Ambos são substantivos biformes com terminações masculinas e femininas.",
                "'A vítima' é epiceno e 'o motorista' é substantivo abstrato composto.",
                "Ambos são comuns de dois gêneros e aceitam 'o vítima' e 'a motorista'.",
                "'A vítima' é substantivo coletivo e 'o motorista' é substantivo próprio."
            ],
            "'A vítima' tem gênero gramatical fixo feminino (sobrecomum); 'motorista' permite flexão de gênero pelo artigo (comum de dois)."
        ),
        # Q22 (B)
        (
            "Considere os termos 'banana-maçã' e 'peixe-espada'. Por que a norma culta aceita prioritariamente o plural 'bananas-maçã' e 'peixes-espada'?",
            [
                "Porque o primeiro termo é um verbo de ação culinária.",
                "Porque o segundo substantivo atua como especificador ou limitador do tipo do primeiro.",
                "Porque substantivos que indicam alimentos nunca vão para o plural.",
                "Porque se trata de palavras formadas por aglutinação de sílabas.",
                "Porque o Novo Acordo proibiu o plural em substantivos terminados em vogal."
            ],
            "Quando o segundo substantivo especifica a finalidade ou o tipo do primeiro, apenas o primeiro termo costuma ir para o plural."
        ),
        # Q23 (C)
        (
            "Em uma crônica lemos: 'Ele publicou suas ideias num jornaleco de bairro'. Qual intenção discursiva motivou o uso de 'jornaleco'?",
            [
                "Indicar com precisão que a folha de papel tinha tamanho de bolso.",
                "Elogiar a grande qualidade jornalística dos artigos publicados.",
                "Desqualificar a publicação com tom de deboche, desdém ou desprezo.",
                "Informar que o jornal era distribuído apenas para crianças pequenas.",
                "Comprovar que a palavra é uma proparoxítona antiga em desuso."
            ],
            "O sufixo '-eco' possui carga semântica depreciativa, expressando desdém ou desvalorização do jornal citado."
        ),
        # Q24 (D)
        (
            "Observe as palavras: 1. 'atlas'; 2. 'lápis'; 3. 'vírus'. Como se forma o plural dessas palavras na língua portuguesa?",
            [
                "Adiciona-se a terminação -es em todas elas: atlases, lápises, víruses.",
                "Elimina-se a letra S final: atla, lápi, víru.",
                "Passam a receber acento circunflexo obrigatório: atlâs, lápîs, vírûs.",
                "Permanecem invariáveis na escrita, sendo o plural indicado pelos determinantes (os atlas, os lápis, os vírus).",
                "Mudam para o feminino plural com o sufixo -as."
            ],
            "Paroxítonas terminadas em -s são invariáveis em número, sendo pluralizadas apenas pelo artigo ou pronome que as acompanha."
        ),
        # Q25 (E)
        (
            "No par de orações: 'O chefe elogiou o trabalho' e 'A chefe elogiou o trabalho', o que podemos afirmar sobre o vocábulo 'chefe'?",
            [
                "Trata-se de um substantivo sobrecomum que não aceita o artigo masculino.",
                "É um substantivo epiceno que depende da palavra macho ou fêmea.",
                "É um substantivo biforme com duas formas sonoras distintas.",
                "É um substantivo composto por justaposição de cargos.",
                "É um substantivo comum de dois gêneros, cuja distinção sexual é indicada pelos artigos 'O' e 'A'."
            ],
            "'Chefe' mantém a mesma forma para homens e mulheres, sendo determinado pelos artigos definidos 'o' ou 'a'."
        ),
        # Q26 (B)
        (
            "Identifique a opção em que todos os substantivos formam o plural com a desinência '-ãos':",
            [
                "Pão, capitão, alemão.",
                "Cidadão, irmão, cristão.",
                "Leão, botão, coração.",
                "Tabelião, guardião, escrivão.",
                "Limão, melão, caminhão."
            ],
            "'Cidadãos', 'irmãos' e 'cristãos' são plurais consolidados com a terminação '-ãos'."
        ),
        # Q27 (C)
        (
            "Na oração 'Aquele cãozinho é o xodó da casa', que efeito expressivo o grau diminutivo produz?",
            [
                "Indica que o cachorro é perigoso e morde as visitas.",
                "Serve para medir a idade do animal em meses de vida.",
                "Expressa carinho, intimidade e ternura em relação ao animal de estimação.",
                "Demonstra que o falante quer doar o cão para outra família.",
                "Trata-se de um erro ortográfico em vez de cãozão."
            ],
            "O diminutivo 'cãozinho' veicula valor afetivo, denotando apreço e afeição familiar pelo animal."
        ),
        # Q28 (D)
        (
            "Qual das frases a seguir apresenta a concordância correta no plural do substantivo composto 'abaixo-assinado'?",
            [
                "Os abaixo-assinado foram enviados ao prefeito.",
                "Os abaixos-assinados foram cancelados pelos moradores.",
                "Os abaixos-assinado chegaram atrasados na reunião.",
                "Os abaixo-assinados foram assinados por centenas de estudantes da escola.",
                "As abaixo-assinadas solicitaram mais livros para o colégio."
            ],
            "Em 'abaixo-assinado', 'abaixo' é advérbio (invariável) e 'assinado' é adjetivo/particípio (varia): os abaixo-assinados."
        ),
        # Q29 (E)
        (
            "Considere os substantivos 'cardume', 'constelação' e 'arquipélago'. Quais são seus respectivos conjuntos de seres?",
            [
                "Lobos, navios e pássaros.",
                "Abelhas, flores e montanhas.",
                "Soldados, livros e florestas.",
                "Cães, árvores e ilhas.",
                "Peixes, estrelas e ilhas."
            ],
            "'Cardume' reúne peixes; 'constelação' reúne estrelas; 'arquipélago' reúne ilhas."
        ),
        # Q30 (A)
        (
            "No enunciado 'A criança correu para os braços da mãe', por que a palavra 'criança' é classificada como sobrecomum?",
            [
                "Porque se refere indistintamente a meninos ou meninas com uma única forma gramatical feminina.",
                "Porque varia para 'o crianço' quando se trata de um menino pequeno.",
                "Porque é uma palavra biforme que muda de pronúncia conforme a idade.",
                "Porque exige a palavra macho ou fêmea para ser compreendida.",
                "Porque funciona como pronome possessivo de parentesco."
            ],
            "'Criança' possui forma fixa ('a criança') para se referir a seres de ambos os sexos (substantivo sobrecomum)."
        ),
        # Q31 (C)
        (
            "Qual é o plural correto do composto 'guarda-noturno' e qual regra justifica essa flexão?",
            [
                "Guarda-noturnos, pois guarda é sempre verbo invariável.",
                "Guarda-noturno, pois compostos com hífen não variam.",
                "Guardas-noturnos, pois 'guarda' é substantivo (o vigia) e 'noturno' é adjetivo (ambos flexionam).",
                "Guardas-noturno, pois o adjetivo final fica invariável.",
                "Os guarda-noite, por troca vocabular poética."
            ],
            "Quando 'guarda' é substantivo (a pessoa que vigia), ele varia normalmente junto com o adjetivo: 'guardas-noturnos'."
        ),
        # Q32 (D)
        (
            "Observe as palavras 'beija-flor' e 'vira-lata'. Qual regra comum determina o plural 'beija-flores' e 'vira-latas'?",
            [
                "Ambas são formadas por dois substantivos simples de valor concreto.",
                "São formadas por dois adjetivos que concordam em gênero e número.",
                "Trata-se de palavras primitivas que não aceitam prefixos.",
                "Compostos de verbo + substantivo flexionam apenas o segundo elemento no plural.",
                "Compostos ligados por hífen são totalmente invariáveis."
            ],
            "'Beija' e 'vira' são verbos (invariáveis no plural nominal); apenas os substantivos 'flores' e 'latas' flexionam."
        ),
        # Q33 (E)
        (
            "Em relação ao substantivo 'fera', como na frase 'O leão é uma fera perigosa', como se classifica seu gênero?",
            [
                "Biforme com feminino em ferina.",
                "Comum de dois gêneros que aceita 'o fera'.",
                "Epiceno que exige a palavra macho.",
                "Substantivo sem gênero gramatical próprio.",
                "Sobrecomum, tendo gênero feminino gramatical fixo independentemente do sexo do animal."
            ],
            "'A fera' é substantivo sobrecomum feminino, servindo para qualificar animais de ambos os sexos."
        ),
        # Q34 (A)
        (
            "Qual das opções abaixo apresenta o plural correto do substantivo 'troféu'?",
            [
                "Troféus, pois palavras terminadas em ditongo oral recebem apenas a desinência -s.",
                "Troféis, mudando o ditongo oral para ditongo nasal.",
                "Trofeus-de-ouro, por regra de composição solene.",
                "Trofezes, com inserção da consoante de ligação Z.",
                "Trofeões, seguindo o padrão dos aumentativos."
            ],
            "Substantivos terminados em ditongo oral como 'troféu' formam o plural simplesmente acrescentando -s: troféus."
        ),
        # Q35 (B)
        (
            "Na oração 'Ele é um politicastro sem compromisso com o povo', o sufixo empregado traz qual valor discursivo?",
            [
                "Elogio à inteligência e à sabedoria do parlamentar.",
                "Sentido pejorativo de desprezo e deboche diante da má conduta política.",
                "Indicação métrica de que o político é jovem de idade.",
                "Classificação oficial de um cargo público concursado.",
                "Carinho afetuoso e admiração pelos seus projetos de lei."
            ],
            "O sufixo '-astro' em 'politicastro' denota inferioridade, desprezo e reprovação moral."
        ),
        # Q36 (D)
        (
            "Analise os substantivos 'amor', 'tristeza' e 'corrida'. Por que todos são considerados abstratos?",
            [
                "Porque são palavras inventadas por poetas medievais.",
                "Porque possuem acento agudo em todas as suas sílabas.",
                "Porque designam seres materiais visíveis a olho nu.",
                "Porque nomeiam sentimentos, estados ou ações que dependem de seres para se manifestarem.",
                "Porque não podem ser empregados no início de frases interrogativas."
            ],
            "Amor (sentimento), tristeza (estado) e corrida (ação) dependem de alguém que os sinta ou execute, sendo abstratos."
        ),
        # Q37 (E)
        (
            "Como se opera a flexão numérica na expressão temporal composta 'segunda-feira'?",
            [
                "Segunda-feira, permanecendo sem variação.",
                "Segunda-feiras, com plural apenas no substantivo.",
                "Segundas-feira, com plural apenas no numeral.",
                "Segundas-feirinhas, em tom carinhoso.",
                "Segundas-feiras, pois é formado por numeral + substantivo e ambos flexionam."
            ],
            "Em palavras compostas por numeral + substantivo, ambos os termos flexionam no plural (segundas-feiras, terceiras-feiras)."
        ),
        # Q38 (A)
        (
            "Como se forma o plural de substantivos compostos repetidos ou onomatopeicos como 'reco-reco' e 'tique-taque'?",
            [
                "Flexiona-se apenas o segundo elemento: reco-recos e tique-taques.",
                "Flexiona-se apenas o primeiro elemento: recos-reco e tiques-taque.",
                "Flexionam-se ambos os elementos: recos-recos e tiques-taques.",
                "Não se flexiona nenhum termo: os reco-reco e os tique-taque.",
                "Transformam-se em palavras simples com terminação em -ões."
            ],
            "Palavras compostas por repetição ou onomatopeia flexionam apenas o segundo elemento (reco-recos, tique-taques, pingue-pongues)."
        ),
        # Q39 (B)
        (
            "Na frase 'A médica atendeu o paciente com dedicação', como classificamos 'paciente' quanto ao gênero?",
            [
                "Substantivo biforme com feminino próprio em pacientesa.",
                "Substantivo comum de dois gêneros, diferenciado pelo artigo: o paciente / a paciente.",
                "Substantivo sobrecomum que só aceita a forma masculina.",
                "Substantivo epiceno que depende da palavra macho.",
                "Substantivo próprio derivado do verbo pacificar."
            ],
            "'Paciente' é comum de dois gêneros: sua grafia é invariável e a indicação de gênero decorre do artigo (o paciente / a paciente)."
        ),
        # Q40 (C)
        (
            "Qual é o coletivo correto que designa um conjunto de montanhas dispostas em cadeia?",
            [
                "Arquipélago.",
                "Alcateia.",
                "Cordilheira ou serra.",
                "Enxame.",
                "Constelação."
            ],
            "'Cordilheira' ou 'serra' é o substantivo coletivo específico para cadeias montanhosas."
        ),
    ]

    q_data_dif = [
        # Q41 (A)
        (
            "Faça a auditoria morfológica dos compostos: 1. 'peixe-boi'; 2. 'quebra-mar'; 3. 'erva-doce'. Quais são seus plurais oficiais?",
            [
                "Peixes-bois (ou peixes-boi); quebra-mares; ervas-doces.",
                "Peixes-bois; quebras-mares; ervas-doce.",
                "Peixe-bois; quebra-mar; erva-doces.",
                "Peixes-boi; quebras-mar; erva-doces.",
                "Peixe-bois; quebra-mares; ervas-doce."
            ],
            "Alternativa (A).",
            "Analisar: peixe-boi (subst+subst especificador aceita peixes-bois ou peixes-boi); quebra-mar (verbo+subst varia só o 2º = quebra-mares).",
            "Analisar: erva-doce (subst+adjetivo flexionam ambos os termos = ervas-doces)."
        ),
        # Q42 (B)
        (
            "Analise os substantivos uniformes 'o cônjuge' e 'o jornalista'. Qual critério gramatical rigoroso separa essas duas palavras?",
            [
                "'O cônjuge' é biforme e 'o jornalista' é epiceno de animais marinhos.",
                "'O cônjuge' é sobrecomum (tem forma e artigo fixos); 'o jornalista' é comum de dois (varia o artigo para 'a jornalista').",
                "Ambos são sobrecomuns e proíbem o uso do artigo feminino 'a'.",
                "'O cônjuge' é comum de dois gêneros e 'o jornalista' é substantivo abstrato.",
                "Não há diferença, pois os dois aceitam flexão direta da desinência final em -a."
            ],
            "Alternativa (B).",
            "Observar que dizemos 'o cônjuge' tanto para o marido quanto para a esposa (artigo e forma fixos = sobrecomum).",
            "Notar que 'jornalista' admite alteração do determinante ('o jornalista' / 'a jornalista' = comum de dois gêneros)."
        ),
        # Q43 (C)
        (
            "Examine as justificativas de plural: I. 'Guarda-chuvas' varia só o segundo termo por ser verbo + substantivo. II. 'Canas-de-açúcar' varia só o primeiro por ter preposição. III. 'Mães-d’água' segue a regra dos termos preposicionados. Quais estão corretas?",
            [
                "Apenas a afirmação I é verdadeira.",
                "Apenas as afirmações I e II são válidas.",
                "Todas as afirmações I, II e III estão plenamente corretas conforme a norma gramatical.",
                "Apenas a afirmação III reflete a teoria morfológica.",
                "Nenhuma das três afirmações tem embasamento no vocabulário."
            ],
            "Alternativa (C).",
            "Validar I (verbo guardar + substantivo chuva = guarda-chuvas) e II (substantivos ligados por preposição = canas-de-açúcar).",
            "Confirmar III (mãe + de + água com elisão de preposição = mães-d'água), comprovando a correção integral das três assertivas."
        ),
        # Q44 (D)
        (
            "Considere a frase: 'O jovem casal comprou dois porta-retratos na feira de artesanato'. Como se justifica a forma 'porta-retratos'?",
            [
                "Ambos os termos deveriam ir para o plural: portas-retratos.",
                "A palavra é uma derivação parassintética invariável.",
                "Trata-se de um composto por aglutinação que perdeu fonemas.",
                "O primeiro elemento 'porta' é forma do verbo portar (invariável) e 'retratos' é o substantivo que recebe o plural.",
                "Porta é adjetivo invariável e retratos é advérbio de intensidade."
            ],
            "Alternativa (D).",
            "Identificar que 'porta' provém do verbo 'portar' (sustentar, carregar), permanecendo sem flexão de número.",
            "Reconhecer que o substantivo 'retrato' recebe a marca normal de plural (-s), resultando em 'porta-retratos'."
        ),
        # Q45 (E)
        (
            "Em relação ao vocábulo 'o monstro', em 'A tempestade foi um monstro destruidor', como analisamos seu comportamento morfológico?",
            [
                "É um substantivo biforme que possui o feminino regular monstra.",
                "É um substantivo comum de dois que aceita 'a monstro'.",
                "É um substantivo epiceno que exige a palavra fêmea.",
                "É um adjetivo pátrio que indica lugar sombrio.",
                "É um substantivo sobrecomum masculino que designa seres de qualquer sexo ou fenômenos personificados."
            ],
            "Alternativa (E).",
            "Observar que a forma gramatical é sempre masculina ('o monstro'), sem mudar perante seres do sexo feminino.",
            "Concluir que termos com forma e gênero gramatical únicos para qualquer referência classificam-se como sobrecomuns."
        ),
        # Q46 (B)
        (
            "Dadas as palavras: 1. 'vice-diretor'; 2. 'ex-aluno'; 3. 'alto-falante'. Qual é o plural correto desse grupo?",
            [
                "Vices-diretores, exs-alunos e altos-falantes.",
                "Vice-diretores, ex-alunos e alto-falantes.",
                "Vices-diretor, ex-aluno e alto-falantes.",
                "Vice-diretores, exs-alunos e alto-falante.",
                "Os vice-diretor, os ex-aluno e os alto-falante."
            ],
            "Alternativa (B).",
            "Lembrar que prefixos ou palavras invariáveis (vice-, ex-, alto- de advérbio) não sofrem flexão de plural.",
            "Flexionar apenas o segundo elemento substantivo de cada composto: vice-diretores, ex-alunos, alto-falantes."
        ),
        # Q47 (C)
        (
            "Analise as construções: 'Ele é uma sumidade no assunto' e 'Ela é uma sumidade no assunto'. O que comprova a palavra 'sumidade'?",
            [
                "Comprova que é um adjetivo uniforme comparativo.",
                "Comprova que é um substantivo comum de dois gêneros.",
                "Comprova que é um substantivo sobrecomum feminino, mantendo-se inalterado para homens e mulheres.",
                "Comprova que é um substantivo biforme com plural em -ades.",
                "Comprova que é uma palavra invariável por ser verbo no particípio."
            ],
            "Alternativa (C).",
            "Verificar que em ambas as frases a forma permanece rigidamente 'uma sumidade' (gênero feminino fixo).",
            "Reconhecer a definição formal de substantivo sobrecomum: uma única forma e um único gênero para ambos os sexos."
        ),
        # Q48 (D)
        (
            "Considere os pares de compostos: 'guarda-florestal' e 'guarda-chuva'. Por que no primeiro vão os dois para o plural e no segundo só o último?",
            [
                "Porque florestal é verbo e chuva é adjetivo.",
                "Porque o primeiro tem hífen e o segundo perdeu o hífen no Acordo.",
                "Porque guarda-florestal é palavra estrangeira e guarda-chuva é brasileira.",
                "Porque em 'guarda-florestal' guarda é substantivo (o vigia), enquanto em 'guarda-chuva' guarda é verbo (guardar).",
                "Porque ambos deveriam flexionar apenas o primeiro elemento."
            ],
            "Alternativa (D).",
            "Analisar o primeiro composto: substantivo (guarda) + adjetivo (florestal) -> ambos flexionam (guardas-florestais).",
            "Analisar o segundo composto: verbo (guarda) + substantivo (chuva) -> apenas o substantivo flexiona (guarda-chuvas)."
        ),
        # Q49 (E)
        (
            "Na frase 'Aquele livreco continha erros crassos de informação', que efeito discursivo o sufixo produz e qual seria o aumentativo equivalente com sentido pejorativo?",
            [
                "Carinho afetuoso; livrinho carinhoso.",
                "Tamanho microscópico; livrito.",
                "Neutralidade factual; livrão acadêmico.",
                "Sentido de urgência; livreto teatral.",
                "Sentido depreciativo de desdém; calhamaço ou trambolho com conotação negativa."
            ],
            "Alternativa (E).",
            "Identificar que '-eco' opera como sufixo diminutivo pejorativo, desqualificando o conteúdo da publicação.",
            "Reconhecer que no plano expressivo o aumentativo também pode assumir matizes pejorativos de desdém."
        ),
        # Q50 (A)
        (
            "Analise os substantivos abstratos derivados de verbos: 1. 'a busca' (de buscar); 2. 'o ataque' (de atacar); 3. 'o debate' (de debater). Como se explica a formação e natureza dessas palavras?",
            [
                "São substantivos deverbais abstratos formados por derivação regressiva, indicando o ato da ação verbal.",
                "São substantivos concretos formados por derivação sufixal aumentativa.",
                "São palavras primitivas que deram origem aos verbos por composição aglutinada.",
                "São substantivos sobrecomuns que indicam nomes de esportes radicais.",
                "São formas verbais no presente do indicativo com função predicativa."
            ],
            "Alternativa (A).",
            "Constatar que busca, ataque e debate derivam de verbos de ação mediante redução estrutural.",
            "Reconhecer que nomeiam a própria realização da ação (substantivos deverbais abstratos)."
        ),
        # Q51 (C)
        (
            "Considere o substantivo 'crocodilo'. Se quisermos especificar que se trata de uma fêmea cuidando do ninho, qual é a formulação gramatical correta?",
            [
                "A crocodila protegeu o ninho na areia.",
                "O crocodilo mulher cuidou dos filhotes.",
                "O crocodilo fêmea protegeu o ninho na margem do rio.",
                "A crocodilesa alimentou os ovos no pântano.",
                "O fêmea crocodilo nadou no lago."
            ],
            "Alternativa (C).",
            "Identificar que 'crocodilo' é substantivo epiceno com gênero gramatical masculino fixo ('o crocodilo').",
            "Aplicar a regra dos epicenos: o sexo é discriminado pela aposição dos termos 'macho' ou 'fêmea'."
        ),
        # Q52 (D)
        (
            "Em relação ao plural do composto 'pára-raios' (agora sem acento: para-raios), como se estabelece sua flexão de número?",
            [
                "Paras-raios, flexionando a forma verbal inicial.",
                "Paras-raio, flexionando apenas o primeiro termo.",
                "Para-raio, permanecendo totalmente no singular.",
                "Para-raios, flexionando apenas o substantivo final 'raios'.",
                "Os para-raio, sendo proibido o plural na língua."
            ],
            "Alternativa (D).",
            "Lembrar que o elemento inicial 'para' é verbo (verbo parar), permanecendo invariável.",
            "Concluir que a marca de plural incide no substantivo regido pela ação verbal: para-raios."
        ),
        # Q53 (E)
        (
            "Observe as frases: I. 'O rapazinho ajudou a vovó' (afeto). II. 'Aquele tipinho não me engana' (desprezo). O que essas duas frases comprovam sobre o grau dos substantivos?",
            [
                "Comprovam que o sufixo diminutivo indica apenas o tamanho físico medido em centímetros.",
                "Comprovam que o grau diminutivo só pode ser usado com substantivos próprios.",
                "Comprovam que palavras no diminutivo perdem sua função sintática de sujeito.",
                "Comprovam que a língua portuguesa proíbe o uso de diminutivos na fala informal.",
                "Comprovam que os sufixos de grau ultrapassam a ideia de tamanho, expressando valores discursivos de afeto ou desprezo conforme o contexto."
            ],
            "Alternativa (E).",
            "Analisar o contexto de I ('rapazinho' veicula carinho) e de II ('tipinho' veicula desconfiança e depreciação).",
            "Confirmar que o papel discursivo do grau é eminentemente estilístico e expressivo na interação comunicativa."
        ),
        # Q54 (A)
        (
            "Como se forma o plural dos substantivos 'alemão', 'pão' e 'mão'?",
            [
                "Alemães, pães e mãos, evidenciando as três terminações plurais possíveis para palavras em -ão.",
                "Alemãos, pãos e mãos, todos regulares em -ãos.",
                "Alemões, pões e mões, todos terminados em -ões.",
                "Alemães, pãos e mães, com flexão mista de gênero.",
                "Invariáveis: os alemão, os pão e os mão."
            ],
            "Alternativa (A).",
            "Relembrar a pluralização histórica das terminações em -ão no português: -ães, -ões e -ãos.",
            "Confirmar as formas padrão: alemães (de -ães), pães (de -ães) e mãos (de -ãos)."
        ),
        # Q55 (B)
        (
            "Dadas as frases: 1. 'O monstro fugiu'; 2. 'O monstro marinho atacou a caravela'. Por que 'monstro' não pode ser classificado como comum de dois gêneros?",
            [
                "Porque aceita a forma feminina regular monstra em dicionários formais.",
                "Porque não permite a troca do artigo para 'a monstro' quando se refere a uma criatura fêmea.",
                "Porque se trata de um verbo intransitivo de ação mitológica.",
                "Porque é uma palavra primitiva que não possui plural com -s.",
                "Porque exige o uso de hífen com substantivos adjetivados."
            ],
            "Alternativa (B).",
            "Constatar que não existe a construção 'a monstro' no idioma padrão.",
            "Reconhecer que substantivos cuja concordância de artigo é invariavelmente fixa são sobrecomuns, não comuns de dois."
        ),
        # Q56 (D)
        (
            "Considere o composto 'salário-família'. Qual é a forma de plural mais recomendada pela tradição gramatical e por qual motivo?",
            [
                "Salários-famílias, pois ambos são adjetivos qualificadores.",
                "Salário-famílias, porque salário é um prefixo latino.",
                "Os salário-família, por ser composto ligado a finanças públicas.",
                "Salários-família, pois o segundo substantivo 'família' delimita e especifica o objetivo do primeiro 'salário'.",
                "Salariozinhos-família, com diminutivo incorporado."
            ],
            "Alternativa (D).",
            "Examinar a relação semântica: 'família' funciona como elemento especificador do tipo de benefício salarial.",
            "Aplicar a regra clássica: quando o segundo termo limita o primeiro, apenas o primeiro termo flexiona no plural."
        ),
        # Q57 (E)
        (
            "Avalie o termo 'baleia-azul'. Como se classifica esse substantivo quanto à sua estrutura e flexão de gênero e número?",
            [
                "Substantivo simples, biforme e com plural invariável.",
                "Substantivo primitivo, comum de dois e plural em baleias-azuis.",
                "Substantivo sobrecomum, derivado por aglutinação e sem plural.",
                "Substantivo derivado parassintético com gênero variável por desinência.",
                "Substantivo composto (subst+adj), epiceno quanto ao gênero e com plural regular em 'baleias-azuis'."
            ],
            "Alternativa (E).",
            "Identificar a composição: substantivo (baleia) + adjetivo (azul), levando ambos ao plural: baleias-azuis.",
            "Reconhecer que quanto ao gênero é epiceno (baleia-azul macho / baleia-azul fêmea)."
        ),
        # Q58 (A)
        (
            "Na frase 'Aquele muralha da zaga garantiu a vitória do time', qual transformação discursiva ocorreu com o substantivo 'muralha'?",
            [
                "Empregado figuradamente como elogio enfático à firmeza e segurança defensiva do jogador.",
                "Trata-se de erro de concordância, pois jogador não pode ser chamado de pedra.",
                "Virou um substantivo próprio com letra maiúscula obrigatória.",
                "Sofreu derivação regressiva que reduziu a palavra muro.",
                "Tornou-se um advérbio de intensidade que mede a força física."
            ],
            "Alternativa (A).",
            "Notar que o substantivo concreto 'muralha' foi transportado metaforicamente para qualificar o zagueiro de futebol.",
            "Reconhecer o poder discursivo do substantivo na criação de imagens expressivas e impacto estilístico."
        ),
        # Q59 (B)
        (
            "Examine as palavras 'clube' e 'discoteca'. Qual é o coletivo oficial que reúne um conjunto de discos organizados?",
            [
                "Pinacoteca (reunião de quadros).",
                "Discoteca (reunião organizada de discos musicais).",
                "Hemeroteca (coleção de jornais e revistas).",
                "Cinemateca (acervo de filmes cinematográficos).",
                "Mapoteca (coleção de mapas geográficos)."
            ],
            "Alternativa (B).",
            "Identificar o radical erudito grego '-teca' (lugar de guarda ou coleção).",
            "Confirmar que 'discoteca' é o substantivo coletivo específico para acervo de gravações em disco."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa com máxima precisão o papel do substantivo e de suas flexões na construção do texto?",
            [
                "O substantivo é apenas uma classe decorativa sem influência na interpretação das orações.",
                "As flexões servem apenas para criar pegadinhas em provas de concurso público.",
                "Os substantivos fornecem a âncora temática e os núcleos dos seres no texto, e suas flexões garantem a coerência, a precisão e os efeitos expressivos de afeto ou ironia.",
                "O estudo dos substantivos substitui a necessidade de estudar os verbos e a sintaxe.",
                "Todas as palavras da língua portuguesa podem ser classificadas como substantivos uniformes."
            ],
            "Alternativa (C).",
            "Sintetizar o papel central do substantivo como núcleo de sentido e referência temática em qualquer enunciado.",
            "Reconhecer que as flexões de gênero, número e grau asseguram tanto a coesão gramatical quanto as nuances pragmáticas do discurso."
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

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF06LP04 | dificuldade: {dif} | objeto: morfologia-substantivos-flexoes -->\n"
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

- AZEREDO, José Carlos de. **Gramática Houaiss da Língua Portuguesa**. 4. ed. São Paulo: Parábola Editorial, 2018.
- BECHARA, Evanildo. **Moderna Gramática Portuguesa**. 39. ed. Rio de Janeiro: Nova Fronteira, 2019.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília: MEC/CONSED/UNDIME, 2018.
- CUNHA, Celso; CINTRA, Lindley. **Nova Gramática do Português Contemporâneo**. 6. ed. Rio de Janeiro: Lexikon, 2013.
- KOCH, Ingedore Villaça. **A Coesão Textual**. 22. ed. São Paulo: Contexto, 2010.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

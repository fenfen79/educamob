# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios de Língua Portuguesa - 6º Ano - Capítulo 05
Objeto: Morfologia II: O Adjetivo, Locuções Adjetivas, Adjetivos Pátrios, Flexões e Graus
Total: 60 questões (20 B, 20 I, 20 D)
Gabarito balanceado: 12 A, 12 B, 12 C, 12 D, 12 E
"""
import os

TEMP_DRAFT = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft.md"
TARGET = r"content/fundamental-2/6-ano/lingua-portuguesa/cap-05-morfologia-adjetivos-locucoes-graus/ebooks/ef06lp04-adjetivos-graus-exercicios.md"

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
objeto_de_conhecimento: "Morfologia II: O Adjetivo, Locuções Adjetivas, Adjetivos Pátrios, Flexões e Graus"
habilidades: "EF06LP04"
ebook_fonte: "ef06lp04-adjetivos-graus.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Morfologia II: O Adjetivo, Locuções Adjetivas, Adjetivos Pátrios, Flexões e Graus

## Nível Básico (Questões 01 a 20)
"""

    q_data = [
        # Q01 (A)
        (
            "No sistema gramatical, como se define a função essencial desempenhada pelos adjetivos?",
            [
                "Caracterizar o substantivo, atribuindo-lhe qualidades, estados, aparências ou modos de ser.",
                "Substituir os pronomes pessoais retos no início de todas as frases afirmativas.",
                "Conectar duas orações subordinadas indicando apenas tempo ou causa.",
                "Nomear os seres vivos e objetos materiais que existem no mundo real.",
                "Indicar o número exato de vezes que uma ação foi realizada."
            ],
            "O adjetivo é a classe nominal encarregada de caracterizar e atribuir propriedades aos substantivos."
        ),
        # Q02 (B)
        (
            "Como se define a estrutura sintática conhecida como locução adjetiva?",
            [
                "A união de dois verbos que expressam tempo futuro do indicativo.",
                "A expressão formada por duas ou mais palavras (geralmente preposição + substantivo) com valor de adjetivo.",
                "O conjunto de pontos de exclamação colocados no fim da frase descritiva.",
                "Um tipo especial de pontuação usado para indicar a fala dos personagens.",
                "O plural obrigatório de substantivos compostos sem hífen."
            ],
            "Locução adjetiva é a reunião de termos (ex.: de mãe, do sol, de chuva) com função equivalente à de um adjetivo."
        ),
        # Q03 (C)
        (
            "Identifique o adjetivo culto que substitui com exatidão a locução 'amor de mãe':",
            [
                "Amor fraterno.",
                "Amor paternal.",
                "Amor materno.",
                "Amor filial.",
                "Amor carnal."
            ],
            "A locução 'de mãe' equivale perfeitamente ao adjetivo 'materno'."
        ),
        # Q04 (D)
        (
            "O que designam os adjetivos pátrios (ou gentílicos) em nosso idioma?",
            [
                "Apenas o tamanho físico e a altura dos monumentos históricos.",
                "A profissão e a escolaridade dos membros de uma mesma família.",
                "A quantidade de habitantes que moram em um bairro comercial.",
                "A nacionalidade, a origem geográfica ou a procedência territorial de um ser.",
                "O tempo verbal utilizado para relatar batalhas antigas."
            ],
            "Adjetivos pátrios ou gentílicos indicam a origem de alguém ou algo quanto a cidade, estado, país ou região."
        ),
        # Q05 (E)
        (
            "Quem nasce no estado do Rio de Janeiro é chamado de:",
            [
                "Carioca.",
                "Paulistano.",
                "Capixaba.",
                "Potiguar.",
                "Fluminense."
            ],
            "'Fluminense' é o gentílico de quem nasce no estado do Rio de Janeiro; 'carioca' refere-se à cidade do Rio de Janeiro."
        ),
        # Q06 (B)
        (
            "Ao indicar a procedência de quem nasce no estado do Espírito Santo, emprega-se o gentílico:",
            [
                "Soteropolitano.",
                "Capixaba (ou espírito-santense).",
                "Gaúcho.",
                "Catarinense.",
                "Paranaense."
            ],
            "Quem nasce no Espírito Santo recebe o gentílico consagrado de 'capixaba' ou 'espírito-santense'."
        ),
        # Q07 (C)
        (
            "Como regra geral, qual elemento sofre flexão de gênero e número em um adjetivo composto como 'olhos azul-claros'?",
            [
                "Apenas o primeiro elemento do composto.",
                "Nenhum dos dois elementos, ficando invariável.",
                "Apenas o segundo elemento do adjetivo composto.",
                "Ambos os elementos obrigatoriamente.",
                "Apenas a preposição que une as palavras."
            ],
            "Na regra geral dos adjetivos compostos, flexiona-se apenas o segundo elemento (azul-claros, luso-brasileiras)."
        ),
        # Q08 (D)
        (
            "Qual adjetivo composto a seguir é uma exceção clássica e flexiona ambos os seus termos no plural?",
            [
                "Verde-oliva.",
                "Azul-marinho.",
                "Castanho-escuro.",
                "Surdo-mudo (meninos surdos-mudos).",
                "Amarelo-canário."
            ],
            "'Surdo-mudo' é exceção consagrada: ambos os elementos variam em gênero e número (surdos-mudos, surdas-mudas)."
        ),
        # Q09 (E)
        (
            "Por que o adjetivo composto em 'camisas verde-abacate' permanece completamente invariável?",
            [
                "Porque verde é um advérbio de intensidade.",
                "Porque o Novo Acordo proibiu o plural de roupas coloridas.",
                "Porque camisas é um substantivo feminino no plural.",
                "Porque abacate é um verbo que indica ação culinária.",
                "Porque quando o segundo elemento do composto de cor é um substantivo, todo o conjunto fica invariável."
            ],
            "Se o segundo elemento do adjetivo composto de cor for um substantivo (abacate, ouro, cinza), a expressão não varia."
        ),
        # Q10 (A)
        (
            "Na oração 'Mariana é tão estudiosa quanto Pedro', em qual grau encontra-se o adjetivo 'estudiosa'?",
            [
                "Grau comparativo de igualdade.",
                "Grau superlativo absoluto sintético.",
                "Grau comparativo de superioridade analítico.",
                "Grau superlativo relativo de inferioridade.",
                "Grau positivo neutro."
            ],
            "A estrutura 'tão... quanto' caracteriza o grau comparativo de igualdade entre dois seres."
        ),
        # Q11 (C)
        (
            "Identifique a oração em que o adjetivo está empregado no grau comparativo de superioridade:",
            [
                "Lucas é menos veloz do que o irmão mais velho.",
                "Carla é tão inteligente quanto a prima.",
                "O leopardo é mais ágil do que a tartaruga.",
                "Aquele exercício de ciências era dificílimo.",
                "O menino permaneceu quieto durante toda a aula."
            ],
            "O padrão 'mais... do que' expressa o grau comparativo de superioridade."
        ),
        # Q12 (D)
        (
            "Como se classifica o adjetivo na frase 'Este bolo de chocolate é saborosíssimo'?",
            [
                "Grau comparativo de inferioridade.",
                "Grau positivo simples.",
                "Grau superlativo relativo de superioridade.",
                "Grau superlativo absoluto sintético, marcado pelo sufixo -íssimo.",
                "Grau comparativo de igualdade afirmativo."
            ],
            "O sufixo '-íssimo' eleva a característica ao grau máximo absoluto de forma sintética (saborosíssimo)."
        ),
        # Q13 (E)
        (
            "Na frase 'Aquele aluno é muito dedicado', como classificamos o superlativo absoluto?",
            [
                "Sintético com desinência de modo.",
                "Relativo de menor intensidade.",
                "Comparativo de igualdade escolar.",
                "Diminutivo carinhoso.",
                "Analítico, pois utiliza o advérbio de intensidade 'muito' para graduar o adjetivo."
            ],
            "O superlativo absoluto analítico é construído pelo auxílio de advérbios de intensidade (muito, bastante, extremamente)."
        ),
        # Q14 (A)
        (
            "Ao intensificar ao máximo a qualidade em 'uma tarefa fácil', qual vocábulo sintético erudito deve ser empregado?",
            [
                "Facílimo.",
                "Facilíssimo.",
                "Muito fácilzinho.",
                "Mais fácil de todos.",
                "Facilérrimo."
            ],
            "O superlativo erudito sintético de 'fácil' é 'facílimo' (com sufixo -ílimo)."
        ),
        # Q15 (B)
        (
            "Dentre as terminações eruditas da língua culta, como se grafa o superlativo sintético de 'pobre'?",
            [
                "Pobríssimo comum.",
                "Paupérrimo.",
                "Pobretão.",
                "Pobreza extrema.",
                "Menos pobre."
            ],
            "A forma erudita culta do superlativo sintético de 'pobre' é 'paupérrimo' (com sufixo -érrimo)."
        ),
        # Q16 (D)
        (
            "Ao afirmar que 'Pedro é o aluno mais jovem da turma', em que nível de gradação o adjetivo atua?",
            [
                "Comparativo de igualdade.",
                "Superlativo absoluto analítico.",
                "Comparativo de inferioridade.",
                "Superlativo relativo de superioridade.",
                "Grau positivo descritivo."
            ],
            "'O mais jovem da turma' relaciona o indivíduo a um grupo delimitado, configurando superlativo relativo de superioridade."
        ),
        # Q17 (E)
        (
            "O que acontece com os adjetivos 'azul-marinho' e 'azul-celeste' quanto à flexão de plural?",
            [
                "Fazem o plural em azuis-marinhos e azuis-celestes.",
                "Flexionam apenas o primeiro elemento: azuis-marinho.",
                "Recebem hífen duplo e mudam para o feminino.",
                "Transformam-se em superlativos absolutos sintéticos.",
                "São exceções históricas e permanecem totalmente invariáveis (calças azul-marinho, tecidos azul-celeste)."
            ],
            "'Azul-marinho' e 'azul-celeste' são exceções consagradas pela gramática e não flexionam nem em gênero nem em número."
        ),
        # Q18 (A)
        (
            "Como se chama quem nasce na cidade de Salvador, capital da Bahia?",
            [
                "Soteropolitano.",
                "Baiano do litoral.",
                "Capixaba soteropolitano.",
                "Salvatoriano.",
                "Paulistano do norte."
            ],
            "'Soteropolitano' é o adjetivo gentílico específico de quem nasce na capital Salvador."
        ),
        # Q19 (B)
        (
            "Na oração 'A luz solar iluminou o pátio da escola', qual é a locução adjetiva equivalente a 'solar'?",
            [
                "Da lua.",
                "Do sol.",
                "Das estrelas.",
                "Do fogo.",
                "Da lâmpada."
            ],
            "O adjetivo 'solar' equivale perfeitamente à locução adjetiva 'do sol'."
        ),
        # Q20 (C)
        (
            "Qual das opções abaixo apresenta apenas formas comparativas especiais regulares da língua portuguesa?",
            [
                "Mais bom, mais mau, mais grande.",
                "Mais alto, mais baixo, mais fino.",
                "Melhor, pior, maior e menor.",
                "Grandíssimo, pequeníssimo, malíssimo.",
                "Ótimo, péssimo, máximo e mínimo."
            ],
            "'Melhor', 'pior', 'maior' e 'menor' são as formas sintéticas comparativas de superioridade de bom, mau, grande e pequeno."
        ),
    ]

    q_data_int = [
        # Q21 (A)
        (
            "Compare as duas frases: 1. 'Machado de Assis foi um grande homem'; 2. 'Aquele jogador de basquete é um homem grande'. Como a posição do adjetivo afeta o sentido?",
            [
                "Em 1, 'grande' tem sentido figurado (ilustre, notável); em 2, tem sentido literal (alto de estatura física).",
                "Em ambas as frases o adjetivo significa exatamente a mesma medida em metros.",
                "Em 1, o adjetivo virou substantivo próprio; em 2, transformou-se em advérbio de tempo.",
                "A mudança de posição gerou erro de concordância obrigatório na segunda oração.",
                "Em 1, significa homem idoso; em 2, significa homem bondoso e caridoso."
            ],
            "Antes do substantivo, 'grande' expressa admiração moral ou intelectual; após o substantivo, indica dimensão física."
        ),
        # Q22 (B)
        (
            "Analise os adjetivos compostos 'luso-brasileiro' e 'verde-escuro'. Qual é a forma correta do feminino plural dessas expressões?",
            [
                "Lusas-brasileiras e verdes-escuras.",
                "Luso-brasileiras e verde-escuras.",
                "Luso-brasileira e verde-escuro invariáveis.",
                "Lusas-brasileira e verde-escura.",
                "Luso-brasileiros e verdes-escuro."
            ],
            "Pela regra geral dos adjetivos compostos, apenas o segundo elemento varia em gênero e número (luso-brasileiras, verde-escuras)."
        ),
        # Q23 (C)
        (
            "Em qual das alternativas encontramos o emprego correto da expressão 'mais bom' segundo a norma culta?",
            [
                "Este sorvete de morango é mais bom do que aquele de chocolate.",
                "O novo computador da escola é mais bom para navegar na rede.",
                "Ele é mais bom do que inteligente perante os colegas de turma.",
                "Pedro joga futebol mais bom do que todos os atletas do colégio.",
                "Aquele livro de aventura é mais bom do que o romance clássico."
            ],
            "Usa-se 'mais bom' (e não 'melhor') quando se comparam duas qualidades do mesmo ser ('mais bom do que inteligente')."
        ),
        # Q24 (D)
        (
            "Considere os termos: 1. 'olhos castanho-claros'; 2. 'paredes amarelo-canário'; 3. 'uniformes azul-marinho'. O que justifica o plural de cada uma?",
            [
                "Todos variam os dois termos porque indicam cores do arco-íris.",
                "Nenhum varia porque adjetivos de cores são sempre invariáveis.",
                "O primeiro varia o primeiro termo; o segundo e o terceiro variam ambos.",
                "O 1º flexiona só o 2º elemento; o 2º e o 3º são invariáveis (substantivo como cor e azul-marinho).",
                "Todos deveriam ser grafados sem hífen pelo Novo Acordo."
            ],
            "Em 1 flexiona o segundo (castanho-claros); em 2 canário é substantivo (invariável); em 3 azul-marinho é exceção invariável."
        ),
        # Q25 (E)
        (
            "No enunciado 'A dor de dente não me deixou dormir', qual é o adjetivo culto que corresponde rigorosamente à locução 'de dente'?",
            [
                "Bucal.",
                "Gengival.",
                "Labial.",
                "Cranial.",
                "Dentária (ou dental)."
            ],
            "A locução 'de dente' corresponde aos adjetivos 'dentário' ou 'dental'."
        ),
        # Q26 (B)
        (
            "Observe as expressões: 'pobre homem' e 'homem pobre'. Qual é a nuance semântica introduzida pelo adjetivo 'pobre' em cada caso?",
            [
                "Em ambas indica pessoa sem nenhum recurso financeiro no banco.",
                "Em 'pobre homem' indica pessoa digna de compaixão (coitado); em 'homem pobre' indica falta de dinheiro.",
                "Em 'pobre homem' significa homem perverso; em 'homem pobre' homem bondoso.",
                "A posição do adjetivo não altera o sentido denotativo nem conotativo das palavras.",
                "Em 'pobre homem' é adjetivo pátrio; em 'homem pobre' é substantivo coletivo."
            ],
            "Anteposto, 'pobre' expressa lástima ou comiseração; posposto, indica condição socioeconômica desfavorável."
        ),
        # Q27 (C)
        (
            "Assinale a alternativa que traz a correta forma superlativa erudita do adjetivo 'amargo':",
            [
                "Amarguíssimo popular.",
                "Muito amargo analítico.",
                "Amaríssimo.",
                "Amargérrimo.",
                "Amargoso extremo."
            ],
            "O superlativo sintético erudito de 'amargo' é 'amaríssimo' (de raiz latina amarus)."
        ),
        # Q28 (D)
        (
            "Na oração 'Ela comprou blusas verde-claras e sapatos marrom-café', por que 'verde-claras' variou e 'marrom-café' não variou?",
            [
                "Porque verde é verbo e marrom é advérbio de tempo.",
                "Porque blusas é feminino e sapatos é masculino singular.",
                "Porque o segundo adjetivo da primeira expressão é proparoxítono.",
                "Porque em verde-claras temos dois adjetivos puros; em marrom-café o segundo termo (café) é substantivo.",
                "Porque o Novo Acordo Ortográfico proibiu o plural da palavra café."
            ],
            "Adjetivo + adjetivo flexiona o segundo elemento; adjetivo + substantivo permanece invariável."
        ),
        # Q29 (E)
        (
            "Quem nasce na capital do estado de São Paulo e quem nasce no estado de São Paulo são chamados, respectivamente, de:",
            [
                "Paulista e paulistano.",
                "Paulistano e soteropolitano.",
                "Capixaba e paulistano.",
                "Fluminense e paulista.",
                "Paulistano e paulista."
            ],
            "'Paulistano' refere-se aos nascidos na capital; 'paulista' refere-se aos nascidos no estado de São Paulo."
        ),
        # Q30 (A)
        (
            "No vocabulário poético, que adjetivo de raiz latina traduz a expressão 'de chumbo'?",
            [
                "Plúmbeo.",
                "Áureo.",
                "Argênteo.",
                "Férreo.",
                "Vítreo."
            ],
            "'Plúmbeo' é o adjetivo culto que deriva do latim plumbum e equivale a 'de chumbo' (céu plúmbeo = cor de chumbo)."
        ),
        # Q31 (C)
        (
            "Considere a oração: 'O Everest é a montanha mais alta do planeta Terra'. Em qual grau encontra-se o adjetivo 'alta'?",
            [
                "Grau comparativo de igualdade geográfica.",
                "Grau superlativo absoluto sintético com sufixo.",
                "Grau superlativo relativo de superioridade, delimitado pelo grupo 'do planeta Terra'.",
                "Grau comparativo de superioridade analítico simples.",
                "Grau positivo de admiração estética."
            ],
            "O adjetivo expressa a maior intensidade de altitude em relação à totalidade do conjunto planetário (superlativo relativo de superioridade)."
        ),
        # Q32 (D)
        (
            "Identifique a opção em que todos os superlativos sintéticos eruditos foram formados com o sufixo '-érrimo':",
            [
                "Facílimo, dificílimo, agílimo.",
                "Bílimo, docílimo, humílimo.",
                "Amabilíssimo, nobilíssimo, fidelíssimo.",
                "Paupérrimo, celebérrimo, misérrimo.",
                "Grandíssimo, bravíssimo, sapientíssimo."
            ],
            "'Paupérrimo' (de pobre), 'celebérrimo' (de célebre) e 'misérrimo' (de mísero) usam o sufixo latino '-érrimo'."
        ),
        # Q33 (E)
        (
            "Na frase 'As alunas surdas-mudas participaram da feira de ciências', como se explica a flexão do adjetivo composto?",
            [
                "Trata-se de um erro gramatical que deveria ser corrigido para surdo-mudo.",
                "Apenas o segundo termo deveria ir para o feminino plural.",
                "A palavra mudas é um advérbio que não deveria ter a letra S.",
                "A palavra surdas é um substantivo próprio que perdeu a maiúscula.",
                "O adjetivo 'surdo-mudo' é uma exceção consagrada em que ambos os elementos flexionam em gênero e número."
            ],
            "A norma gramatical estabelece que 'surdo-mudo' flexiona os dois elementos (surdas-mudas, surdos-mudos)."
        ),
        # Q34 (A)
        (
            "Assinale a opção que traz o adjetivo erudito representativo de 'de ouro':",
            [
                "Áureo.",
                "Prateado.",
                "Cúprico.",
                "Férreo.",
                "Pétreo."
            ],
            "'Áureo' deriva do latim aurum e corresponde à locução 'de ouro' (século áureo = século de ouro)."
        ),
        # Q35 (B)
        (
            "Ao analisarmos a frase 'Aquele senhor é um velho amigo', qual é a interpretação semântica correta?",
            [
                "O amigo tem mais de cem anos de idade comprovados em cartório.",
                "A amizade é antiga, duradoura e marcada pela convivência ao longo dos anos.",
                "O amigo deixou de ser confiável e virou um inimigo da família.",
                "O senhor não conhece a pessoa de quem está falando na conversa.",
                "Trata-se de um substantivo comum de dois gêneros sem adjetivo."
            ],
            "Anteposto, 'velho' expressa tempo prolongado de relação ou afeto ('amigo de longa data'), e não idade avançada."
        ),
        # Q36 (D)
        (
            "Qual das frases a seguir apresenta um erro de flexão do adjetivo composto?",
            [
                "Comprei duas toalhas azul-turquesa.",
                "Eles usavam camisas verde-oliva.",
                "As equipes médico-cirúrgicas atuaram com precisão.",
                "Elas usavam blusas azuis-escuras na cerimônia.",
                "Os estudantes adquiriram ternos azul-marinho."
            ],
            "O correto é 'blusas verde-escuras' ou 'blusas azul-escuras' (apenas o segundo elemento varia na regra geral)."
        ),
        # Q37 (E)
        (
            "Na norma padrão, qual forma superlativa sintética preserva a raiz latina original do adjetivo 'fiel'?",
            [
                "Fielíssimo com dois l.",
                "Muito fiel analítico.",
                "Fielérrimo de intensidade.",
                "Mais fiel de todos.",
                "Fidelíssimo (com radical latino fidel-)."
            ],
            "O superlativo erudito de 'fiel' retoma a raiz latina fidelis, formando 'fidelíssimo'."
        ),
        # Q38 (A)
        (
            "Quem nasce no estado do Rio Grande do Norte recebe qual gentílico tradicional?",
            [
                "Potiguar (ou norte-rio-grandense).",
                "Gaúcho do litoral.",
                "Catarinense do norte.",
                "Capixaba potiguar.",
                "Soteropolitano serrano."
            ],
            "'Potiguar' (palavra de origem tupi que significa 'comedor de camarão') é o gentílico tradicional dos nascidos no RN."
        ),
        # Q39 (B)
        (
            "Na oração 'A água da chuva abasteceu os açudes do sertão', qual adjetivo equivale à locução 'da chuva'?",
            [
                "Fluvial.",
                "Pluvial.",
                "Marítimo.",
                "Terrestre.",
                "Eólico."
            ],
            "'Pluvial' refere-se à água de chuva; 'fluvial' refere-se à água de rios."
        ),
        # Q40 (C)
        (
            "No confronto de qualidades desfavoráveis, a forma sintética correta do comparativo de 'mau' é:",
            [
                "Mais mau em qualquer frase.",
                "Ruinzíssimo.",
                "Pior.",
                "Péssimo de intensidade.",
                "Menos bom analítico."
            ],
            "'Pior' é a forma comparativa de superioridade sintética regular do adjetivo 'mau'."
        ),
    ]

    q_data_dif = [
        # Q41 (A)
        (
            "Faça a auditoria morfológica dos adjetivos compostos nas frases: 1. 'Comprei saias verde-esmeralda'; 2. 'Elas vestiam uniformes azul-marinho'; 3. 'Havia bandeiras verde-amarelas'. Quais justificativas de flexão estão corretas?",
            [
                "Todas estão corretas: em 1 'esmeralda' é substantivo (invariável); em 2 'azul-marinho' é exceção invariável; em 3 varia só o 2º adjetivo.",
                "Apenas a frase 3 está correta, pois todas as outras deveriam variar os dois termos.",
                "A frase 1 está errada porque esmeralda deveria concordar no plural: verdes-esmeraldas.",
                "A frase 2 deveria ser azuis-marinhos por se tratar de um adjetivo de uniforme militar.",
                "Nenhuma das três frases atende às regras da gramática normativa brasileira."
            ],
            "Alternativa (A).",
            "Analisar: verde-esmeralda (esmeralda é substantivo que dá nome à cor = composto invariável).",
            "Analisar: azul-marinho (invariável por exceção histórica) e verde-amarelas (adjetivo+adjetivo varia o segundo)."
        ),
        # Q42 (B)
        (
            "Analise os pares de frases: I. 'Ele é um simples operário' vs. 'Ele é um operário simples'. II. 'Um novo carro' vs. 'Um carro novo'. Como a posição dos adjetivos altera o valor discursivo?",
            [
                "Em ambas as situações o sentido é puramente financeiro e monetário.",
                "Em 'simples operário' significa modesto/humilde e em 'operário simples' sem afetação; em 'novo carro' é outro carro e em 'carro novo' é recém-fabricado.",
                "A anteposição do adjetivo anula o significado da palavra em textos escolares.",
                "Todas as palavras antepostas viram substantivos abstratos derivados por parassíntese.",
                "A mudança de posição é um vício de linguagem que deve ser evitado em redações."
            ],
            "Alternativa (B).",
            "Perceber a distinção em I: 'simples operário' (humilde, comum) vs. 'operário simples' (despojado, sem vaidade).",
            "Perceber a distinção em II: 'novo carro' (mais um carro adicionado) vs. 'carro novo' (veículo zero quilômetro)."
        ),
        # Q43 (C)
        (
            "Examine as formas superlativas: I. 'Dulcíssimo' (de doce). II. 'Humílimo' (de humilde). III. 'Capacíssimo' (de capaz). Quais dessas construções eruditas estão corretas?",
            [
                "Apenas a afirmação I é verdadeira perante o dicionário.",
                "Apenas as afirmações I e II são consagradas.",
                "Todas as afirmações I, II e III refletem com exatidão os superlativos sintéticos eruditos.",
                "Apenas a afirmação III é aceita na língua contemporânea.",
                "Nenhuma das três palavras existe no vocabulário oficial."
            ],
            "Alternativa (C).",
            "Validar I ('dulcíssimo' de dulcis) e II ('humílimo' com sufixo -ílimo para humilde).",
            "Confirmar III ('capacíssimo' com conservação da consoante c do étimo latino), validando todas."
        ),
        # Q44 (D)
        (
            "Considere a oração: 'O rio Amazonas é o mais extenso do Brasil'. Como se analisa minuciosamente a estrutura de grau dessa frase?",
            [
                "Grau comparativo de igualdade entre dois rios caudalosos.",
                "Grau superlativo absoluto sintético com desinência de modo.",
                "Grau comparativo de inferioridade geográfica regional.",
                "Grau superlativo relativo de superioridade, pois destaca a qualidade de um ser em relação a um conjunto delimitado (do Brasil).",
                "Grau positivo com ênfase expressiva do advérbio."
            ],
            "Alternativa (D).",
            "Identificar a estrutura 'o mais extenso' acompanhada da restrição de grupo 'do Brasil'.",
            "Reconhecer que graduar um elemento em relação a uma coletividade caracteriza o superlativo relativo de superioridade."
        ),
        # Q45 (E)
        (
            "Na oração 'Ele é mais bom do que prudente em suas decisões', qual justificativa gramatical autoriza a construção 'mais bom' em vez de 'melhor'?",
            [
                "O sujeito é uma palavra masculina de terceira pessoa do singular.",
                "Trata-se de uma licença poética restrita a letras de música popular.",
                "O adjetivo prudente é proparoxítono e exige advérbio analítico anterior.",
                "A palavra bom não possui forma comparativa sintética na língua portuguesa.",
                "A regra gramatical prescreve o uso de 'mais bom' quando se comparam duas qualidades atribuídas ao mesmo ser."
            ],
            "Alternativa (E).",
            "Constatar que estão sendo confrontados dois atributos de um único sujeito ('bom' vs. 'prudente').",
            "Aplicar a regra clássica: na comparação de duas qualidades do mesmo ser, é obrigatório usar mais bom/mais mau."
        ),
        # Q46 (B)
        (
            "Dadas as locuções: 1. 'de ferro'; 2. 'de fogo'; 3. 'de gelo'. Quais são seus respectivos adjetivos eruditos?",
            [
                "Argênteo, ígneo e plúmbeo.",
                "Férreo, ígneo e glacial.",
                "Áureo, térmico e álgido.",
                "Pétreo, flamejante e hialino.",
                "Cúprico, vulcânico e polar."
            ],
            "Alternativa (B).",
            "Associar os radicais latinos: de ferro = férreo; de fogo = ígneo (de ignis); de gelo = glacial (de glacies).",
            "Confirmar que o trio 'férreo, ígneo e glacial' traduz com rigor erudito as três locuções."
        ),
        # Q47 (C)
        (
            "Analise os adjetivos compostos 'olhos castanho-claros' e 'saias amarelo-ouro'. Qual justificativa explica por que um varia e o outro não?",
            [
                "Castanho é substantivo e ouro é adjetivo simples.",
                "Ambos deveriam ser grafados sem hífen por serem proparoxítonos.",
                "Em castanho-claros temos dois adjetivos (varia o segundo); em amarelo-ouro o segundo elemento é um substantivo que nomeia a cor (invariável).",
                "A palavra olhos é masculina e saias é feminina plural.",
                "Trata-se de exceções históricas idênticas a azul-marinho."
            ],
            "Alternativa (C).",
            "Mapear 'castanho-claros': adjetivo + adjetivo -> o segundo elemento vai para o plural.",
            "Mapear 'amarelo-ouro': adjetivo + substantivo ('ouro' é o metal precioso) -> a composição inteira fica invariável."
        ),
        # Q48 (D)
        (
            "Considere as frases: I. 'Esta prova foi facílima'. II. 'Esta prova foi muito fácil'. Como se diferenciam essas duas formulações?",
            [
                "Em I temos superlativo relativo e em II comparativo de igualdade.",
                "Em I temos comparativo de superioridade e em II superlativo relativo.",
                "Ambas apresentam erro gramatical de flexão de gênero feminino.",
                "Em I o superlativo absoluto é sintético (com sufixo -ílima) e em II é analítico (com advérbio muito).",
                "Em II o advérbio muito funciona como adjetivo pátrio da frase."
            ],
            "Alternativa (D).",
            "Observar em I a fusão do sufixo intensificador no próprio radical do adjetivo (sintético).",
            "Observar em II o auxílio do advérbio intensificador independente 'muito' antes do adjetivo (analítico)."
        ),
        # Q49 (E)
        (
            "Em relação ao adjetivo 'nobre', qual é o seu grau superlativo absoluto sintético erudito oficial?",
            [
                "Nobríssimo popular.",
                "Muito nobre de nascimento.",
                "Noblérrimo de intensidade.",
                "Mais nobre de todos da corte.",
                "Nobilíssimo (com retomada do radical latino nobil-)."
            ],
            "Alternativa (E).",
            "Recorrer à etimologia latina de nobilis para identificar o radical culto.",
            "Formar o superlativo culto com a terminação erudita correta: 'nobilíssimo'."
        ),
        # Q50 (A)
        (
            "Analise a concordância em: 'Elas compraram vestidos verde-oliva e sapatos cinza'. Por que nenhum dos termos de cor flexionou?",
            [
                "Porque tanto 'verde-oliva' quanto 'cinza' envolvem substantivos que funcionam como especificadores de cor, tornando-os invariáveis.",
                "Porque sapatos e vestidos são palavras do gênero masculino plural.",
                "Porque o Novo Acordo Ortográfico proibiu o plural de qualquer cor na língua.",
                "Porque se trata de um erro grave de concordância nominal.",
                "Porque cinza é um advérbio de intensidade que modifica vestidos."
            ],
            "Alternativa (A).",
            "Observar que 'oliva' (azeitona) e 'cinza' (resíduo de combustão) são substantivos originários.",
            "Aplicar o princípio de que nomes de substantivos empregados com valor de cor não sofrem flexão de gênero nem de número."
        ),
        # Q51 (C)
        (
            "Considere a oração: 'Aquele senhor é um pobre homem, mas não é um homem pobre'. Qual síntese expressa o valor dessa antítese?",
            [
                "Ambas as expressões dizem que o senhor possui muito dinheiro e saúde.",
                "A frase é incoerente porque o adjetivo pobre só possui um significado no dicionário.",
                "Ele é um homem digno de compaixão e sofrido na vida, mas tem recursos materiais suficientes para viver com conforto.",
                "Ele é um morador de rua que ganhou na loteria esportiva da capital.",
                "Trata-se de uma frase no grau superlativo relativo de inferioridade."
            ],
            "Alternativa (C).",
            "Interpretar 'pobre homem': sentido afetivo/moral de comiseração (aquele que sofre ou é desafortunado).",
            "Interpretar 'não é um homem pobre': sentido econômico denotativo (não carece de recursos financeiros)."
        ),
        # Q52 (D)
        (
            "Para identificar o habitante natural do Rio Grande do Sul, utiliza-se formalmente o gentílico:",
            [
                "Catarinense do sul.",
                "Paranaense das missões.",
                "Paulista do pampa.",
                "Gaúcho (ou sul-rio-grandense).",
                "Barriga-verde pantaneiro."
            ],
            "Alternativa (D).",
            "Identificar o gentílico histórico e oficial do habitante do Rio Grande do Sul.",
            "Confirmar as duas denominações consagradas: 'gaúcho' e 'sul-rio-grandense'."
        ),
        # Q53 (E)
        (
            "Observe os adjetivos superlativos: 1. 'misérrimo'; 2. 'celebérrimo'; 3. 'integérrimo'. A quais formas positivas eles correspondem?",
            [
                "Miserável, célebre e integrado.",
                "Mau, famoso e inteiro.",
                "Mísero, veloz e inteligente.",
                "Miséria, celebridade e integridade.",
                "Mísero, célebre e íntegro."
            ],
            "Alternativa (E).",
            "Rastrear as raízes eruditas: mísero -> misérrimo; célebre -> celebérrimo.",
            "Rastrear a forma íntegro -> integérrimo, confirmando o trio latino em -érrimo."
        ),
        # Q54 (A)
        (
            "Na frase 'As cortinas azul-celeste decoravam a sala de estar', por que a forma 'azul-celeste' não foi para o plural?",
            [
                "Porque é uma exceção histórica consagrada que permanece invariável em gênero e número.",
                "Porque a palavra cortinas é um substantivo comum de dois gêneros.",
                "Porque celeste é um verbo no particípio passado da língua latina.",
                "Porque o adjetivo deveria ser grafado sem hífen e com acento circunflexo.",
                "Porque o termo sala exige a concordância no singular."
            ],
            "Alternativa (A).",
            "Lembrar que ao lado de 'azul-marinho', a forma 'azul-celeste' é uma das exceções absolutas da norma.",
            "Concluir que ambas as formas permanecem imutáveis perante qualquer substantivo singular ou plural."
        ),
        # Q55 (B)
        (
            "Considere a frase: 'Ele é o menos egoísta de todos os irmãos'. Em qual grau o adjetivo 'egoísta' está flexionado?",
            [
                "Comparativo de igualdade fraterna.",
                "Superlativo relativo de inferioridade.",
                "Superlativo absoluto analítico negativo.",
                "Comparativo de inferioridade analítico comum.",
                "Grau positivo de reprovação moral."
            ],
            "Alternativa (B).",
            "Identificar a estrutura 'o menos... de todos', que gradua o indivíduo em nível mínimo dentro de um grupo.",
            "Classificar formalmente como superlativo relativo de inferioridade."
        ),
        # Q56 (D)
        (
            "Ao aplicar o sufixo -íssimo ao vocábulo 'amável', que transformação mórfica regular ocorre na norma culta?",
            [
                "Amavelíssimo com e.",
                "Muito amável analítico.",
                "Amabilérrimo de afeto.",
                "Amabilíssimo (com sufixo -íssimo após a transformação de -vel em -bil).",
                "Mais amável de todos da família."
            ],
            "Alternativa (D).",
            "Recordar a regra de formação dos superlativos em adjetivos terminados em -vel: transformam-se em -bil-.",
            "Anexar o sufixo regular -íssimo: amável -> amabil- -> amabilíssimo (como nobre -> nobilíssimo)."
        ),
        # Q57 (E)
        (
            "Ao analisarmos as expressões 'luz lunar' e 'olhar de lince', como classificamos gramaticalmente seus componentes qualificadores?",
            [
                "Lunar é locução adjetiva e de lince é adjetivo pátrio.",
                "Ambos são pronomes possessivos de terceira pessoa.",
                "Lunar é advérbio de lugar e de lince é verbo defectivo.",
                "Ambos são superlativos relativos de superioridade animal.",
                "Lunar é um adjetivo simples derivado de lua; de lince é uma locução adjetiva que qualifica o substantivo olhar."
            ],
            "Alternativa (E).",
            "Identificar 'lunar' como palavra única de função caracterizadora (adjetivo derivado de lua).",
            "Identificar 'de lince' como conjunto preposição + substantivo caracterizando olhar (locução adjetiva)."
        ),
        # Q58 (A)
        (
            "Na frase 'Aquele jovem é sapientíssimo em matemática', qual é a forma positiva comum da qual deriva o superlativo?",
            [
                "Sábio (do latim sapiens, sapientis).",
                "Sapiente de nascença.",
                "Esperto de raciocínio rápido.",
                "Sabedor de regras da escola.",
                "Inteligente de memória prodigiosa."
            ],
            "Alternativa (A).",
            "Reconhecer que 'sapientíssimo' é o superlativo erudito construído sobre o radical latino de 'sábio'.",
            "Confirmar a correspondência direta entre a forma positiva 'sábio' e o superlativo culto 'sapientíssimo'."
        ),
        # Q59 (B)
        (
            "Em relação à concordância do adjetivo composto em 'conflitos político-sociais', por que apenas o termo 'sociais' variou?",
            [
                "Porque político é um substantivo que dá nome a uma profissão.",
                "Porque pela regra geral dos adjetivos compostos apenas o último elemento sofre flexão de gênero e número.",
                "Porque o termo conflitos é uma palavra proparoxítona invariável.",
                "Porque o primeiro elemento político virou um pronome demonstrativo.",
                "Porque a língua portuguesa proíbe a terminação -ais no primeiro termo de compostos."
            ],
            "Alternativa (B).",
            "Aplicar a regra paradigmática da flexão dos adjetivos compostos (adjetivo + adjetivo).",
            "Verificar que o primeiro elemento permanece na forma neutra/masculina singular e o segundo concorda com o substantivo."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa com máxima precisão o impacto discursivo e estilístico da adjetivação na produção de textos dos estudantes do 6º ano?",
            [
                "Os adjetivos servem apenas para enfeitar o texto com palavras difíceis sem alterar o sentido das orações.",
                "A adjetivação deve ser evitada a todo custo porque enfraquece a clareza e a objetividade dos fatos.",
                "Os adjetivos e locuções adjetivas modulam o ponto de vista do autor, qualificam seres com precisão descritiva e constroem nuances expressivas que diferenciam a informação neutra da interpretação crítica.",
                "O estudo dos adjetivos substitui a necessidade de usar substantivos e pontuação nas redações.",
                "Todos os adjetivos da língua portuguesa possuem apenas o grau comparativo de igualdade."
            ],
            "Alternativa (C).",
            "Sintetizar o papel expressivo da adjetivação: caracterizar com rigor, enriquecer a imagem textual e orientar a leitura.",
            "Reconhecer que o domínio dos graus e posições do adjetivo capacita o estudante a argumentar e descrever com maturidade discursiva."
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

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF06LP04 | dificuldade: {dif} | objeto: morfologia-adjetivos-locucoes-graus -->\n"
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

# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios de Língua Portuguesa - 6º Ano - Capítulo 08
Objeto: Morfologia V: Pronomes Pessoais, de Tratamento, Possessivos, Demonstrativos, Indefinidos e Coesão
Total: 60 questões (20 B, 20 I, 20 D)
Gabarito balanceado: 12 A, 12 B, 12 C, 12 D, 12 E
"""
import os

TEMP_DRAFT = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft.md"
TARGET = r"content/fundamental-2/6-ano/lingua-portuguesa/cap-08-morfologia-pronomes-coesao/ebooks/ef06lp12-pronomes-coesao-exercicios.md"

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
objeto_de_conhecimento: "Morfologia V: Pronomes Pessoais, de Tratamento, Possessivos, Demonstrativos, Indefinidos e Coesão"
habilidades: "EF06LP12"
ebook_fonte: "ef06lp12-pronomes-coesao.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Morfologia V: Pronomes Pessoais, de Tratamento, Possessivos, Demonstrativos, Indefinidos e Coesão

## Nível Básico (Questões 01 a 20)
"""

    q_data = [
        # Q01 (A)
        (
            "Qual é o papel gramatical fundamental desempenhado pelos pronomes no texto?",
            [
                "Acompanhar ou substituir um nome (substantivo), indicando as pessoas do discurso e garantindo a coesão.",
                "Substituir todos os verbos no pretérito imperfeito da narrativa.",
                "Ligar orações estabelecendo unicamente comparações numéricas.",
                "Transformar qualquer adjetivo comum em advérbio de intensidade.",
                "Indicar as pontuações obrigatórias no encerramento de cartas."
            ],
            "O pronome é a palavra que substitui ou acompanha o substantivo, relacionando-o às pessoas do discurso."
        ),
        # Q02 (B)
        (
            "Em relação à função sintática, como atuam os pronomes pessoais do caso reto (eu, tu, ele, nós, vós, eles)?",
            [
                "Atuam sempre como adjuntos adverbiais de tempo futuro.",
                "Atuam primordialmente como sujeitos da oração no padrão culto da língua.",
                "Funcionam exclusivamente como complementos verbais diretos sem preposição.",
                "Substituem os pontos de exclamação em frases interrogativas.",
                "Indicam a quantidade matemática de seres contados na frase."
            ],
            "Os pronomes retos (eu, tu, ele, etc.) foram estruturados no padrão da norma culta para exercer a função de sujeito."
        ),
        # Q03 (C)
        (
            "Qual dos grupos abaixo é formado exclusivamente por pronomes pessoais oblíquos átonos?",
            [
                "Eu, tu, ele, ela.",
                "Mim, ti, si, nós, vós.",
                "Me, te, se, o, a, lhe, nos, vos.",
                "Meu, teu, seu, nosso, vosso.",
                "Este, esse, aquele, aquilo."
            ],
            "'Me', 'te', 'se', 'o', 'a', 'lhe', 'nos', 'vos' são pronomes oblíquos átonos (pronunciados sem preposição)."
        ),
        # Q04 (D)
        (
            "Quando um verbo termina nas consoantes R, S ou Z e recebe o pronome oblíquo 'o' ou 'a', que transformação ocorre?",
            [
                "O verbo ganha um acento til na última sílaba.",
                "O pronome desaparece completamente da oração.",
                "O verbo transforma-se em um adjetivo pátrio.",
                "As consoantes R, S ou Z são eliminadas e o pronome assume as formas -lo, -la, -los, -las.",
                "O pronome transforma-se na forma 'lhe' invariável."
            ],
            "Verbos terminados em -r, -s ou -z perdem essas consoantes diante de o/a, transformando-os em -lo, -la, -los, -las (ex.: fazer + o = fazê-lo)."
        ),
        # Q05 (E)
        (
            "Ao juntarmos o verbo 'fizeram' com o pronome 'o', qual é a forma correta obtida pela terminação nasal?",
            [
                "Fizeram-lo.",
                "Fizeram-lhe.",
                "Fizeram-o.",
                "Fizeram-no-lo.",
                "Fizeram-no (o pronome ganha a letra N após som nasal)."
            ],
            "Após formas verbais terminadas em som nasal (-m, -ão, -õe), os pronomes o/a assumem as formas -no, -na, -nos, -nas (fizeram-no)."
        ),
        # Q06 (B)
        (
            "Qual pronome de tratamento é utilizado cerimoniosamente para se dirigir a altas autoridades como o Presidente da República?",
            [
                "Vossa Senhoria.",
                "Vossa Excelência.",
                "Vossa Majestade.",
                "Vossa Santidade.",
                "Vossa Alteza."
            ],
            "'Vossa Excelência' é o pronome de tratamento protocolar reservado aos chefes de poder, ministros e magistrados."
        ),
        # Q07 (C)
        (
            "Em relação à concordância gramatical, qual pessoa do verbo os pronomes de tratamento exigem?",
            [
                "Exigem verbo na primeira pessoa do singular (eu).",
                "Exigem verbo na segunda pessoa do plural (vós).",
                "Embora se refiram à pessoa com quem se fala (2ª pessoa), exigem verbos e pronomes na 3ª pessoa.",
                "Permanecem totalmente sem verbo na estrutura da oração.",
                "Exigem verbo conjugado no modo imperativo arcaico."
            ],
            "Todos os pronomes de tratamento concordam gramaticalmente com a 3ª pessoa (ex.: 'Vossa Excelência tem razão')."
        ),
        # Q08 (D)
        (
            "No estudo dos pronomes demonstrativos no espaço físico, quando devemos usar 'este', 'esta' ou 'isto'?",
            [
                "Para indicar um objeto distante de quem fala e de quem ouve.",
                "Para indicar um objeto que está perto da pessoa com quem se fala.",
                "Apenas para se referir a fatos que aconteceram no século passado.",
                "Para indicar um objeto ou ser que está próximo da pessoa que fala (emissor).",
                "Exclusivamente para substituir numerais ordinais em listas."
            ],
            "'Este/esta/isto' indica proximidade do emissor (ex.: 'Esta caneta aqui na minha mão')."
        ),
        # Q09 (E)
        (
            "Quando um objeto está próximo da pessoa com quem se fala (o ouvinte), qual pronome demonstrativo deve ser empregado?",
            [
                "Aquele.",
                "Aquilo.",
                "Isto.",
                "Este.",
                "Esse / essa / isso."
            ],
            "'Esse/essa/isso' indica que o elemento está próximo do interlocutor/ouvinte ('Essa blusa aí com você')."
        ),
        # Q10 (A)
        (
            "Para indicar um ser que se encontra distante tanto de quem fala quanto de quem ouve, emprega-se:",
            [
                "Aquele, aquela ou aquilo.",
                "Este ou esta.",
                "Esse ou essa.",
                "Isto apenas.",
                "Meu ou teu."
            ],
            "'Aquele/aquela/aquilo' aponta para o que está afastado de ambos os participantes da interlocução."
        ),
        # Q11 (C)
        (
            "Na oração 'Mariana pegou seus cadernos e guardou-os na mochila', qual é a função exercida pelo pronome 'os'?",
            [
                "Artigo definido masculino plural que antecede mochila.",
                "Pronome demonstrativo de lugar distante.",
                "Pronome oblíquo que retoma anaphoricamente o termo 'cadernos', evitando repetição desnecessária.",
                "Pronome possessivo que indica posse da professora.",
                "Conjunção aditiva entre duas ações verbais."
            ],
            "O pronome oblíquo '-os' retoma o substantivo 'cadernos', promovendo coesão referencial limpa."
        ),
        # Q12 (D)
        (
            "Qual das palavras a seguir é um exemplo de pronome possessivo?",
            [
                "Alguém.",
                "Ninguém.",
                "Aquele.",
                "Nosso.",
                "Quem."
            ],
            "'Nosso/nossa' indica que o ser pertence à 1ª pessoa do plural (nós), sendo pronome possessivo."
        ),
        # Q13 (E)
        (
            "Como se classificam os pronomes indefinidos na língua portuguesa?",
            [
                "Indicam a ordem numérica exata de chegada dos competidores.",
                "Substituem apenas nomes próprios de presidentes da república.",
                "Servem para expressar mandatos e convites formais no imperativo.",
                "Referem-se a objetos que pertencem à segunda pessoa do discurso.",
                "Referem-se à 3ª pessoa do discurso de modo vago, impreciso ou em quantidade indeterminada (alguém, tudo, nada)."
            ],
            "Pronomes indefinidos referem-se à 3ª pessoa de forma vaga, indeterminada ou genérica (alguém, nada, vários)."
        ),
        # Q14 (A)
        (
            "Na frase 'Alguém bateu à porta no início da noite', a palavra 'Alguém' atua como:",
            [
                "Pronome indefinido substantivo que indica uma pessoa não identificada.",
                "Pronome pessoal do caso reto de segunda pessoa.",
                "Artigo indefinido masculino de valor afetivo.",
                "Substantivo próprio com letra maiúscula por respeito.",
                "Advérbio de intensidade que mede a força da batida."
            ],
            "'Alguém' refere-se a uma pessoa indeterminada, funcionando como pronome indefinido substantivo."
        ),
        # Q15 (B)
        (
            "Em relação ao pronome 'mim', por que a frase 'Isto é para mim fazer' é considerada inadequada no padrão culto?",
            [
                "Porque o pronome mim só pode ser utilizado em poesias românticas.",
                "Porque 'mim' é pronome oblíquo e não conjuga verbo; quem deve exercer a função de sujeito de 'fazer' é o pronome reto 'eu'.",
                "Porque a palavra isto deveria ser substituída pelo pronome aquele.",
                "Porque o verbo fazer exige obrigatoriamente a preposição com.",
                "Porque falta um ponto de exclamação antes do pronome mim."
            ],
            "Pronomes oblíquos tônicos ('mim', 'ti') não podem exercer função de sujeito de verbo no infinitivo; o correto é 'para eu fazer'."
        ),
        # Q16 (D)
        (
            "Ao transformar a oração 'Quero comprar o livro' unindo o verbo ao pronome oblíquo, qual é a grafia correta?",
            [
                "Quero comprar-o.",
                "Quero comprá-lhe.",
                "Quero comprá-no.",
                "Quero comprá-lo.",
                "Quero com-pra-lo sem acento."
            ],
            "O verbo 'comprar' perde a letra R final e recebe acento agudo por virar oxítona em A, associando-se a -lo: 'comprá-lo'."
        ),
        # Q17 (E)
        (
            "Na frase 'Quem trouxe essas flores tão perfumadas?', a palavra 'Quem' classifica-se como:",
            [
                "Pronome possessivo de delicadeza.",
                "Artigo definido disfarçado de pergunta.",
                "Pronome pessoal oblíquo tônico.",
                "Substantivo comum coletivo de jardim.",
                "Pronome interrogativo utilizado para formular pergunta direta."
            ],
            "'Quem' atua como pronome interrogativo, introduzindo indagação direta sobre a identidade do sujeito."
        ),
        # Q18 (A)
        (
            "O que acontece com os pronomes demonstrativos quando indicam o tempo presente em relação ao momento da fala?",
            [
                "Emprega-se 'este / esta / isto' (ex.: 'Este ano está sendo maravilhoso').",
                "Usa-se obrigatoriamente o pronome aquele.",
                "Elimina-se o verbo da oração para marcar a pressa.",
                "Transformam-se em numerais ordinais de tempo.",
                "Passam a receber hífen com o substantivo seguinte."
            ],
            "'Este/esta/isto' indica a época ou momento presente em que o falante se encontra ('neste momento', 'este ano')."
        ),
        # Q19 (B)
        (
            "Ao utilizar a fórmula cerimoniosa 'Vossa Senhoria receberá os documentos amanhã', como se estabelece a concordância verbal no padrão culto?",
            [
                "O verbo fica na primeira pessoa do plural (receberemos).",
                "O verbo fica na terceira pessoa do singular (receberá), mantendo a concordância culta dos pronomes de tratamento.",
                "O verbo vai obrigatoriamente para a segunda pessoa do plural (recebereis).",
                "O verbo deve ser grafado no particípio passado invariável.",
                "O pronome obriga o uso de ponto-final no início da frase."
            ],
            "Pronomes de tratamento dirigem-se à 2ª pessoa, mas sua concordância gramatical é sempre de 3ª pessoa ('Vossa Senhoria receberá')."
        ),
        # Q20 (C)
        (
            "Considere o par: 'meu livro' e 'o livro é meu'. Como se classifica a palavra 'meu' em relação a acompanhar ou substituir o substantivo?",
            [
                "Em ambos os casos é pronome substantivo que elimina o nome.",
                "Em ambos os casos funciona como numeral multiplicativo.",
                "Em 'meu livro' atua como pronome adjetivo (acompanha o substantivo); em 'é meu' atua com valor substantivo.",
                "Trata-se de uma interjeição que demonstra posse afetiva.",
                "A palavra meu é um artigo definido disfarçado."
            ],
            "Pronomes adjetivos acompanham o substantivo ('meu livro'); pronomes substantivos substituem ou assumem o papel do núcleo ('o livro é meu')."
        ),
    ]

    q_data_int = [
        # Q21 (A)
        (
            "Observe as orações: 1. 'Viram os alunos no pátio'; 2. 'Viram-nos no pátio'. Por que o pronome assumiu a forma '-nos' na segunda frase?",
            [
                "Porque o verbo 'viram' termina em som nasal (-am), exigindo o acréscimo da consoante N ao pronome 'os'.",
                "Porque os alunos pertencem à primeira pessoa do plural (nós).",
                "Porque o pronome virou uma preposição acidental de lugar.",
                "Porque houve erro de digitação e a forma correta seria 'viram-lhes'.",
                "Porque o verbo está flexionado no futuro do subjuntivo."
            ],
            "Verbos terminados em ditongo ou som nasal (-m, -ão) atraem a forma com N (-no, -na, -nos, -nas): viram + os = viram-nos."
        ),
        # Q22 (B)
        (
            "Em uma redação escolar lemos: 'Pedro disse a Lucas que seu carro havia quebrado'. Por que o pronome possessivo 'seu' gera ambiguidade no trecho?",
            [
                "Porque o carro não tem motor nem combustível para funcionar.",
                "Porque não fica claro se o carro pertence a Pedro ou a Lucas.",
                "Porque a palavra carro deveria estar no plural com hífen.",
                "Porque o pronome seu só pode ser usado com substantivos femininos.",
                "Porque o verbo quebrar exige o pronome oblíquo me."
            ],
            "O pronome de 3ª pessoa 'seu' pode referir-se tanto ao emissor quanto à pessoa com quem se fala, criando duplo sentido (ambiguidade)."
        ),
        # Q23 (C)
        (
            "Como podemos reescrever a frase ambígua 'Pedro disse a Lucas que seu carro havia quebrado' para torná-la perfeitamente clara?",
            [
                "Pedro disse a Lucas que o carro quebrou de novo.",
                "Pedro disse que ambos os carros quebraram na avenida.",
                "Pedro disse a Lucas que o carro deste (ou o carro dele) havia quebrado.",
                "Pedro disse a Lucas que seu próprio carro não quebrou.",
                "Pedro disse a Lucas que aquele carro deles havia quebrado."
            ],
            "Substituir 'seu' por 'dele' ou por demonstrativos ('deste' / 'daquele') desfaz com precisão a ambiguidade referencial."
        ),
        # Q24 (D)
        (
            "Considere a frase: 'Vou dizer-lhe a verdade sobre o ocorrido'. A quem o pronome 'lhe' se refere gramaticalmente?",
            [
                "Refere-se à primeira pessoa que está falando na oração.",
                "Refere-se ao assunto que está sendo contado na história.",
                "Substitui a palavra verdade sem precisar de preposição.",
                "Refere-se à pessoa a quem se diz algo, funcionando como complemento indireto (dizer a alguém).",
                "Indica que a verdade pertence a um grupo de animais."
            ],
            "O pronome oblíquo 'lhe' exerce papel de objeto indireto (equivale a 'a ele', 'a ela' ou 'a você')."
        ),
        # Q25 (E)
        (
            "Na passagem 'A dedicação e o esforço são fundamentais; este traz vitórias e aquela garante a superação', como os pronomes retomam os termos?",
            [
                "'Este' retoma a dedicação e 'aquela' retoma o esforço.",
                "'Este' retoma a superação e 'aquela' retoma as vitórias.",
                "Ambos os pronomes referem-se unicamente ao substantivo esforço.",
                "Trata-se de um erro de concordância em que os dois deveriam ser femininos.",
                "'Este' retoma o termo mais próximo (o esforço) e 'aquela' retoma o termo mais distante no texto (a dedicação)."
            ],
            "Na correlação referencial, 'este' refere-se ao termo citado por último (mais próximo) e 'aquele' ao citado primeiro (mais distante)."
        ),
        # Q26 (B)
        (
            "Ao unir o verbo 'refazer' ao pronome 'a' na frase 'Preciso refazer a redação', qual é a formulação adequada à norma culta?",
            [
                "Preciso refazer-a com hífen.",
                "Preciso refazê-la (o verbo perde a letra R e recebe acento circunflexo).",
                "Preciso refazer-lhe com carinho.",
                "Preciso refaz-la sem nenhuma vogal.",
                "Preciso refazê-na por ser verbo regular."
            ],
            "'Refazer' perde o R final e a vogal E tônica recebe acento circunflexo (oxítona terminada em E), gerando 'refazê-la'."
        ),
        # Q27 (C)
        (
            "Observe o uso dos demonstrativos: 'Preste atenção nisto: amanhã não haverá aula'. Por que se utilizou 'nisto' e não 'nisso'?",
            [
                "Porque a palavra amanhã é um advérbio de tempo futuro.",
                "Porque o pronome está no plural na fala coloquial.",
                "Porque o pronome 'nisto' anuncia uma informação nova que ainda vai ser dita a seguir no texto.",
                "Porque o pronome nisso é proibido em frases com dois pontos.",
                "Porque o enunciador tem dúvidas sobre o cancelamento das aulas."
            ],
            "Usa-se 'este/isto' para projetar ou anunciar o que ainda será declarado no enunciado subsequente."
        ),
        # Q28 (D)
        (
            "Na frase 'Aprovamos a proposta, e isso tranquilizou a comunidade', por que o pronome 'isso' foi a escolha gramatical correta?",
            [
                "Porque a proposta é um substantivo próprio de valor financeiro.",
                "Porque a palavra isso concorda em gênero com tranquilizou.",
                "Porque o pronome isto só pode ser usado no final dos parágrafos.",
                "Porque 'isso' retoma anaphoricamente uma ideia inteira já expressa anteriormente na oração.",
                "Porque a comunidade é um substantivo comum de dois gêneros."
            ],
            "Usa-se 'esse/isso' para sintetizar ou recuperar um fato ou conteúdo conceitual já enunciado no discurso."
        ),
        # Q29 (E)
        (
            "Em relação à colocação pronominal em 'Não me disseram a verdade', por que o pronome 'me' aparece antes do verbo?",
            [
                "Porque o verbo dizer exige que o pronome fique isolado.",
                "Porque a palavra verdade é feminina e puxa o pronome.",
                "Porque se trata de uma oração subordinada adjetiva restritiva.",
                "Porque o pronome oblíquo nunca pode ser colocado após verbos.",
                "Porque a palavra de sentido negativo 'Não' atua como palavra atrativa, puxando o pronome para antes do verbo (próclise)."
            ],
            "Palavras negativas ('não', 'nunca', 'jamais') são atrativas obrigatórias, provocando a próclise do pronome oblíquo."
        ),
        # Q30 (A)
        (
            "Considere a oração: 'Certas pessoas não compreendem o valor da leitura'. Como se classifica a palavra 'Certas' e que sentido ela tem?",
            [
                "Pronome indefinido com sentido de 'algumas' pessoas não especificadas.",
                "Adjetivo explicativo que significa pessoas corretas e sem erros.",
                "Substantivo comum que nomeia um grupo escolar.",
                "Numeral ordinal que indica as primeiras pessoas da fila.",
                "Verbo no particípio passado que indica certeza absoluta."
            ],
            "Antes do substantivo, 'certas' atua como pronome indefinido ('algumas/quaisquer pessoas'); posposto, atuaria como adjetivo ('pessoas certas/corretas')."
        ),
        # Q31 (C)
        (
            "Na frase 'Trouxeram o livro para eu ler na biblioteca', por que o uso do pronome reto 'eu' está perfeitamente correto?",
            [
                "Porque o pronome eu combina melhor com a palavra biblioteca.",
                "Porque livros antigos não aceitam o pronome mim em nenhuma frase.",
                "Porque 'eu' funciona como sujeito do verbo no infinitivo 'ler', cabendo aos pronomes retos essa função.",
                "Porque a palavra para atrai o pronome pessoal reto em qualquer contexto.",
                "Porque o pronome mim foi proibido em orações afirmativas."
            ],
            "Antes de verbo no infinitivo que exige sujeito agente ('ler'), usa-se o pronome pessoal reto 'eu' (e não 'mim')."
        ),
        # Q32 (D)
        (
            "Em 'Ela guardou consigo todas as lembranças daquela viagem', qual é a função e valor do pronome 'consigo'?",
            [
                "Pronome demonstrativo que indica distância no tempo.",
                "Pronome possessivo que indica posse da viagem.",
                "Pronome indefinido que expressa dúvida sobre as fotos.",
                "Pronome pessoal oblíquo tônico com valor estritamente reflexivo, referindo-se ao próprio sujeito 'Ela'.",
                "Preposição essencial que introduz o predicado verbal."
            ],
            "'Consigo' é pronome reflexivo de 3ª pessoa, indicando que a ação recai sobre o próprio sujeito ('ela guardou com ela mesma')."
        ),
        # Q33 (E)
        (
            "Na oração 'Qualquer estudante pode participar do torneio de xadrez', como se comporta a palavra 'Qualquer'?",
            [
                "É um pronome interrogativo em frase exclamativa.",
                "É um substantivo coletivo de jogadores de tabuleiro.",
                "É um adjetivo pátrio de origem desconhecida.",
                "É um numeral cardinal que significa exatamente dez alunos.",
                "É um pronome indefinido adjetivo que acompanha 'estudante', conferindo-lhe sentido de generalização total."
            ],
            "'Qualquer' acompanha o substantivo com valor indefinido e universalizador (todo e qualquer aluno tem a permissão)."
        ),
        # Q34 (A)
        (
            "Qual das opções abaixo apresenta a correta substituição do termo grifado pelo pronome oblíquo em 'O juiz entregou o troféu aos vencedores'?",
            [
                "O juiz entregou-lhes o troféu.",
                "O juiz entregou-os o troféu.",
                "O juiz entregou-nos o troféu.",
                "O juiz entregou-lhe o troféu no plural.",
                "O juiz entregou-se o troféu com alegria."
            ],
            "'Aos vencedores' é objeto indireto plural de 3ª pessoa, sendo substituído rigorosamente pelo pronome 'lhes'."
        ),
        # Q35 (B)
        (
            "Observe as frases: I. 'Nós nos encontramos na praça'. II. 'Vós vos enganastes'. Como se classificam os pronomes destacados em cada uma?",
            [
                "Em I temos pronome reto e em II pronome possessivo.",
                "Em I 'nos' é pronome oblíquo reflexivo/recíproco de 1ª pessoa plural; em II 'vos' é pronome oblíquo de 2ª pessoa plural.",
                "Ambos são pronomes demonstrativos que apontam para a praça.",
                "Trata-se de artigos definidos arcaicos da língua portuguesa.",
                "São numerais cardinais que indicam duas pessoas passeando."
            ],
            "'Nos' e 'vos' atuam como pronomes pessoais oblíquos concordando com as pessoas do discurso de seus respectivos sujeitos."
        ),
        # Q36 (D)
        (
            "No enunciado 'Aquele garoto é muito dedicado; seus professores o elogiam constantemente', quais pronomes garantem a coesão?",
            [
                "Apenas o pronome aquele que aponta para o garoto.",
                "O pronome seus que indica posse dos alunos da escola.",
                "Apenas o pronome o que substitui a palavra professores.",
                "O demonstrativo 'Aquele', o possessivo 'seus' e o oblíquo 'o', todos articulados em torno da figura do garoto.",
                "Não há pronomes de coesão no período apresentado."
            ],
            "A cadeia coesiva une 'Aquele garoto' a 'seus' (dele) e a 'o' (objeto direto que retoma o estudante), evitando repetição."
        ),
        # Q37 (E)
        (
            "Na frase 'Muitos foram chamados, mas poucos compareceram ao evento', como funcionam as palavras 'Muitos' e 'poucos'?",
            [
                "Como numerais ordinais de colocação oficial.",
                "Como advérbios de modo que modificam o verbo comparecer.",
                "Como substantivos próprios de pessoas convidadas.",
                "Como pronomes possessivos de terceira pessoa singular.",
                "Como pronomes indefinidos substantivos que quantificam de forma indeterminada os sujeitos das orações."
            ],
            "'Muitos' e 'poucos' substituem os sujeitos sem precisar nomeá-los, atuando como pronomes indefinidos substantivos."
        ),
        # Q38 (A)
        (
            "Em relação ao pronome 'Você', qual é a sua origem histórica e por que ele é classificado como pronome de tratamento?",
            [
                "Originou-se da contração histórica de 'Vossa Mercê' e, embora se dirija à 2ª pessoa, rege gramaticalmente a 3ª pessoa.",
                "Originou-se de um verbo latino do pretérito imperfeito.",
                "É um pronome pessoal reto inventado no século vinte.",
                "É uma forma diminutiva carinhosa do pronome possessivo vosso.",
                "Trata-se de um substantivo coletivo de pessoas amigas."
            ],
            "'Você' deriva da simplificação de Vossa Mercê -> Vossemecê -> Vancê -> Você, conservando a sintaxe de 3ª pessoa dos pronomes de tratamento."
        ),
        # Q39 (B)
        (
            "Na oração 'Ela mesma preparou o jantar com capricho', qual é o papel desempenhado pelo pronome 'mesma'?",
            [
                "Pronome indefinido que expressa dúvida sobre o prato.",
                "Pronome demonstrativo de reforço enfático que concorda em gênero e número com o sujeito 'Ela'.",
                "Adjetivo pátrio que qualifica a dona da casa.",
                "Conjunção coordenativa explicativa de causa.",
                "Artigo definido feminino em posição medial."
            ],
            "'Mesmo/mesma' atua como pronome de reforço, concordando em gênero e número com a pessoa a que se refere ('ela mesma', 'eles mesmos')."
        ),
        # Q40 (C)
        (
            "Considere a frase: 'O livro de que você precisa está na biblioteca'. O que a palavra 'que' representa no período?",
            [
                "Uma conjunção integrante que não tem significado próprio.",
                "Um pronome possessivo que indica posse da biblioteca.",
                "Um pronome relativo que retoma o substantivo antecedente 'livro' e introduz a oração adjetiva.",
                "Um pronome demonstrativo idêntico à palavra isto.",
                "Um advérbio interrogativo em oração exclamativa."
            ],
            "O pronome relativo 'que' substitui o termo antecedente ('livro') na oração seguinte, conectando as duas proposições."
        ),
    ]

    q_data_dif = [
        # Q41 (A)
        (
            "Analise a substituição pronominal em: 'O prefeito assinou o decreto'. Ao substituir o objeto pelo pronome correspondente, qual construção atende à norma culta?",
            [
                "O prefeito assinou-o, pois o verbo termina em vogal e rege pronome oblíquo átono regular.",
                "O prefeito assinou-lhe, pois decretos exigem preposição obrigatória.",
                "O prefeito assinou-no, porque o verbo termina em som nasal.",
                "O prefeito assinou-lo, com corte da vogal temática final.",
                "O prefeito assinou ele, conforme a fala coloquial de rua."
            ],
            "Alternativa (A).",
            "Identificar que 'o decreto' é objeto direto masculino de verbo transitivo direto (assinar).",
            "Constatar que 'assinou' termina em vogal oral (ou), associando-se diretamente ao pronome oblíquo regular '-o' (assinou-o)."
        ),
        # Q42 (B)
        (
            "Analise o texto: 'O diretor chamou os alunos e entregou os certificados aos alunos'. Como reescrever o período de forma elegante e coesa com os pronomes adequados?",
            [
                "O diretor chamou-os e entregou-os os certificados.",
                "O diretor chamou-os e entregou-lhes os certificados.",
                "O diretor chamou eles e entregou a eles os certificados.",
                "O diretor chamou-lhes e entregou-os aos mesmos.",
                "O diretor chamou-nos e entregou-nos os certificados."
            ],
            "Alternativa (B).",
            "Substituir o primeiro 'os alunos' (objeto direto de chamar): chamou-os.",
            "Substituir o segundo 'aos alunos' (objeto indireto preposicionado de entregar): entregou-lhes."
        ),
        # Q43 (C)
        (
            "Considere as proposições: I. 'Dizer + o = dizê-lo'. II. 'Puseram + a = puseram-na'. III. 'Fazem + as = fazem-nas'. Quais regras de adaptação sonora estão corretas?",
            [
                "Apenas a proposição I é verdadeira perante a gramática.",
                "Apenas as proposições I e II são consagradas na escrita.",
                "Todas as proposições I, II e III refletem com precisão as regras de adaptação sonora dos pronomes oblíquos.",
                "Apenas a proposição III está correta na norma culta.",
                "Nenhuma das três transformações é aceita pelos dicionários."
            ],
            "Alternativa (C).",
            "Validar I: verbo terminado em -r perde a consoante e ganha acento circunflexo (dizer + o = dizê-lo).",
            "Validar II e III: verbos com terminação nasal (-am, -em) exigem o pronome com N (puseram-na, fazem-nas)."
        ),
        # Q44 (D)
        (
            "Na oração 'Pedro e Paulo são irmãos dedicados; este estuda medicina e aquele cursa engenharia', qual critério orienta a escolha dos demonstrativos?",
            [
                "A idade cronológica dos dois jovens no cartório civil.",
                "O número de letras que compõem o nome de cada irmão.",
                "A ordem alfabética das profissões escolhidas.",
                "A posição no texto: 'este' retoma o termo mencionado por último (Paulo, mais próximo) e 'aquele' retoma o primeiro (Pedro, mais distante).",
                "Trata-se de uma escolha livre sem nenhuma regra gramatical."
            ],
            "Alternativa (D).",
            "Mapear 'Paulo' como o antecedente imediato mais próximo, exigindo o demonstrativo de proximidade textual 'este'.",
            "Mapear 'Pedro' como o antecedente mais afastado no período, sendo recuperado pelo demonstrativo de afastamento 'aquele'."
        ),
        # Q45 (E)
        (
            "Em relação ao uso do pronome reflexivo em 'O atleta preparou-se para a largada', o que essa construção sintática expressa?",
            [
                "Que o atleta foi preparado pelo treinador da equipe.",
                "Que a largada foi cancelada pela comissão técnica.",
                "Que o atleta é um substantivo sobrecomum de gênero feminino.",
                "Que o verbo preparar virou uma palavra defectiva de tempo.",
                "Que o sujeito pratica e simultaneamente recebe os efeitos da ação expressa pelo verbo (voz reflexiva)."
            ],
            "Alternativa (E).",
            "Identificar a correlação entre o sujeito agente ('O atleta') e o pronome reflexivo ('-se').",
            "Constatar que a ação de preparar recai sobre a própria pessoa que a executou (estrutura reflexiva plena)."
        ),
        # Q46 (B)
        (
            "Dadas as frases: 1. 'Traga o livro para mim'; 2. 'Traga o livro para eu ler'. Por que em 1 se usa 'mim' e em 2 se usa 'eu'?",
            [
                "Porque mim é pronome sujeito e eu é pronome objeto direto.",
                "Em 1 o pronome encerra a frase como termo regido de preposição sem verbo posterior (mim); em 2 o pronome atua como sujeito do infinitivo 'ler' (eu).",
                "Porque o pronome mim não pode aparecer antes de substantivos.",
                "Porque a frase 2 possui um erro gramatical que deveria ser 'para mim ler'.",
                "Trata-se de uma regra de estilo facultativo sem base na norma."
            ],
            "Alternativa (B).",
            "Verificar em 1 que 'para mim' é complemento preposicionado final de oração (oblíquo tônico).",
            "Verificar em 2 que o pronome é o agente que praticará a ação de ler, exigindo o pronome do caso reto 'eu'."
        ),
        # Q47 (C)
        (
            "Analise a frase: 'O advogado entregou o documento ao juiz e solicitou o seu parecer'. Por que a frase apresenta ambiguidade e como eliminá-la?",
            [
                "A frase não apresenta nenhuma dúvida e está perfeita.",
                "O erro decorre do uso de linguagem jurídica em redação escolar.",
                "O possessivo 'seu' pode se referir ao parecer do juiz ou do próprio advogado; desfaz-se a dúvida usando 'o parecer deste' ou 'o parecer dele'.",
                "O pronome seu deveria ser trocado pelo pronome interrogativo quem.",
                "A palavra parecer é um verbo que proíbe pronomes possessivos."
            ],
            "Alternativa (C).",
            "Localizar a duplicidade de sentido: 'seu parecer' gera dúvida se o parecer é do juiz ou do advogado.",
            "Aplicar a solução de coesão precisa da norma culta substituindo 'seu' por 'deste' (do juiz) ou 'dele'."
        ),
        # Q48 (D)
        (
            "Considere o texto: 'A preservação ambiental é urgente. Essa causa precisa do apoio de toda a sociedade.'. Qual é a função textual do pronome 'Essa'?",
            [
                "Anunciar um fato que só será explicado no próximo capítulo.",
                "Expressar que a causa pertence exclusivamente ao enunciador.",
                "Criar um enigma que o leitor deve decifrar com o dicionário.",
                "Retomar a ideia de preservação ambiental expressa na oração anterior, garantindo a progressão do texto sem repetição vocabular.",
                "Indicar que a causa está distante no tempo e no espaço físico."
            ],
            "Alternativa (D).",
            "Observar que 'Essa causa' sumariza e resgata a tese da frase anterior ('A preservação ambiental é urgente').",
            "Confirmar que o demonstrativo de 2ª pessoa ('esse/essa') atua como operador anafórico de síntese textual."
        ),
        # Q49 (E)
        (
            "Em uma carta formal a um Senador da República, qual pronome de tratamento e concordância devem ser empregados no padrão culto?",
            [
                "Vossa Majestade, conjugando o verbo na 2ª pessoa do plural.",
                "Vossa Santidade, conjugando o verbo na 1ª pessoa do singular.",
                "Vossa Senhoria, conjugando o verbo na 2ª pessoa do singular.",
                "Você, conjugando o verbo em tom informal de amizade.",
                "Vossa Excelência, conjugando os verbos e pronomes associados na 3ª pessoa do singular."
            ],
            "Alternativa (E).",
            "Identificar o pronome protocolar de membros do Congresso Nacional (senadores e deputados): 'Vossa Excelência'.",
            "Lembrar a regra de ouro dos pronomes de tratamento: toda a concordância verbal e pronominal faz-se na 3ª pessoa."
        ),
        # Q50 (A)
        (
            "Analise as formas 'amar + o' e 'fazer + o'. Quais são as formas resultantes corretas na norma culta?",
            [
                "Amá-lo e fazê-lo (as formas perdem o R final e recebem o pronome -lo com acentuação gráfica devida).",
                "Amar-o e fazer-o sem nenhuma alteração.",
                "Amaro e fazero em uma só palavra sem hífen.",
                "Amar-lhe e fazer-lhe obrigatoriamente.",
                "Amar-no e fazer-no por regra de som labial."
            ],
            "Alternativa (A).",
            "Observar a terminação em R dos infinitivos 'amar' e 'fazer'.",
            "Aplicar a regra clássica de supressão da consoante R diante de pronome o/a, transformando-o em -lo: 'amá-lo' e 'fazê-lo'."
        ),
        # Q51 (C)
        (
            "Considere a oração: 'Nenhum aluno faltou à aula de revisão'. Como se classifica a palavra 'Nenhum' e que valor ela atribui à sentença?",
            [
                "Numeral ordinal que indica o primeiro estudante da lista.",
                "Advérbio de negação que modifica o verbo faltar.",
                "Pronome indefinido com valor de negação total que determina o substantivo 'aluno'.",
                "Pronome possessivo que expressa falta de material.",
                "Substantivo comum que indica a ausência de pessoas."
            ],
            "Alternativa (C).",
            "Identificar que 'Nenhum' acompanha o substantivo 'aluno' de modo adjetivo.",
            "Reconhecer seu valor de indefinição com polaridade negativa total (negação universal do conjunto)."
        ),
        # Q52 (D)
        (
            "Em 'Ela comprou um carro para si mesma', qual regra fundamenta o emprego do pronome reflexivo 'si'?",
            [
                "Porque substitui a palavra carro na segunda oração.",
                "Porque si é um pronome demonstrativo de lugar fechado.",
                "Porque o pronome si só pode ser usado com verbos de compra.",
                "Porque 'si' é pronome oblíquo tônico de 3ª pessoa com valor estritamente reflexivo, referindo-se ao sujeito 'Ela'.",
                "Porque a frase foi traduzida literalmente de um idioma estrangeiro."
            ],
            "Alternativa (D).",
            "Relembrar a restrição do pronome 'si': ele só pode ser utilizado quando possuir sentido reflexivo.",
            "Confirmar que 'para si mesma' refere-se ao sujeito 'Ela' que pratica a ação de comprar para si própria."
        ),
        # Q53 (E)
        (
            "Observe o par de frases: I. 'Isto que tenho na mão é um fóssil'. II. 'Isso que você tem na mão é uma pedra'. O que justifica o contraste entre 'isto' e 'isso'?",
            [
                "Em I o objeto é antigo e em II o objeto é moderno.",
                "Em I o falante tem certeza e em II o falante tem dúvida.",
                "Em I temos um erro de concordância com o pronome fóssil.",
                "Ambos os pronomes significam exatamente a mesma coisa sem distinção.",
                "Em I usa-se 'isto' porque o objeto está perto do falante (emissor); em II usa-se 'isso' porque o objeto está perto do ouvinte (receptor)."
            ],
            "Alternativa (E).",
            "Examinar a coordenada espacial em I ('tenho na mão' = perto do emissor -> isto).",
            "Examinar a coordenada espacial em II ('você tem na mão' = perto do interlocutor -> isso)."
        ),
        # Q54 (A)
        (
            "Na frase 'As tarefas foram divididas entre mim e ti', por que o uso de 'mim e ti' atende perfeitamente à norma culta?",
            [
                "Porque após a preposição 'entre' não há verbo no infinitivo, devendo-se empregar os pronomes oblíquos tônicos 'mim' e 'ti'.",
                "Porque a palavra tarefas é feminina plural.",
                "Porque os pronomes retos eu e tu foram banidos da língua portuguesa.",
                "Porque se trata de uma oração subordinada adverbial de tempo.",
                "Porque o pronome mim substitui o sujeito da oração."
            ],
            "Alternativa (A).",
            "Constatar que a preposição 'entre' introduz um complemento e não o sujeito de uma ação verbal.",
            "Aplicar a regra clássica: rege-se com pronomes oblíquos tônicos ('entre mim e ti', 'entre você e mim')."
        ),
        # Q55 (B)
        (
            "Em 'Os policiais prenderam os suspeitos e interrogaram-nos durante a noite', qual processo gramatical explica a forma '-nos'?",
            [
                "O pronome nos é a primeira pessoa do plural que indica que os policiais foram presos.",
                "O verbo 'interrogaram' termina em som nasal (-am), provocando a transformação do pronome objeto 'os' em '-nos'.",
                "Trata-se de uma contração de preposição com pronome demonstrativo.",
                "Houve um erro gramatical que deveria ser corrigido para 'interrogaram eles'.",
                "O pronome -nos funciona como sujeito do verbo da noite."
            ],
            "Alternativa (B).",
            "Observar a terminação nasal da forma verbal 'interrogaram'.",
            "Aplicar a regra de adaptação fonética: os pronomes o/os viram no/nos após terminação nasal (interrogaram-nos)."
        ),
        # Q56 (D)
        (
            "Considere a oração: 'Muitos alunos vieram, mas poucos ficaram até o final'. Como as palavras destacadas garantem a concisão do período?",
            [
                "Repetindo a palavra alunos três vezes para dar clareza.",
                "Transformando os alunos em pronomes pessoais do caso reto.",
                "Eliminando a necessidade de pontuação entre as orações.",
                "Atuando como pronomes indefinidos substantivos que dispensam a repetição desnecessária do substantivo 'alunos'.",
                "Mudando a classe dos verbos vir e ficar para substantivos abstratos."
            ],
            "Alternativa (D).",
            "Notar que 'Muitos' e 'poucos' assumem o papel de sujeito substantivado.",
            "Reconhecer que o uso de pronomes substantivos evita a reiteração mecânica do vocábulo 'alunos', conferindo concisão e fluidez."
        ),
        # Q57 (E)
        (
            "Na leitura de um texto argumentativo, o autor encerra: 'Por todas essas razões, apoiamos o projeto'. O que o pronome 'essas' realiza no texto?",
            [
                "Indica que o autor não sabe os motivos do apoio ao projeto.",
                "Anuncia argumentos que ainda serão apresentados no próximo parágrafo.",
                "Expressa uma ordem imperativa para os leitores votarem no projeto.",
                "Indica que as razões estão distantes há mais de duzentos anos.",
                "Atua como operador coesivo anafórico, recapitulando e sintetizando os argumentos já expostos anteriormente."
            ],
            "Alternativa (E).",
            "Identificar que 'essas razões' olha para trás no fluxo da leitura (função de retomada textual).",
            "Confirmar que o demonstrativo de 2ª pessoa opera a condensação anafórica das premissas desenvolvidas ao longo do texto."
        ),
        # Q58 (A)
        (
            "Em relação à frase 'Comprei uma bicicleta para ela consertar', por que é correto usar 'ela' e não 'si'?",
            [
                "Porque o pronome exerce a função de sujeito do verbo no infinitivo 'consertar', cabendo aos pronomes retos essa regência.",
                "Porque o pronome si só pode ser usado com substantivos masculinos.",
                "Porque a palavra bicicleta exige o uso de artigos definidos antes de verbos.",
                "Porque o pronome ela é invariável e nunca pode ser objeto direto.",
                "Porque se trata de uma frase no pretérito mais-que-perfeito."
            ],
            "Alternativa (A).",
            "Identificar que 'ela' é o sujeito agente que realizará a ação expressa pelo infinitivo 'consertar'.",
            "Lembrar que pronomes com valor reflexivo ('si') não podem funcionar como sujeito de oração."
        ),
        # Q59 (B)
        (
            "Na oração 'O professor entregou as provas aos alunos e explicou-lhes os critérios de avaliação', como se justifica o uso de '-lhes'?",
            [
                "Porque substitui o objeto direto 'as provas' que está no feminino plural.",
                "Porque substitui o objeto indireto preposicionado 'aos alunos' (explicou a eles), respeitando a regência do verbo explicar.",
                "Porque o verbo explicar exige pronome reto de primeira pessoa.",
                "Porque a palavra critérios é um substantivo abstrato invariável.",
                "Porque houve uma concordância ideológica com a diretoria da escola."
            ],
            "Alternativa (B).",
            "Analisar a regência do verbo explicar no trecho: explicar algo (os critérios) a alguém (aos alunos).",
            "Concluir que o complemento indireto de pessoa no plural ('aos alunos') é formalmente substituído por '-lhes'."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa com máxima fidelidade a importância dos pronomes na arquitetura textual para alunos do 6º ano?",
            [
                "Os pronomes servem apenas para substituir nomes em listas de presença escolar.",
                "O uso de pronomes deve ser evitado para não causar confusão na mente dos leitores.",
                "Os pronomes tecem a rede de coesão do texto, evitando repetições cansativas, posicionando seres no espaço e no tempo, e estabelecendo com precisão as relações de pessoa, posse e determinação.",
                "O estudo dos pronomes torna dispensável a compreensão da pontuação e da concordância.",
                "Todas as palavras que terminam em L na língua portuguesa são pronomes possessivos."
            ],
            "Alternativa (C).",
            "Sintetizar o papel essencial dos pronomes na economia discursiva e na coesão referencial.",
            "Reconhecer que dominar as diversas classes pronominais permite ao estudante articular ideias com clareza, elegância e precisão argumentativa."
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

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF06LP12 | dificuldade: {dif} | objeto: morfologia-pronomes-coesao -->\n"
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
- BAGNO, Marcos. **Gramática Pedagógica do Português Brasileiro**. São Paulo: Parábola Editorial, 2012.
- BECHARA, Evanildo. **Moderna Gramática Portuguesa**. 39. ed. Rio de Janeiro: Nova Fronteira, 2019.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília: MEC/CONSED/UNDIME, 2018.
- KOCH, Ingedore Villaça. **A Coesão Textual**. 22. ed. São Paulo: Contexto, 2010.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

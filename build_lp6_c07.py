# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios de Língua Portuguesa - 6º Ano - Capítulo 07
Objeto: Morfologia IV: O Verbo, Estrutura Mórmica, Modos, Tempos e Papel na Narrativa
Total: 60 questões (20 B, 20 I, 20 D)
Gabarito balanceado: 12 A, 12 B, 12 C, 12 D, 12 E
"""
import os

TEMP_DRAFT = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft.md"
TARGET = r"content/fundamental-2/6-ano/lingua-portuguesa/cap-07-morfologia-verbos-tempos-modos/ebooks/ef06lp05-verbos-tempos-modos-exercicios.md"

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
objeto_de_conhecimento: "Morfologia IV: O Verbo, Estrutura Mórmica, Conjugações, Modos, Tempos e Efeitos Narrativos"
habilidades: "EF06LP05"
ebook_fonte: "ef06lp05-verbos-tempos-modos.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Morfologia IV: O Verbo, Estrutura Mórmica, Conjugações, Modos, Tempos e Efeitos Narrativos

## Nível Básico (Questões 01 a 20)
"""

    q_data = [
        # Q01 (A)
        (
            "No estudo das classes de palavras, qual é a definição conceitual própria dos verbos?",
            [
                "Palavras que indicam ação, estado, mudança de estado ou fenômeno da natureza situados no tempo.",
                "Termos invariáveis que servem apenas para substituir os pontos finais de parágrafos.",
                "Nomes que indicam exclusivamente objetos materiais feitos pelo homem.",
                "Palavras que caracterizam o substantivo indicando suas cores primárias.",
                "Símbolos visuais desenhados para representar números romanos."
            ],
            "O verbo é a classe dinâmica que expressa processos (ações, estados e fenômenos) ancorados no tempo cronológico."
        ),
        # Q02 (B)
        (
            "Em relação à estrutura mórfica do verbo, o que chamamos de vogal temática?",
            [
                "A última letra de qualquer oração interrogativa.",
                "A vogal que se junta ao radical para indicar a conjugação a que o verbo pertence (-a-, -e-, -i-).",
                "O acento gráfico colocado sobre as proparoxítonas.",
                "A letra inicial dos substantivos próprios de cidades.",
                "A consoante de ligação que une duas palavras compostas."
            ],
            "A vogal temática liga-se ao radical e caracteriza a conjugação: 1ª (-a-), 2ª (-e-) ou 3ª (-i-)."
        ),
        # Q03 (C)
        (
            "Qual vogal temática identifica os verbos que pertencem à primeira conjugação?",
            [
                "A vogal O (como em pôr).",
                "A vogal E (como em correr).",
                "A vogal A (como em cantar, estudar e pular).",
                "A vogal I (como em partir).",
                "A vogal U (como em fugir)."
            ],
            "Os verbos da 1ª conjugação apresentam a vogal temática 'a' no infinitivo (cantar, falar, estudar)."
        ),
        # Q04 (D)
        (
            "Como se define a atitude comunicativa expressa pelo Modo Indicativo?",
            [
                "Dúvida, incerteza, hipótese e desejo do falante.",
                "Ordem, comando, conselho e pedido urgente.",
                "Apenas ações que nunca vão acontecer na vida real.",
                "Certeza, realidade, fato consumado ou hábito seguro perante o fato enunciado.",
                "Indiferença total sem nenhuma marca de tempo."
            ],
            "O modo indicativo é o modo da certeza, que apresenta o fato como real, verdadeiro ou habitual."
        ),
        # Q05 (E)
        (
            "Qual das opções abaixo expressa a atitude própria do Modo Subjuntivo?",
            [
                "Afirmação categórica de um fato comprovado cientificamente.",
                "Comando militar em marcha no quartel.",
                "Relato jornalístico objetivo de um acidente de trânsito.",
                "Contagem de páginas de um livro didático.",
                "Incerteza, hipótese, possibilidade, suposição ou desejo ('se eu pudesse', 'talvez ele venha')."
            ],
            "O modo subjuntivo expressa atitude de dúvida, possibilidade, conjetura ou desejo do enunciador."
        ),
        # Q06 (B)
        (
            "O Modo Imperativo tem como objetivo discursivo central:",
            [
                "Descrever paisagens naturais com riqueza de adjetivos.",
                "Expressar ordens, pedidos, convites, conselhos ou instruções diretas ao interlocutor.",
                "Narrar fatos que aconteceram há muitos séculos no passado.",
                "Explicar a origem latina de verbos arcaicos.",
                "Medir a duração das sílabas poéticas de um soneto."
            ],
            "O modo imperativo orienta a ação do interlocutor por meio de comandos, pedidos, apelos ou instruções."
        ),
        # Q07 (C)
        (
            "Na oração 'Ontem eu estudei toda a matéria de história', em qual tempo do indicativo o verbo 'estudei' está flexionado?",
            [
                "Presente do indicativo.",
                "Pretérito imperfeito do indicativo.",
                "Pretérito perfeito do indicativo, indicando ação pontual totalmente concluída.",
                "Futuro do pretérito do indicativo.",
                "Pretérito mais-que-perfeito."
            ],
            "O pretérito perfeito indica uma ação concluída e pontual no passado ('estudei', 'falei', 'corri')."
        ),
        # Q08 (D)
        (
            "Em 'Antigamente, as crianças brincavam na rua todos os dias', o verbo 'brincavam' expressa qual tempo verbal?",
            [
                "Futuro do presente do indicativo.",
                "Pretérito perfeito pontual.",
                "Presente contínuo de certeza.",
                "Pretérito imperfeito do indicativo, expressando hábito, repetição ou continuidade no passado.",
                "Imperativo afirmativo coletivo."
            ],
            "O pretérito imperfeito do indicativo expressa ações habituais, contínuas ou de fundo no passado ('brincavam', 'corria')."
        ),
        # Q09 (E)
        (
            "Como se denomina o tempo verbal que indica uma ação passada que aconteceu antes de outra ação também passada?",
            [
                "Futuro do pretérito condicional.",
                "Pretérito imperfeito descritivo.",
                "Pretérito perfeito simples.",
                "Presente histórico da narrativa.",
                "Pretérito mais-que-perfeito (como em 'estudara' ou 'tinha estudado')."
            ],
            "O pretérito mais-que-perfeito situa um fato passado que ocorreu com anterioridade a outro fato também passado."
        ),
        # Q10 (A)
        (
            "Na frase 'Amanhã viajaremos para a praia bem cedo', o verbo 'viajaremos' encontra-se em qual tempo?",
            [
                "Futuro do presente do indicativo.",
                "Pretérito perfeito do indicativo.",
                "Futuro do pretérito condicional.",
                "Presente do subjuntivo.",
                "Imperativo afirmativo."
            ],
            "'Viajaremos' expressa uma ação que certamente se realizará em momento posterior à fala (futuro do presente)."
        ),
        # Q11 (C)
        (
            "Na oração 'Se você me convidasse, eu iria à sua festa', como se classifica o tempo do verbo 'iria'?",
            [
                "Pretérito perfeito do indicativo.",
                "Presente do subjuntivo.",
                "Futuro do pretérito do indicativo, indicando ação futura dependente de uma condição.",
                "Pretérito mais-que-perfeito simples.",
                "Imperativo negativo de cortesia."
            ],
            "O futuro do pretérito ('iria', 'estudaria') designa um fato futuro dependente de uma condição ou hipótese."
        ),
        # Q12 (D)
        (
            "Quais são as três formas nominais do verbo na língua portuguesa?",
            [
                "Sujeito, predicado e complemento verbal.",
                "Artigo, substantivo e adjetivo pátrio.",
                "Oxítona, paroxítona e proparoxítona.",
                "Infinitivo (amar), gerúndio (amando) e particípio (amado).",
                "Indicativo, subjuntivo e imperativo."
            ],
            "As formas nominais do verbo são o infinitivo (-r), o gerúndio (-ndo) e o particípio (-do)."
        ),
        # Q13 (E)
        (
            "O que caracteriza a forma verbal no gerúndio?",
            [
                "Indicar o nome abstrato do verbo no dicionário.",
                "Expressar o resultado concluído de uma receita médica.",
                "Terminar sempre com a consoante R maiúscula.",
                "Indicar ordens expressas para a turma da escola.",
                "Apresentar a terminação -ndo, indicando um processo verbal em curso ou andamento."
            ],
            "O gerúndio é marcado pela terminação '-ndo' (falando, correndo, sorrindo) e denota ação em desenvolvimento contínuo."
        ),
        # Q14 (A)
        (
            "Na frase 'O relatório foi assinado pelo diretor', a forma 'assinado' exemplifica qual forma nominal?",
            [
                "Particípio, expressando o resultado ou estado de uma ação finalizada.",
                "Infinitivo pessoal flexionado.",
                "Gerúndio progressivo temporal.",
                "Imperativo afirmativo direto.",
                "Pretérito imperfeito com desinência zero."
            ],
            "O particípio termina regularmente em '-do' (assinado, feito, terminado) e denota a ação acabada ou estado resultante."
        ),
        # Q15 (B)
        (
            "Ao conjugarmos 'cantávamos', que morfema representa a desinência número-pessoal da 1ª pessoa do plural?",
            [
                "O radical cant-.",
                "A terminação -mos.",
                "A vogal temática -a-.",
                "O sufixo modo-temporal -va-.",
                "O acento agudo na letra A."
            ],
            "'-mos' é a desinência número-pessoal característica da 1ª pessoa do plural (nós) em toda a conjugação verbal."
        ),
        # Q16 (D)
        (
            "Em relação ao verbo 'pôr', a qual conjugação ele pertence historicamente na língua portuguesa?",
            [
                "À primeira conjugação, por ser monossílabo.",
                "À terceira conjugação, por terminar em consoante.",
                "A uma conjugação especial que não possui raiz.",
                "À segunda conjugação, por provir da antiga forma latina 'poer' (com vogal temática E).",
                "A nenhuma conjugação, pois trata-se de um pronome irregular."
            ],
            "O verbo 'pôr' (e derivados como compor, depor) pertence à 2ª conjugação por derivar do latim ponere / poer."
        ),
        # Q17 (E)
        (
            "Identifique o enunciado que ilustra o uso de uma forma verbal no Modo Imperativo:",
            [
                "Ele comeu todo o bolo da festa.",
                "Talvez nós cheguemos a tempo para o filme.",
                "Eu faria a tarefa se tivesse o livro.",
                "Nós cantávamos no coral da escola todas as tardes.",
                "Feche a porta com cuidado ao sair da sala de aula!"
            ],
            "'Feche a porta' emite uma instrução direta e cortês ao interlocutor, configurando o modo imperativo."
        ),
        # Q18 (A)
        (
            "Na oração 'Espero que você vença a corrida', em qual modo e tempo está o verbo 'vença'?",
            [
                "Presente do subjuntivo, expressando um desejo ou anseio.",
                "Pretérito perfeito do indicativo.",
                "Futuro do presente afirmativo.",
                "Imperativo negativo formal.",
                "Pretérito imperfeito de certeza."
            ],
            "'Que você vença' é forma do presente do subjuntivo, subordinada a uma oração de desejo ('Espero')."
        ),
        # Q19 (B)
        (
            "Como se chama a junção do radical com a vogal temática no verbo?",
            [
                "Desinência verbal.",
                "Tema.",
                "Prefixo mórfico.",
                "Consoante de ligação.",
                "Forma nominal pura."
            ],
            "A união do radical com a vogal temática constitui o 'tema' do verbo (ex.: canta-, corre-, parti-)."
        ),
        # Q20 (C)
        (
            "No verbo 'cantávamos', o segmento '-va-' exerce qual função mórfica?",
            [
                "Desinência número-pessoal de plural.",
                "Vogal temática da primeira conjugação.",
                "Desinência modo-temporal do pretérito imperfeito do indicativo.",
                "Radical secundário de origem indígena.",
                "Prefixo derivacional de intensidade."
            ],
            "O elemento '-va-' é a desinência modo-temporal que marca o pretérito imperfeito do indicativo nos verbos de 1ª conjugação."
        ),
    ]

    q_data_int = [
        # Q21 (A)
        (
            "Analise o trecho narrativo: 'O vento soprava forte nas árvores quando, de repente, um galho quebrou'. Qual é a função dos pretéritos nessa cena?",
            [
                "'Soprava' (imperfeito) cria o cenário contínuo de fundo; 'quebrou' (perfeito) marca o fato pontual que faz a narrativa avançar.",
                "Ambos os verbos indicam ações no futuro que ainda não aconteceram.",
                "'Soprava' é uma ordem e 'quebrou' é uma dúvida sobre o vento.",
                "Ambos os verbos estão no pretérito mais-que-perfeito composto.",
                "O trecho contém um erro de concordância entre os dois tempos verbais."
            ],
            "Na narrativa, o pretérito imperfeito constrói o plano descritivo de fundo; o pretérito perfeito desencadeia a ação de primeiro plano."
        ),
        # Q22 (B)
        (
            "Considere a oração: 'Quando o trem chegou, os passageiros já haviam comprado os bilhetes'. O que expressa a forma 'haviam comprado'?",
            [
                "Uma dúvida sobre o valor dos bilhetes na bilheteria.",
                "Uma ação passada anterior a outra ação passada, equivalendo ao pretérito mais-que-perfeito.",
                "Um comando imperativo emitido pelo maquinista do trem.",
                "Uma ação futura certa do presente do indicativo.",
                "Um hábito que se repetia diariamente na estação."
            ],
            "'Haviam comprado' é o pretérito mais-que-perfeito composto, situando fato anterior à chegada do trem."
        ),
        # Q23 (C)
        (
            "Na frase 'Se nós estudássemos juntos, tiraríamos notas melhores', quais são os modos e tempos de 'estudássemos' e 'tiraríamos'?",
            [
                "Presente do indicativo e futuro do presente.",
                "Pretérito perfeito e pretérito imperfeito do indicativo.",
                "Pretérito imperfeito do subjuntivo (hipótese) e futuro do pretérito do indicativo (consequência condicionada).",
                "Imperativo afirmativo e infinitivo impessoal.",
                "Pretérito mais-que-perfeito e presente do subjuntivo."
            ],
            "A correlação hipotética clássica associa o pretérito imperfeito do subjuntivo (-sse) ao futuro do pretérito (-ria)."
        ),
        # Q24 (D)
        (
            "Observe as formas verbais: 1. 'correndo'; 2. 'corrido'; 3. 'correr'. A qual forma nominal cada uma corresponde?",
            [
                "Particípio, infinitivo e gerúndio.",
                "Infinitivo, gerúndio e particípio.",
                "Gerúndio, infinitivo e particípio.",
                "Gerúndio, particípio e infinitivo.",
                "Particípio, gerúndio e infinitivo."
            ],
            "'Correndo' é gerúndio (-ndo); 'corrido' é particípio (-do); 'correr' é infinitivo (-r)."
        ),
        # Q25 (E)
        (
            "Em uma crônica de memórias lemos: 'Na minha infância, meu avô lia contos fantásticos enquanto nós ouvíamos em silêncio'. Por que o autor usou o pretérito imperfeito?",
            [
                "Para afirmar que o avô só leu contos uma única vez na vida.",
                "Para indicar que os netos tinham dúvidas sobre a existência do avô.",
                "Para expressar uma ordem formal dirigida aos leitores da crônica.",
                "Para situar a narrativa em um país estrangeiro distante.",
                "Para evocar ações habituais, costumes duradouros e a atmosfera acolhedora do passado."
            ],
            "O pretérito imperfeito resgata a duração e a habitualidade das memórias de infância com expressividade afetiva."
        ),
        # Q26 (B)
        (
            "Identifique a opção em que o verbo destacado está flexionado no presente do indicativo com valor de hábito ou verdade universal:",
            [
                "Ontem choveu torrencialmente sobre a cidade.",
                "A Terra gira ao redor do Sol em uma órbita elíptica.",
                "Talvez eles venham para a feira de ciências da escola.",
                "Ele viajaria para o campo se comprasse o bilhete.",
                "Feche a janela antes de dormir para não molhar o quarto."
            ],
            "'A Terra gira' expressa uma verdade científica permanente e atemporal por meio do presente do indicativo."
        ),
        # Q27 (C)
        (
            "Na oração 'Quando você terminar a leitura, guarde o livro na estante', em quais tempos e modos estão 'terminar' e 'guarde'?",
            [
                "Pretérito perfeito do indicativo e infinitivo impessoal.",
                "Presente do indicativo e pretérito imperfeito do subjuntivo.",
                "Futuro do subjuntivo (terminar) e imperativo afirmativo (guarde).",
                "Futuro do pretérito e particípio regular.",
                "Pretérito mais-que-perfeito e gerúndio simples."
            ],
            "'Quando você terminar' é futuro do subjuntivo (hipótese temporal futura); 'guarde' é imperativo afirmativo (comando)."
        ),
        # Q28 (D)
        (
            "Qual das frases abaixo apresenta uma oração com verbo no pretérito mais-que-perfeito simples do indicativo?",
            [
                "Ele comeu todo o almoço que estava na mesa.",
                "Nós partiremos amanhã bem cedo para a serra.",
                "Eles andavam de bicicleta todas as tardes de sol.",
                "Quando o socorro chegou, o motorista já saíra do veículo acidentado.",
                "Espero que todos compreendam as novas regras do colégio."
            ],
            "'Saíra' é pretérito mais-que-perfeito simples (-ra), indicando ação pretérita consumada antes da chegada do socorro."
        ),
        # Q29 (E)
        (
            "Considere o verbo 'partiríamos'. Qual é a análise mórfica exata de seus constituintes?",
            [
                "Part- (radical) + -í- (consoante) + -ria- (sufixo) + -mos (desinência).",
                "Partir- (radical) + -í- (vogal) + -amos (desinência de número).",
                "Part- (prefixo) + -ir- (tema) + -íamos (verbo auxiliar).",
                "Partí- (substantivo) + -ria- (adjetivo) + -mos (plural).",
                "Part- (radical) + -i- (vogal temática) + -ria- (desinência modo-temporal) + -mos (desinência número-pessoal)."
            ],
            "Part- é a raiz; -i- a vogal temática de 3ª conj.; -ria- a DMT do futuro do pretérito; -mos a DNP de 1ª pessoa plural."
        ),
        # Q30 (A)
        (
            "Na fala 'Por favor, me empreste sua borracha!', o que a forma 'empreste' revela sobre o modo verbal e o tom discursivo?",
            [
                "Modo imperativo com tom de pedido cortês e colaborativo.",
                "Modo indicativo com tom de certeza científica absoluta.",
                "Modo subjuntivo com tom de dúvida e incerteza grave.",
                "Forma nominal de infinitivo impessoal sem interlocutor.",
                "Pretérito mais-que-perfeito que expressa lamento passado."
            ],
            "O imperativo não veicula apenas ordens duras; associado a expressões de polidez ('por favor'), expressa pedidos gentis."
        ),
        # Q31 (C)
        (
            "No par de verbos 'comprar' e 'vender', como identificamos suas respectivas conjugações?",
            [
                "Comprar é de 3ª conjugação e vender é de 1ª conjugação.",
                "Ambos pertencem à 2ª conjugação por terem duas sílabas.",
                "Comprar tem vogal temática -a- (1ª conjugação); vender tem vogal temática -e- (2ª conjugação).",
                "Comprar é verbo irregular e vender é verbo defectivo.",
                "Ambos pertencem a conjugações estrangeiras sem vogal temática."
            ],
            "A vogal temática do infinitivo classifica: 'a' em comprar (1ª conj.) e 'e' em vender (2ª conj.)."
        ),
        # Q32 (D)
        (
            "Em 'O atleta está treinando diariamente para as Olimpíadas', qual nuance semântica a locução com gerúndio 'está treinando' expressa?",
            [
                "Ação já finalizada e arquivada nos registros históricos.",
                "Comando urgente determinando que o atleta pare o exercício.",
                "Incerteza total sobre a saúde do atleta esportivo.",
                "Ação em processo dinâmico, progressivo e durativo no momento presente.",
                "Resultado numérico de medalhas conquistadas pelo país."
            ],
            "A perífrase estar + gerúndio ('está treinando') denota a progressividade contínua da ação em andamento."
        ),
        # Q33 (E)
        (
            "Qual das frases a seguir utiliza o presente do indicativo com valor de futuro próximo na fala coloquial?",
            [
                "A água congela a zero graus Celsius ao nível do mar.",
                "Ele lia romances clássicos na biblioteca da escola.",
                "Se eu ganhasse a competição, viajaria pelo mundo.",
                "Talvez chova amanhã na serra durante a tarde.",
                "Amanhã eu falo com o coordenador sobre nosso projeto escolar."
            ],
            "No português brasileiro, o presente do indicativo ('eu falo amanhã') é frequentemente usado para fatos futuros imediatos e certos."
        ),
        # Q34 (A)
        (
            "Na oração 'Embora chovesse torrencialmente, fomos ao teatro', que relação lógica e atitude o verbo 'chovesse' estabelece?",
            [
                "Uma concessão expressa pelo pretérito imperfeito do subjuntivo perante um fato consumado.",
                "Uma certeza absoluta formulada pelo presente do indicativo.",
                "Um comando imperativo ordenando que as nuvens parem.",
                "Um tempo futuro que depende da compra de ingressos.",
                "Uma ação habitual descrita em diário de bordo familiar."
            ],
            "O verbo no pretérito imperfeito do subjuntivo ('chovesse') atua na oração concessiva, subordinando-se à ação principal."
        ),
        # Q35 (B)
        (
            "Observe as formas verbais 'amaste' e 'amastes'. Que pessoas gramaticais e desinências elas expressam?",
            [
                "1ª pessoa do singular (eu) e 1ª pessoa do plural (nós).",
                "2ª pessoa do singular (tu, desinência -ste) e 2ª pessoa do plural (vós, desinência -stes) no pretérito perfeito.",
                "3ª pessoa do singular (ele) e 3ª pessoa do plural (eles).",
                "Formas de imperativo negativo informal.",
                "Particípios duplos de verbos abundantes da língua."
            ],
            "No pretérito perfeito do indicativo, a 2ª pessoa do singular recebe '-ste' (tu amaste) e a do plural '-stes' (vós amastes)."
        ),
        # Q36 (D)
        (
            "Em relação ao particípio dos verbos 'imprimir' e 'eleger', o que significa dizer que são verbos abundantes?",
            [
                "Que possuem apenas uma conjugação e não aceitam pronomes.",
                "Que não podem ser conjugados na primeira pessoa do singular.",
                "Que possuem três radicais diferentes na mesma frase.",
                "Que possuem duas formas de particípio válidas: uma regular em -do (imprimido, elegido) e outra curta/irregular (impresso, eleito).",
                "Que exigem hífen antes de qualquer desinência de tempo."
            ],
            "Verbos abundantes apresentam duas formas de particípio equivalentes: regular (ter/haver imprimido) e irregular (ser/estar impresso)."
        ),
        # Q37 (E)
        (
            "Na fábula, lemos: 'A tartaruga caminhava vagarosamente enquanto a lebre dormia sob a árvore'. Qual é o papel discursivo do pretérito imperfeito nessa passagem?",
            [
                "Informar que a corrida terminou em empate no mesmo minuto.",
                "Emitir uma ordem para que os animais da floresta corram mais rápido.",
                "Expressar dúvida se a lebre realmente adormeceu durante a prova.",
                "Marcar que a narrativa pertence a um texto de divulgação científica.",
                "Descrever duas ações simultâneas e durativas que compõem o cenário antes do desfecho da história."
            ],
            "O pretérito imperfeito desenha a simultaneidade contínua das ações das personagens no segundo plano descritivo."
        ),
        # Q38 (A)
        (
            "Qual das frases a seguir apresenta a forma correta do imperativo negativo com o pronome 'você'?",
            [
                "Não desista agora, continue tentando com coragem!",
                "Não desistes do teu trabalho de ciências!",
                "Não desistais da tarefa de redação da turma!",
                "Não desistiu dos colegas na hora do jogo!",
                "Não desistirá perante as dificuldades escolares!"
            ],
            "O imperativo negativo de 'você' deriva do presente do subjuntivo: 'que você não desista' -> 'Não desista!'."
        ),
        # Q39 (B)
        (
            "Na oração 'O menino tinha dito a verdade ao professor', qual forma verbal substitui com exatidão a locução 'tinha dito' no pretérito mais-que-perfeito simples?",
            [
                "Dizia.",
                "Dissera.",
                "Diria.",
                "Dirá.",
                "Disserte."
            ],
            "A forma simples do pretérito mais-que-perfeito correspondente à locução 'tinha dito' é 'dissera'."
        ),
        # Q40 (C)
        (
            "Considere a oração: 'Amanheceu chovendo na serra gaúcha'. Como se classifica o verbo 'amanhecer' no contexto?",
            [
                "Verbo de ação deliberada executada por um agente pessoal.",
                "Verbo de ligação que atribui uma qualidade à serra.",
                "Verbo impessoal que exprime fenômeno da natureza, conjugado na 3ª pessoa do singular.",
                "Verbo transitivo direto e indireto com dois objetos.",
                "Verbo no modo subjuntivo de hipótese climática."
            ],
            "Verbos que expressam fenômenos meteorológicos (amanhecer, chover, nevar) são impessoais e flexionam na 3ª pessoa singular."
        ),
    ]

    q_data_dif = [
        # Q41 (A)
        (
            "Analise a estrutura mórfica do verbo 'cantávamos': como se segmentam seus elementos e qual é a função exata de cada morfema?",
            [
                "Cant- (radical lexical) + -á- (vogal temática de 1ª conj.) + -va- (DMT de pretérito imperfeito do indicativo) + -mos (DNP de 1ª pessoa do plural).",
                "Cantá- (radical puro) + -va- (vogal de ligação) + -mos (desinência de gênero masculino plural).",
                "Cant- (prefixo) + -ávamo- (tema regular) + -s (desinência de número do substantivo).",
                "Canta- (verbo defectivo) + -va- (adjetivo temporal) + -mos (pronome oblíquo enclítico).",
                "Cant- (tema primitivo) + -á- (desinência modo-temporal) + -vamos (verbo auxiliar de movimento)."
            ],
            "Alternativa (A).",
            "Identificar: cant- (radical com o núcleo semântico) e -á- (vogal temática que compõe o tema canta-).",
            "Identificar: -va- (desinência modo-temporal do pretérito imperfeito) e -mos (desinência número-pessoal de 1ª pessoa plural)."
        ),
        # Q42 (B)
        (
            "Analise o conto: 'A noite caía fria sobre a cidade. As ruas estavam desertas. De repente, a porta abriu-se e o detetive entrou.'. Como se dá a articulação entre os pretéritos nessa narrativa (Habilidade `EF06LP05`)?",
            [
                "Todos os verbos desempenham o mesmo papel de fazer o enredo saltar para o final.",
                "'Caía' e 'estavam' (imperfeito) constroem o plano de fundo descritivo; 'abriu-se' e 'entrou' (perfeito) deflagram as ações de primeiro plano que movimentam o enredo.",
                "'Caía' é uma ação futura e 'entrou' expressa uma dúvida subjetiva do narrador.",
                "O texto comete uma falha temporal ao alternar tempos verbais diferentes em um mesmo parágrafo.",
                "Os quatro verbos pertencem ao modo subjuntivo e expressam desejos dos personagens."
            ],
            "Alternativa (B).",
            "Mapear 'caía' e 'estavam': pretérito imperfeito estabelecendo a atmosfera estática e descritiva de segundo plano.",
            "Mapear 'abriu-se' e 'entrou': pretérito perfeito marcando eventos dinâmicos e cronológicos que fazem a história avançar."
        ),
        # Q43 (C)
        (
            "Considere as frases: I. 'Se ele vier, avise-me'. II. 'Se ele viesse, eu ficaria feliz'. III. 'Quando ele vier, começaremos'. Quais modos e correlações temporais estão gramaticalmente corretos?",
            [
                "Apenas a correlação da frase I é aceita pela norma culta.",
                "Apenas as frases I e II apresentam correlação correta de tempos.",
                "Todas as frases I, II e III exibem correlação temporal e modal impecável entre orações.",
                "A frase III possui erro, pois o futuro do subjuntivo não aceita oração temporal.",
                "A frase II deveria ser escrita com o verbo no pretérito perfeito do indicativo."
            ],
            "Alternativa (C).",
            "Validar I (futuro do subjuntivo + imperativo afirmativo) e II (imperfeito do subjuntivo + futuro do pretérito).",
            "Confirmar III (futuro do subjuntivo com 'quando' + futuro do presente na oração principal), validando o trio."
        ),
        # Q44 (D)
        (
            "Observe as formas verbais 'chegado' e 'entregue' em: 'O entregador havia chegado' e 'A encomenda foi entregue'. Como se explica a abundância dos particípios?",
            [
                "Ambos os verbos possuem apenas uma forma válida no dicionário oficial.",
                "Chegado é uma forma arcaica que foi abolida pelo Novo Acordo Ortográfico.",
                "Entregue só pode ser utilizado quando a oração estiver na voz ativa.",
                "Verbos abundantes admitem particípio regular com ter/haver (havia chegado) e irregular com ser/estar (foi entregue).",
                "Trata-se de adjetivos pátrios que mudaram de classe gramatical por derivação imprópria."
            ],
            "Alternativa (D).",
            "Reconhecer que verbos com duplo particípio usam a forma regular (-do) com os auxiliares 'ter' e 'haver'.",
            "Constatar que a forma irregular/curta (entregue, pago, ganho) associa-se preferencialmente aos auxiliares 'ser' e 'estar'."
        ),
        # Q45 (E)
        (
            "Na oração 'Ele falara a verdade antes de o julgamento começar', como se interpreta a atitude temporal de 'falara' perante os demais fatos?",
            [
                "Indica uma ação que vai acontecer no próximo século.",
                "Expressa um desejo de que o julgamento termine rapidamente.",
                "Revela um comando direcionado ao juiz do tribunal.",
                "Indica uma hipótese condicionada a novos depoimentos.",
                "Expressa um fato pretérito concluído com anterioridade em relação ao início do julgamento (pretérito mais-que-perfeito simples)."
            ],
            "Alternativa (E).",
            "Identificar a desinência '-ra' indicadora do pretérito mais-que-perfeito simples do modo indicativo.",
            "Reconhecer sua função de anterioridade cronológica relativa: o ato de falar precedeu o início do processo judicial."
        ),
        # Q46 (B)
        (
            "Dadas as formas verbais: 1. 'Parta!'; 2. 'Partamos!'; 3. 'Não partas!'. Como se dá a derivação do Modo Imperativo a partir do Presente do Subjuntivo?",
            [
                "O imperativo não possui nenhuma relação com os tempos do subjuntivo.",
                "O imperativo negativo e as 3ªs pessoas do imperativo afirmativo (você/vocês) derivam integralmente do presente do subjuntivo sem alterações.",
                "Todas as formas do imperativo afirmativo são copiadas do pretérito perfeito do indicativo.",
                "O imperativo negativo é formado pela adição do sufixo -ndo ao particípio.",
                "A derivação do imperativo ocorre apenas nos verbos da primeira conjugação."
            ],
            "Alternativa (B).",
            "Lembrar a regra de formação: o imperativo negativo é cópia fiel e completa do presente do subjuntivo antecedido de 'não'.",
            "Notar que no afirmativo, 'você', 'nós' e 'vocês' também derivam diretamente do presente do subjuntivo."
        ),
        # Q47 (C)
        (
            "Em relação ao verbo 'haver' na frase 'Havia muitas pessoas na fila do teatro', por que é incorreto dizer 'Haviam muitas pessoas'?",
            [
                "Porque o sujeito é a palavra pessoas que está no plural.",
                "Porque teatro é um substantivo próprio que exige verbo no singular.",
                "Porque no sentido de existir ou ocorrer, o verbo 'haver' é impessoal, não tem sujeito e fica obrigatoriamente na 3ª pessoa do singular.",
                "Porque o pretérito imperfeito não admite concordância com pronomes retos.",
                "Porque o verbo haver só pode ser flexionado na voz passiva sintética."
            ],
            "Alternativa (C).",
            "Compreender a regra de impessoalidade: no sentido de 'existir' ou 'acontecer', o verbo haver não admite sujeito.",
            "Concluir que 'muitas pessoas' funciona como objeto direto, devendo o verbo permanecer na 3ª pessoa do singular (havia)."
        ),
        # Q48 (D)
        (
            "Considere o período: 'Ao amanhecer, os viajantes retomaram a marcha'. Qual é o papel da forma nominal 'ao amanhecer' na estruturação do período?",
            [
                "Funciona como oração subordinada adjetiva explicativa.",
                "Atua como predicativo do sujeito composto dos viajantes.",
                "É um aposto resumidor com valor de pronome relativo.",
                "Estrutura uma construção com verbo no infinitivo que expressa circunstância temporal, equivalendo a 'Quando amanheceu'.",
                "Trata-se de um gerúndio abreviado por economia de letras."
            ],
            "Alternativa (D).",
            "Examinar a construção 'preposição a + artigo o + infinitivo amanhecer'.",
            "Constatar que se trata de uma construção com o verbo no infinitivo que expressa a circunstância temporal do evento principal."
        ),
        # Q49 (E)
        (
            "Na frase 'Se ele comprasse o ingresso com antecedência, não ficaria de fora', como se justifica o uso da correlação modo-temporal?",
            [
                "Comprasse é imperfeito do indicativo e ficaria é presente do subjuntivo.",
                "Comprasse é imperativo afirmativo e ficaria é particípio regular.",
                "Ambos os verbos estão flexionados no futuro do presente de certeza.",
                "Trata-se de uma oração subordinada causal sem marca de condição.",
                "O pretérito imperfeito do subjuntivo ('comprasse') introduz a hipótese irreal no passado, conectando-se ao futuro do pretérito ('ficaria') que expressa a consequência provável."
            ],
            "Alternativa (E).",
            "Identificar a desinência '-sse' que estabelece a premissa condicional hipotética no subjuntivo.",
            "Associar a consequência direta no futuro do pretérito do indicativo ('-ria'), consagrando a harmonia modal da norma padrão."
        ),
        # Q50 (A)
        (
            "Analise a concordância do particípio em: 1. 'Elas tinham chegado cedo'; 2. 'As cartas foram assinadas pela diretora'. Por que em 1 o particípio não variou e em 2 ele variou?",
            [
                "Nos tempos compostos ativos com ter/haver o particípio é invariável; na voz passiva com ser/estar o particípio concorda em gênero e número com o sujeito (cartas assinadas).",
                "Porque chegado é um verbo intransitivo que não tem feminino.",
                "Porque assinadas é uma palavra de 1ª conjugação com vogal aberta.",
                "Porque a frase 1 possui um erro gramatical que deveria ser 'tinham chegadas'.",
                "Porque o verbo ser proíbe qualquer tipo de concordância de gênero."
            ],
            "Alternativa (A).",
            "Verificar a regra dos tempos compostos ativos (ter/haver + particípio): o particípio é rígido e invariável (tinham chegado).",
            "Verificar a voz passiva analítica (ser + particípio): o particípio funciona como adjetivo e concorda com o sujeito paciente (cartas assinadas)."
        ),
        # Q51 (C)
        (
            "Considere a fala de uma notícia: 'O presidente viaja amanhã para Brasília, onde participa de reunião com governadores'. Qual é o efeito expressivo do uso do presente do indicativo para indicar fatos futuros?",
            [
                "Gera confusão temporal e impede os leitores de saberem a data real do evento.",
                "Demonstra que o jornalista não sabe conjugar verbos no futuro do presente.",
                "Confere maior dinamismo, proximidade e certeza ao acontecimento futuro planejado.",
                "Indica que a viagem já foi cancelada por motivos de força maior.",
                "Transforma a notícia em um conto de ficção científica futurista."
            ],
            "Alternativa (C).",
            "Observar que os adjuntos 'amanhã' situam o fato no futuro, mas os verbos estão no presente ('viaja', 'participa').",
            "Reconhecer que o presente pró-futuro aproxima o acontecimento do leitor, transmitindo a sensação de agenda confirmada e certa."
        ),
        # Q52 (D)
        (
            "Em relação ao verbo 'fazer' na indicação de tempo decorrido em 'Faz três anos que não vejo meu primo', por que é incorreto dizer 'Fazem três anos'?",
            [
                "Porque anos é uma palavra proparoxítona que exige o singular.",
                "Porque primo é o sujeito da oração que manda no verbo fazer.",
                "Porque a preposição que impede a flexão de plural do verbo.",
                "Porque indicando tempo decorrido o verbo 'fazer' é impessoal, não possui sujeito e deve permanecer na 3ª pessoa do singular.",
                "Porque o tempo decorrido pertence ao modo subjuntivo de dúvida."
            ],
            "Alternativa (D).",
            "Lembrar a regra dos verbos impessoais: 'fazer' com sentido de tempo cronológico transcorrido não tem sujeito.",
            "Concluir que sem sujeito para concordar, o verbo é grafado e pronunciado invariavelmente na 3ª pessoa do singular: 'Faz três anos'."
        ),
        # Q53 (E)
        (
            "Observe as formas 'cantemos' e 'cantais'. Como se explica a formação do imperativo afirmativo da 2ª pessoa do plural (vós)?",
            [
                "Deriva do presente do subjuntivo com acréscimo da letra S.",
                "Deriva do pretérito perfeito com eliminação do radical.",
                "Copia o infinitivo pessoal com desinência de gerúndio.",
                "É idêntico à forma da 1ª pessoa do plural com troca de vogal.",
                "Deriva do presente do indicativo ('vós cantais') mediante a simples eliminação da desinência final -s ('cantai vós')."
            ],
            "Alternativa (E).",
            "Recordar a fórmula clássica de formação do imperativo afirmativo para 'tu' e 'vós'.",
            "Constatar que tu e vós derivam do presente do indicativo suprimindo-se a letra '-s' final: cantas -> canta tu; cantais -> cantai vós."
        ),
        # Q54 (A)
        (
            "Na oração 'Ele teria viajado se não tivesse perdido o passaporte', quais são os papéis das formas 'teria viajado' e 'tivesse perdido'?",
            [
                "'Teria viajado' é o futuro do pretérito composto (consequência irreal); 'tivesse perdido' é o pretérito mais-que-perfeito do subjuntivo (condição passada não realizada).",
                "Ambos são verbos no presente do indicativo com função contínua.",
                "'Teria viajado' é uma ordem militar e 'tivesse perdido' é um pedido de socorro.",
                "Ambos são particípios duplos de verbos abundantes em oração concessiva.",
                "Trata-se de formas nominais de gerúndio que indicam ações em andamento."
            ],
            "Alternativa (A).",
            "Mapear 'tivesse perdido': pretérito mais-que-perfeito do subjuntivo, situando a condição irreal no tempo pretérito.",
            "Mapear 'teria viajado': futuro do pretérito composto do indicativo, expressando a consequência hipotética frustrada."
        ),
        # Q55 (B)
        (
            "Analise o trecho literário: 'O sol brilhava no horizonte. Uma brisa suave agitava as folhas secas. De repente, um tiro ecoou na floresta.'. Qual elemento marca a virada do enredo?",
            [
                "O verbo brilhava, por descrever a força da luz solar pela manhã.",
                "A passagem do pretérito imperfeito ('brilhava', 'agitava') para o pretérito perfeito ('ecoou'), que introduz a ruptura e o clímax da narrativa.",
                "O adjetivo secas, que avisa os animais sobre o perigo de queimadas.",
                "O uso de verbos no infinitivo impessoal em toda a cena.",
                "A presença do ponto de exclamação que encerra o período descritivo."
            ],
            "Alternativa (B).",
            "Perceber a quebra temporal: após a descrição tranquila e contínua em pretérito imperfeito, surge o marcador 'De repente'.",
            "Identificar que o pretérito perfeito 'ecoou' corta a continuidade e dispara o evento crucial (virada narrativa)."
        ),
        # Q56 (D)
        (
            "Em relação à frase 'Quando nós quisermos sair, avisaremos a coordenação', como se classifica a forma 'quisermos'?",
            [
                "Pretérito imperfeito do subjuntivo com sufixo -sse.",
                "Presente do indicativo irregular da 1ª pessoa plural.",
                "Infinitivo pessoal de verbo transitivo direto.",
                "Futuro do subjuntivo do verbo querer, marcando uma hipótese no tempo futuro subordinada a 'quando'.",
                "Imperativo afirmativo coletivo de saída."
            ],
            "Alternativa (D).",
            "Identificar a conjunção temporal 'quando' regendo a forma verbal com terminação '-mos'.",
            "Reconhecer que se trata do futuro do subjuntivo do verbo irregular 'querer' (quando eu quiser, quando nós quisermos)."
        ),
        # Q57 (E)
        (
            "Qual das opções abaixo apresenta um verbo defectivo (que não possui todas as formas de conjugação no paradigma oficial)?",
            [
                "Cantar.",
                "Vender.",
                "Partir.",
                "Estudar.",
                "Falir (no presente do indicativo não possui as formas eu fales, tu fales, ele fale)."
            ],
            "Alternativa (E).",
            "Relembrar a definição de verbo defectivo: verbo que carece de flexão em certas pessoas, tempos ou modos.",
            "Confirmar que 'falir' não se conjuga nas primeiras pessoas do presente do indicativo (não existe 'eu falo' para falir)."
        ),
        # Q58 (A)
        (
            "Na frase 'Eles se entreolharam assustados com o barulho', que valor semântico a forma verbal pronominal assume?",
            [
                "Valor reflexivo recíproco, indicando que a ação de olhar ocorreu mutuamente de um para o outro.",
                "Ação passiva analítica executada por um agente externo oculto.",
                "Fenômeno meteorológico de escuridão repentina na casa.",
                "Ordem imperativa dirigida aos vizinhos do prédio.",
                "Processo derivacional por composição justaposta de verbos."
            ],
            "Alternativa (A).",
            "Identificar o prefixo 'entre-' associado ao pronome oblíquo 'se' na conjugação do verbo.",
            "Reconhecer que a reciprocidade ocorre quando dois sujeitos praticam e recebem a ação mutuamente (olharam-se mutuamente)."
        ),
        # Q59 (B)
        (
            "Considere o enunciado: 'Ao terminar a prova, entregue a folha de respostas'. Como podemos reescrever a expressão com o verbo desenvolvido?",
            [
                "Desde que termine a prova, entregue a folha.",
                "Quando você terminar a prova, entregue a folha de respostas.",
                "Para que terminasse a prova, entregou a folha.",
                "Embora termine a prova, entregue a folha.",
                "À medida que terminava a prova, entregava a folha."
            ],
            "Alternativa (B).",
            "Substituir a preposição temporal 'ao' pela conjunção subordinativa temporal correspondente 'quando'.",
            "Conjugar o verbo no futuro do subjuntivo adequado ao contexto instrucional: 'Quando você terminar'."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa com máxima precisão o papel do verbo e de suas flexões na construção de sentidos para estudantes do 6º ano?",
            [
                "O verbo serve unicamente para preencher tabelas de conjugação em testes de memorização mecânica.",
                "Os tempos verbais não influenciam na leitura de contos nem na redação de textos opinativos.",
                "O verbo é o núcleo da oração, situando as ações no tempo e atitudes de certeza ou dúvida, sendo a alternância entre pretéritos a chave mestra para a progressão e o cenário narrativo.",
                "O estudo dos verbos elimina a necessidade de compreender os substantivos e pronomes no texto.",
                "Todas as orações da língua portuguesa exigem obrigatoriamente verbos no modo imperativo."
            ],
            "Alternativa (C).",
            "Sintetizar o papel do verbo como motor predicativo da oração e âncora da temporalidade do discurso.",
            "Reconhecer que a consciência dos modos e a maestria no manejo dos pretéritos garantem a fluência narrativa e a precisão interpretativa."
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

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF06LP05 | dificuldade: {dif} | objeto: morfologia-verbos-tempos-modos -->\n"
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
- NEVES, Maria Helena de Moura. **Gramática de Usos do Português**. 2. ed. São Paulo: Editora Unesp, 2011.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

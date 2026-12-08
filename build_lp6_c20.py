# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos do Capítulo 20 de Língua Portuguesa - 6º Ano:
Objeto: Poesia e Recursos Estéticos: Formas Fixas (Soneto e Haicai), Versos Livres, Ritmo, Métrica e Figuras de Linguagem
Habilidades: EF67LP32, EF69LP48, EF69LP50, EF69LP54
Gabarito balanceado: exatas 12 A, 12 B, 12 C, 12 D, 12 E (total 60).
"""

import sys

DEST_FILE = "content/fundamental-2/6-ano/lingua-portuguesa/cap-20-poesia-formas-fixas-versos-livres-figuras/ebooks/ef67lp32-ef69lp48-poesia-figuras-linguagem-exercicios.md"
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
série: "6º Ano"
disciplina: "Língua Portuguesa"
unidade_temática: "Campo Artístico-Literário"
objeto_de_conhecimento: "Poesia e Recursos Estéticos: Formas Fixas (Soneto e Haicai), Versos Livres, Ritmo, Métrica e Figuras de Linguagem"
habilidades: "EF67LP32, EF69LP48, EF69LP50, EF69LP54"
ebook_fonte: "ef67lp32-ef69lp48-poesia-figuras-linguagem.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: Poesia, Formas Fixas, Versos Livres e Figuras de Linguagem

## Nível Básico (Questões 01 a 20)

"""

    q_data_basico = [
        # Q01 (A)
        (
            "Qual é a diferença essencial entre o conceito de poema e o conceito de poesia?",
            [
                "O poema é o objeto físico estruturado em versos; a poesia é a qualidade estética e emotiva da arte.",
                "O poema só pode ser escrito por crianças e a poesia é exclusividade de professores universitários.",
                "O poema fala de matemática e a poesia ensina apenas regras de pontuação gramatical.",
                "Não existe nenhuma diferença real, sendo termos rigorosamente sinônimos na teoria literária.",
                "A poesia só existe quando há rimas perfeitas e o poema dispensa o uso de palavras escritas."
            ],
            "O poema é a forma textual concreta em versos; a poesia é o sentimento estético que pode habitar qualquer arte."
        ),
        # Q02 (B)
        (
            "Em relação à voz que se expressa em um poema, o que é o eu lírico?",
            [
                "A pessoa física e real do autor com seus dados cadastrais registrados em cartório.",
                "A voz ficcional e subjetiva criada pelo poeta para enunciar os sentimentos e emoções no texto.",
                "O revisor ortográfico que corrige os erros de digitação antes da impressão gráfica.",
                "O narrador observador em terceira pessoa de contos tradicionais de suspense policial.",
                "O leitor anônimo que adquire o livro em livrarias do centro comercial da cidade."
            ],
            "O eu lírico é a entidade poética enunciadora inventada dentro do poema, distinta da biografia real do autor."
        ),
        # Q03 (C)
        (
            "O que representa cada linha melódica individual chamada de verso na escrita literária?",
            [
                "O parágrafo longo com mais de dez linhas de prosa explicativa contínua.",
                "O título impresso em letras maiúsculas no topo da folha da revista.",
                "Cada uma das linhas melódicas individuais que integram o poema.",
                "A capa de papelão que protege as páginas internas da obra literária.",
                "O índice de matérias que indica as páginas de estudo da disciplina."
            ],
            "O verso é a linha individual da composição poética que possui ritmo, melodia e cadência própria."
        ),
        # Q04 (D)
        (
            "Qual é o significado de estrofe na arquitetura e agrupamento dos blocos de um poema?",
            [
                "O conjunto de todas as notas fiscais emitidas pela gráfica da editora.",
                "Uma frase interrogativa direta que encerra o capítulo de um romance longo.",
                "A folha transparente utilizada para proteger as ilustrações coloridas.",
                "O agrupamento harmônico de versos separado de outro bloco por um espaço em branco.",
                "O prefácio escrito por um historiador renomado para apresentar o autor."
            ],
            "A estrofe constitui o bloco de versos agrupados, funcionando como uma unidade de sentido e ritmo."
        ),
        # Q05 (E)
        (
            "Como se denomina tecnicamente uma estrofe composta por exatamente três versos?",
            [
                "Monóstico.",
                "Dístico.",
                "Quarteto.",
                "Sextilha.",
                "Terceto."
            ],
            "Na nomenclatura tradicional da versificação, a estrofe de três versos chama-se terceto."
        ),
        # Q06 (B)
        (
            "Qual é o nome atribuído à estrofe clássica formada por quatro versos?",
            [
                "Oitava lírica.",
                "Quarteto ou quadra.",
                "Décima de repente.",
                "Terceto de soneto.",
                "Dístico de provérbio."
            ],
            "A estrofe de quatro versos é universalmente designada como quarteto ou quadra."
        ),
        # Q07 (C)
        (
            "Na literatura de cordel brasileira, qual estrofe de seis versos é a mais tradicional?",
            [
                "O soneto italiano.",
                "O haicai de outono.",
                "A sextilha popular.",
                "O dístico rimado.",
                "O monóstico isolado."
            ],
            "A sextilha de redondilhas maiores é a estrutura mais consagrada nos folhetos de cordel nordestino."
        ),
        # Q08 (D)
        (
            "Na análise formal dos versos, qual é o papel desempenhado pela métrica tradicional?",
            [
                "A quantidade de páginas numeradas que compõem a edição de colecionador.",
                "O peso físico em gramas do papel utilizado na impressão da capa.",
                "O preço em moeda nacional cobrado para comprar o livro na feira literária.",
                "A medida sonora da extensão dos versos calculada pela contagem de suas sílabas poéticas.",
                "A distância em milímetros entre as margens laterais da folha de papel."
            ],
            "A métrica estuda a extensão sonora regular dos versos a partir da contagem de suas sílabas poéticas."
        ),
        # Q09 (E)
        (
            "Na técnica da escansão poética, onde se encerra compulsoriamente a contagem das sílabas?",
            [
                "Na primeira letra maiúscula que inicia a frase do verso.",
                "No último sinal de pontuação colocado pelo autor na margem direita.",
                "Na sílaba átona mais fraca localizada no meio da palavra inicial.",
                "Na contagem de todas as letras do alfabeto escritas na linha.",
                "Na última sílaba tônica da palavra final do verso, descartando as átonas posteriores."
            ],
            "A escansão para rigorosamente na última sílaba tônica do verso; sílabas posteriores fracas não contam."
        ),
        # Q10 (A)
        (
            "Como se chama o fenômeno rítmico no qual a vogal final de uma palavra se funde à vogal inicial seguinte?",
            [
                "Elisão poética ou sinalefa.",
                "Erro de concordância nominal.",
                "Substantivação imprópria.",
                "Parônimo fonético.",
                "Aliteração consonantal."
            ],
            "A elisão ou sinalefa une vogais átonas contíguas em uma única emissão de voz na leitura rítmica do verso."
        ),
        # Q11 (C)
        (
            "Qual verso tradicional da língua portuguesa possui exatamente sete sílabas poéticas?",
            [
                "O alexandrino solene.",
                "O decassílabo nobre.",
                "A redondilha maior.",
                "A redondilha menor.",
                "O verso livre moderno."
            ],
            "A redondilha maior (verso heptassílabo) possui 7 sílabas poéticas e comanda o ritmo popular brasileiro."
        ),
        # Q12 (D)
        (
            "Quantas sílabas poéticas compõem o verso denominado decassílabo?",
            [
                "Cinco sílabas métricas.",
                "Sete sílabas métricas.",
                "Doze sílabas métricas.",
                "Dez sílabas métricas.",
                "Quatorze sílabas métricas."
            ],
            "O decassílabo mede exatamente 10 sílabas poéticas, sendo a métrica nobre de Camões e dos sonetos clássicos."
        ),
        # Q13 (E)
        (
            "Em relação à sonoridade dos versos, como se define a rima na poesia?",
            [
                "A repetição de regras de pontuação na primeira coluna do texto.",
                "A tradução de palavras estrangeiras para a língua portuguesa oficial.",
                "O desenho de ilustrações coloridas ao redor das margens da página.",
                "O uso de termos científicos difíceis para demonstrar erudição acadêmica.",
                "A semelhança ou identidade de sons sonoros a partir da vogal tônica final dos versos."
            ],
            "A rima é a harmonia acústica produzida pela coincidência de sons finais entre dois ou mais versos."
        ),
        # Q14 (A)
        (
            "Qual esquema de rimas representa a disposição alternada ou cruzada em uma quadra?",
            [
                "Esquema ABAB.",
                "Esquema AABB.",
                "Esquema ABBA.",
                "Esquema AAAA.",
                "Esquema ABCD."
            ],
            "Nas rimas alternadas (ABAB), o 1º verso rima com o 3º e o 2º verso rima com o 4º."
        ),
        # Q15 (B)
        (
            "Quando os versos de uma quadra rimam no modelo AABB, como essas rimas são chamadas?",
            [
                "Rimas cruzadas ou alternadas.",
                "Rimas emparelhadas ou paralelas.",
                "Rimas opostas ou interpoladas.",
                "Rimas brancas ou soltas.",
                "Rimas raras ou preciosas."
            ],
            "Rimas emparelhadas sucedem-se aos pares de dois em dois (AABB)."
        ),
        # Q16 (D)
        (
            "Como são denominados os versos que possuem métrica regular mas não utilizam rimas sonoras?",
            [
                "Versos livres contemporâneos.",
                "Versos quebrados populares.",
                "Versos rimados imperfeitos.",
                "Versos brancos ou soltos.",
                "Versos decassílabos épicos."
            ],
            "Versos brancos mantêm a regularidade métrica (ex: todos decassílabos), porém não utilizam rimas sonoras."
        ),
        # Q17 (E)
        (
            "O que caracteriza formalmente os versos livres na poesia moderna?",
            [
                "A obrigatoriedade de terem doze sílabas poéticas em todas as estrofes.",
                "A exigência de rimarem apenas com palavras iniciadas pela letra Z.",
                "A proibição do uso de metáforas e comparações líricas em suas linhas.",
                "O dever de seguirem a métrica fixa do soneto petrarquiano da idade média.",
                "A ausência de métrica fixa predeterminada e de rimas obrigatórias no poema."
            ],
            "Versos livres conferem liberdade de extensão e sonoridade, construindo o ritmo por pausas e repetições."
        ),
        # Q18 (A)
        (
            "Qual é a estrutura estrófica e a quantidade de versos do soneto clássico?",
            [
                "Exatamente 14 versos distribuídos em dois quartetos e dois tercetos (4-4-3-3).",
                "Exatamente 10 versos distribuídos em duas quintilhas com rimas ricas.",
                "Exatamente 12 versos organizados em três quadras de redondilhas menores.",
                "Exatamente 17 versos dispostos em uma estrofe única de versos livres.",
                "Exatamente 8 versos agrupados em duas quadras sem nenhuma rima sonora."
            ],
            "O soneto compõe-se de 14 versos rigorosamente divididos em 4 estrofes: dois quartetos e dois tercetos."
        ),
        # Q19 (B)
        (
            "Quantos versos possui a forma poética tradicional japonesa denominada haicai?",
            [
                "Exatamente um verso longo e contínuo.",
                "Exatamente três versos com dezessete sílabas poéticas.",
                "Exatamente quatro versos em rimas emparelhadas.",
                "Exatamente seis versos de literatura de cordel.",
                "Exatamente quatorze versos com chave de ouro final."
            ],
            "O haicai compõe-se de 3 versos com métrica clássica 5-7-5 (totalizando 17 sílabas poéticas)."
        ),
        # Q20 (C)
        (
            "O que é o 'kigo' presente tradicionalmente nos poemas do gênero haicai?",
            [
                "A assinatura oficial do imperador do país de origem.",
                "O valor financeiro da folha de papel de arroz utilizada.",
                "Uma palavra ou imagem que evoca uma das quatro estações do ano.",
                "O nome do instrumento musical que acompanha a leitura em voz alta.",
                "Uma fórmula matemática que calcula a velocidade do vento nas montanhas."
            ],
            "O kigo ancora o haicai na natureza viva, evocando a atmosfera de uma estação (primavera, verão, outono ou inverno)."
        )
    ]

    q_data_inter = [
        # Q21 (D)
        (
            "O que representa a célebre 'Chave de Ouro' no encerramento de um soneto clássico?",
            [
                "Uma joia material dourada que o autor recebe como premiação em dinheiro.",
                "A primeira palavra do primeiro quarteto que resume o tema do poema.",
                "Um desenho de metal colocado na contracapa do livro de poesias líricas.",
                "O verso conclusivo brilhante do último terceto que arremata com surpresa a ideia poética.",
                "A dedicatória impressa no rodapé da página em homenagem aos familiares do poeta."
            ],
            "A chave de ouro fecha o soneto com grande impacto reflexivo e beleza conclusiva impecável."
        ),
        # Q22 (E)
        (
            "Identifique a opção que expressa uma metáfora poética autêntica:",
            [
                "O atleta corria veloz como um leopardo faminto pelas planícies abertas.",
                "A casa de praia parecia muito acolhedora sob a luz da manhã ensolarada.",
                "O garoto estava tão cansado quanto um viajante de deserto sem água.",
                "As nuvens do céu estavam brancas feito flocos de algodão colhidos no pomar.",
                "Aquele olhar luminoso é um punhal de gelo cravado na memória da minha saudade."
            ],
            "A metáfora opera por comparação direta e abreviada ('olhar é um punhal'), dispensando o termo conectivo."
        ),
        # Q23 (A)
        (
            "Qual das frases poéticas abaixo apresenta uma figura de linguagem do tipo comparação (símile)?",
            [
                "O riacho sussurrava pelas pedras do vale manso feito uma criança que adormece.",
                "Os meus pensamentos são folhas secas dispersas pela ventania do fim de tarde.",
                "A tempestade furiosa devorou todas as esperanças dos marinheiros no navio.",
                "Li o autor consagrado de capa a capa durante as três semanas das minhas férias.",
                "Chorei oceanos de lágrimas sentidas ao me despedir da minha terra querida."
            ],
            "A presença do conectivo comparativo explícito ('feito uma criança') caracteriza formalmente a comparação."
        ),
        # Q24 (B)
        (
            "Na estrofe 'A velha árvore do pomar estendia os braços cansados e suplicava chuva aos céus', que recurso se destaca?",
            [
                "Metonímia por troca de autor pela obra literária lida.",
                "Personificação ou prosopopeia, atribuindo gestos e súplicas humanas ao vegetal.",
                "Hipérbole exagerada com números matemáticos de proporção cósmica.",
                "Onomatopeia que imita o ruído mecânico de motores de veículos na estrada.",
                "Antítese que opõe palavras antagônicas em uma mesma oração gramatical."
            ],
            "Atribuir braços, cansaço e ato de suplicar a uma árvore configura personificação (prosopopeia)."
        ),
        # Q25 (C)
        (
            "Em 'A cidade inteira aplaudiu comovida a apresentação dos jovens músicos', que tipo de metonímia ocorreu?",
            [
                "O efeito pela causa geradora da alegria geral.",
                "A matéria-prima em lugar do objeto manufaturado.",
                "O continente (cidade) pelo conteúdo humano (os habitantes e moradores).",
                "A parte pela totalidade das construções arquitetônicas.",
                "O inventor em lugar do invento eletrônico moderno."
            ],
            "Empregar 'a cidade' para designar 'os moradores da cidade' é a metonímia clássica do continente pelo conteúdo."
        ),
        # Q26 (D)
        (
            "Considere o verso: 'Senti o perfume doce e aveludado daquela voz que cantava ao longe'. Que figura lírica sensorial se manifesta?",
            [
                "Paradoxo inconciliável que rompe as convenções do bom senso gramatical.",
                "Hipérbole com exagero dramático desprovido de fundamento biológico.",
                "Aliteração que repete sons consonantais da letra K em palavras contíguas.",
                "Sinestesia, mesclando canais sensoriais de olfato (perfume), paladar (doce), tato (aveludado) e audição (voz).",
                "Onomatopeia que reproduz barulhos mecânicos de trens em movimento nos trilhos."
            ],
            "A sinestesia cruza diferentes campos da percepção sensorial humana na composição de uma mesma imagem lírica."
        ),
        # Q27 (E)
        (
            "Nos versos de Cruz e Sousa: 'Vozes veladas, veludosas vozes, / Volúpias dos violões, vozes veladas', qual efeito sonoro predomina?",
            [
                "Assonância contínua da vogal nasalada em todas as palavras da linha.",
                "Onomatopeia mecânica que imita o ronco de máquinas industriais modernas.",
                "Rima rica formada exclusivamente por verbos conjugados no pretérito perfeito.",
                "Versos brancos livres sem repetição fonética perceptível na leitura em voz alta.",
                "Aliteração expressiva com a reiteração do fonema consonantal /v/, sugerindo sussurros suaves."
            ],
            "A aliteração explora a textura acústica dos fonemas consonantais repetidos, criando sonoridade sugestiva."
        ),
        # Q28 (A)
        (
            "Em qual opção poética a figura de linguagem da antítese é empregada para aproximar termos de sentidos opostos?",
            [
                "Nasce o sol no horizonte da manhã clara, mas a noite escura logo vem apagar o seu brilho.",
                "O navio singrava as ondas azuis com a serenidade de um cisne branco no lago.",
                "A ventania soprava nos pinheiros emitindo um zunido assustador nas montanhas.",
                "Comprei dez caixas de bombons artesanais para presentear meus colegas de sala de aula.",
                "A lua cheia parecia um prato de prata polida colocado sobre a toalha azul do céu."
            ],
            "A antítese coloca em contraste direto vocábulos e ideias antagônicas ('sol/manhã clara' vs 'noite escura')."
        ),
        # Q29 (B)
        (
            "Considere os versos de Camões: 'Amor é fogo que arde sem se ver; / É ferida que dói e não se sente'. Que figura expressa essa ideia que desafia a lógica?",
            [
                "Metonímia da parte tomada pelo todo territorial.",
                "Paradoxo (ou oxímoro), que une contrários inconciliáveis para expressar uma verdade profunda.",
                "Onomatopeia que imita o crepitar do fogo na lareira da sala.",
                "Comparação com o uso de conectivos gramaticais evidentes no período.",
                "Sinestesia que reúne sons de clarins e sabores de frutas tropicais."
            ],
            "O paradoxo funde proposições logicamente opostas e contraditórias, revelando a complexidade do afeto amoroso."
        ),
        # Q30 (C)
        (
            "Qual verso poético expressa um exemplo inequívoco da figura de pensamento denominada hipérbole?",
            [
                "A fonte cantava baixinho entre as pedras verdes do caminho da serra.",
                "O barco deslizava sobre as águas serenas ao entardecer ensolarado.",
                "Eu já disse um milhão de vezes que preciso do silêncio absoluto para conseguir escrever.",
                "A chuva caía mansa como uma prece nos telhados de barro das casas da vila.",
                "Li o livro inteiro na biblioteca enquanto esperava o horário das aulas de ciências."
            ],
            "A hipérbole opera por exagero desmedido e dramático ('já disse um milhão de vezes') para intensificar a expressão."
        ),
        # Q31 (D)
        (
            "Observe o verso: 'Minha terra tem palmeiras'. Quantas sílabas poéticas ele apresenta na escansão sonora correta?",
            [
                "Cinco sílabas métricas.",
                "Seis sílabas métricas.",
                "Oito sílabas métricas.",
                "Sete sílabas poéticas (redondilha maior, parando na tônica 'mei').",
                "Dez sílabas métricas decassílabas."
            ],
            "Mi-nha-ter-ra-tem-pal-MEI: 7 sílabas poéticas (a sílaba átona final 'ras' não é computada na métrica)."
        ),
        # Q32 (E)
        (
            "Como o ritmo poético é construído em um poema composto integralmente por versos livres?",
            [
                "Pela utilização obrigatória de palavras com exatamente quatro letras do alfabeto.",
                "Pela repetição compulsória da mesma frase em todos os parágrafos do texto.",
                "Pela proibição absoluta de que o poeta utilize sinais de vírgula e ponto final.",
                "Pela tradução de poemas clássicos para línguas mortas sem alterar a métrica.",
                "Pelo equilíbrio das pausas, entonações, repetições de palavras e quebras expressivas das linhas."
            ],
            "Nos versos livres, o ritmo nasce organicamente da cadência da respiração lírica, das pausas e das reiterações."
        ),
        # Q33 (A)
        (
            "O que é o fenômeno estilístico do cavalgamento métrico (enjambement) na versificação?",
            [
                "Quando o sentido gramatical de um verso transborda e se completa apenas no verso imediatamente seguinte.",
                "Quando o poema narra uma corrida de cavalos de raça disputada em hipódromos da cidade.",
                "Quando todas as palavras do poema rimam obrigatoriamente com o nome de animais domésticos.",
                "Quando o escritor monta a cavalo para entregar os manuscritos originais na gráfica.",
                "Quando um verso possui o dobro de sílabas poéticas de todos os outros da mesma estrofe."
            ],
            "O enjambement desarticula a sintaxe e o verso, gerando continuidade dinâmica e quebra de monotonia melódica."
        ),
        # Q34 (B)
        (
            "Por que um poeta idoso pode compor um poema adotando a voz lírica de uma criança de rua?",
            [
                "Porque os poetas são proibidos pela justiça de expressarem seus próprios sentimentos reais.",
                "Porque o eu lírico é uma criação artística autônoma, permitindo ao autor projetar diferentes identidades e vozes.",
                "Porque o livro só pode ser vendido nas escolas se a personagem principal tiver menos de doze anos.",
                "Porque as regras da métrica clássica não funcionam na voz de pessoas que já completaram a maioridade.",
                "Porque poemas infantis gastam menos tinta colorida durante o processo de impressão editorial."
            ],
            "A voz lírica é ficcional e empática: o artista de carne e osso transfigura-se na perspectiva poética que desejar."
        ),
        # Q35 (C)
        (
            "Qual é a característica das rimas classificadas como interpoladas ou opostas no esquema ABBA?",
            [
                "Todas as quatro linhas da estrofe terminam rigorosamente com o mesmo fonema sonoro.",
                "O primeiro verso rima com o segundo e o terceiro verso rima com o quarto de forma emparelhada.",
                "O primeiro verso rima com o quarto, envolvendo o segundo e o terceiro que rimam entre si.",
                "Nenhum verso rima com nenhum outro, constituindo uma estrofe inteira de versos brancos.",
                "As rimas só acontecem nas palavras que iniciam as orações no lado esquerdo da página."
            ],
            "Nas rimas interpoladas (ABBA), as rimas externas (A...A) abraçam e emolduram as rimas internas (B-B)."
        ),
        # Q36 (D)
        (
            "Em relação ao haicai tradicional, qual elemento assegura seu vínculo com a efemeridade da natureza?",
            [
                "A presença de rimas ricas e raras entre verbos no infinitivo impessoal.",
                "O uso de estrofes com dez versos decassílabos cantados por corais de teatro.",
                "A menção a personagens mitológicos gregos armados com espadas de ferro fundido.",
                "A concisão extrema em três versos com kigo, capturando um instante poético passageiro como um clique fotográfico.",
                "A proibição do uso de adjetivos e substantivos comuns em toda a extensão do poema."
            ],
            "O haicai é a arte da síntese e do despojamento: registra o lampejo de um momento presente na contemplação cósmica."
        ),
        # Q37 (E)
        (
            "Considere a estrofe: 'O vento uivava furioso / E a chuva tamborilava nas telhas frias'. Que figura de linguagem acústica imita ruídos naturais?",
            [
                "Hipérbole com ampliação geométrica de dados meteorológicos.",
                "Metonímia que substitui o efeito pelo instrumento causador da chuva.",
                "Paradoxo inconciliável que gera dúvidas sobre o clima do vilarejo.",
                "Sinestesia lírica que combina aromas e sensações térmicas nos versos.",
                "Onomatopeia expressiva expressa pelos verbos 'uivava' e 'tamborilava' que evocam os ruídos climáticos."
            ],
            "As palavras que mimetizam sons e barulhos materiais operam como recursos onomatopaicos no verso."
        ),
        # Q38 (A)
        (
            "Qual das opções abaixo demonstra a aplicação da figura de linguagem denominada metonímia da matéria pelo objeto?",
            [
                "Os guerreiros desembainharam o frio aço e avançaram destemidos em direção à muralha de pedra.",
                "O riacho límpido corria pelas encostas parecendo uma serpente prateada que foge do sol.",
                "A lua cheia chorava de saudade ao observar os amantes que caminhavam pela praia deserta.",
                "Comprei dez caixas de sapatos em lojas de departamentos durante a viagem de férias de inverno.",
                "Os meus sentimentos são pássaros velozes que voam livres pelo firmamento sem direção fixa."
            ],
            "Usar 'o frio aço' em vez de 'as espadas de aço' é o emprego clássico da metonímia da matéria pelo artefato."
        ),
        # Q39 (B)
        (
            "Em que consiste a figura de som denominada assonância na versificação poética?",
            [
                "Na repetição de ruídos mecânicos de trens e motores ao longo das estrofes.",
                "Na reiteração melódica intencional de sons vocálicos tônicos semelhantes em palavras próximas.",
                "Na ausência completa de pontuação gramatical nas frases que encerram o livro de poesias.",
                "No uso de palavras difíceis retiradas de dicionários antigos de latim e grego arcaico.",
                "Na exigência de que todos os versos tenham o mesmo número de letras do alfabeto."
            ],
            "A assonância trabalha a musicalidade pelas vogais tônicas reiteradas (ex: 'formas alvas, brancas, formas claras')."
        ),
        # Q40 (C)
        (
            "Por que os poetas do Modernismo brasileiro de 1922 defenderam o uso dos versos livres?",
            [
                "Porque não sabiam contar sílabas poéticas nem conheciam dicionários de rimas.",
                "Porque queriam que todas as poesias fossem impressas em papéis de jornais populares baratos.",
                "Para romper com a rigidez acadêmica formal e expressar a linguagem cotidiana, a liberdade rítmica e a identidade nacional.",
                "Para obrigar os leitores a decorarem textos longos antes das provas bimestrais escolares.",
                "Porque a legislação do país havia proibido o uso de sonetos decassílabos em livros impressos."
            ],
            "O verso livre modernista libertou a criação poética das amarras parnasianas, buscando autenticidade e coloquialismo."
        )
    ]

    q_data_dif = [
        # Q41 (D)
        (
            "Faça a escansão do célebre verso de Olavo Bilac: 'Ora (direis) ouvir estrelas! Certo'. Aplicando as regras de elisão e da tônica final, qual é a classificação métrica correta?",
            [
                "Verso em redondilha menor com cinco sílabas poéticas sem elisões sonoras.",
                "Verso alexandrino majestoso composto por doze sílabas poéticas e cesura central.",
                "Verso livre moderno sem qualquer regularidade métrica calculável pela escansão.",
                "Verso decassílabo heroico com dez sílabas poéticas, encerrando-se na tônica 'cer' de 'certo'.",
                "Verso heptassílabo de redondilha maior com sete sílabas métricas regulares."
            ],
            "Alternativa (D).",
            "Realizar a escansão sílaba por sílaba: O-ra-(di-reis)-ou-vir-es-tre-las!-CER. Contam-se 10 sílabas poéticas.",
            "Descartar a sílaba átona final 'to' da palavra paroxítona 'certo', consagrando o decassílabo nobre bilaciano."
        ),
        # Q42 (E)
        (
            "No Soneto de Fidelidade de Vinicius de Moraes, os versos finais concluem: 'Eu possa me dizer do amor (que tive): / Que não seja imortal, posto que é chama / Mas que seja infinito enquanto dure'. Que função estética e estrutural essa chave de ouro desempenha?",
            [
                "Apresenta um erro de raciocínio lógico que anula a beleza de todas as estrofes anteriores do poema.",
                "Serve apenas para completar o número de quatorze linhas exigido pelas gráficas de impressão editorial.",
                "Demonstra que o poeta não acreditava em nenhum tipo de sentimento de afeto ou amizade humana.",
                "Obriga o leitor a reler o soneto de trás para frente para entender a mensagem do eu lírico.",
                "Arremata a tese poética com um paradoxo sublime sobre a intensidade e a efemeridade do amor humano."
            ],
            "Alternativa (E).",
            "Analisar a chave de ouro conclusiva do soneto petrarquiano na lírica moderna brasileira.",
            "Reconhecer que o paradoxo 'infinito enquanto dure' redefine a eternidade não como duração cronológica, mas como intensidade vivida."
        ),
        # Q43 (A)
        (
            "Considere o haicai de Guilherme de Almeida:\n'Um velho caminho. / Nenhuma folha se move. / Outono no bosque.'\nQual análise comprova a sua perfeita fatura poética clássica?",
            [
                "Estrutura em três versos, métrica rigorosa 5-7-5 sílabas poéticas e presença inequívoca do kigo evocando o outono.",
                "Composição em versos livres sem nenhuma preocupação com o número de sílabas poéticas.",
                "Presença de rimas ricas e raras emparelhadas no modelo tradicional AABB dos sonetos.",
                "Uso de termos de gíria moderna e figuras de linguagem mecânicas que tratam de indústrias urbanas.",
                "Estrutura com quatro estrofes de versos alexandrinos que narram batalhas marítimas medievais."
            ],
            "Alternativa (A).",
            "Realizar a medição das três linhas: 1º v. (5 sílabas), 2º v. (7 sílabas), 3º v. (5 sílabas) = 17 sílabas poéticas.",
            "Constatar a presença do kigo tradicional explícito ('Outono') que ancora o instante contemplativo na estação das folhas secas."
        ),
        # Q44 (B)
        (
            "Analise os versos:\n'A noite solitária gemia sob o peso das sombras / E a lua, pálida moeda de prata esquecida no lago, / Olhava com tristeza o meu silêncio.'\nQuais figuras de linguagem coexistem no fragmento?",
            [
                "Apenas onomatopeias de máquinas mecânicas e antíteses de números matemáticos inteiros.",
                "Personificação (noite gemendo, lua olhando tristemente) e Metáfora (lua definida como pálida moeda de prata).",
                "Metonímia do autor pela obra literária e paradoxos sobre a duração cronológica dos planetas.",
                "Versos brancos parnasianos sem nenhuma figura de linguagem de ordem semântica ou sonora.",
                "Hipérbole de proporções astronômicas sem presença de elementos de afetividade ou sensibilidade."
            ],
            "Alternativa (B).",
            "Identificar a atribuição de estados anímicos humanos à noite ('gemia') e à lua ('olhava com tristeza') $\rightarrow$ Personificação.",
            "Identificar a fusão semântica direta da lua com 'pálida moeda de prata' sem conectivo comparativo $\rightarrow$ Metáfora."
        ),
        # Q45 (C)
        (
            "Em 'Vozes veladas, veludosas vozes', Cruz e Sousa mobiliza uma cadeia aliterativa expressiva. Qual é a intenção estética dessa tessitura sonora no contexto da estética simbolista?",
            [
                "Fazer com que o leitor sinta sono imediato e desista de recitar os poemas em voz alta na sala.",
                "Comprovar que as palavras da língua portuguesa iniciadas por V não possuem sentido denotativo real.",
                "Mimetizar acusticamente a atmosfera de sussurro, névoa, mistério espiritual e fluidez quase musical do inconsciente.",
                "Impedir que os professores de língua portuguesa consigam realizar a escansão métrica das estrofes.",
                "Copiar as batidas de tambores de celebrações populares realizadas em praças públicas de cidades coloniais."
            ],
            "Alternativa (C).",
            "Analisar o projeto estético do Simbolismo: a primazia da música e da sugestão sobre a descrição visual concreta.",
            "Reconhecer que a fricativa labiodental /v/ continuada cria uma esteira sonora de murmúrio e espiritualidade etérea."
        ),
        # Q46 (D)
        (
            "Considere os pares conceituais:\nFrase 1: 'Ele viveu na riqueza do dia e na miséria da noite.'\nFrase 2: 'Ele era um sábio tolo que enriquecia empobrecendo a sua própria alma.'\nQual distinção teórica entre Antítese e Paradoxo esses exemplos ilustram?",
            [
                "A Frase 1 é um paradoxo impossível e a Frase 2 é uma antítese poética comum sem complexidade.",
                "Ambas as frases são meras metáforas biológicas que tratam do ciclo de crescimento das plantas nativas.",
                "A Frase 1 apresenta uma hipérbole de números e a Frase 2 uma personificação de objetos inanimados.",
                "A Frase 1 opõe termos contrários sem contradição lógica (antítese); a Frase 2 funde ideias inconciliáveis que desafiam a razão (paradoxo).",
                "Nenhuma das duas frases tem relevância para o estudo de recursos estéticos no ensino fundamental."
            ],
            "Alternativa (D).",
            "Diferenciar Antítese (contraste de realidades distintas: riqueza/dia vs miséria/noite) de Paradoxo.",
            "Constatar que 'sábio tolo' e 'enriquecer empobrecendo' fundem opostos no mesmo ser, quebrando a lógica formal linear."
        ),
        # Q47 (E)
        (
            "No poema 'O Operário em Construção', Vinicius de Moraes escreve: 'Eram cem braços fortes erguendo a torre de ferro'. Que efeito estético e social a metonímia da parte pelo todo ('cem braços') projeta?",
            [
                "Mostra que os trabalhadores haviam perdido as pernas em acidentes de trabalho nas fábricas da cidade.",
                "Indica que a construção da torre foi realizada por robôs autômatos fabricados com tecnologia espacial.",
                "Afirma que os operários trabalhavam sentados em cadeiras de rodas durante todo o turno diurno da obra.",
                "Demonstra que o autor do poema não sabia fazer contas de matemática para calcular o número de operários.",
                "Enfatiza a força física do trabalho braçal da classe operária, ao mesmo tempo em que denuncia sua redução instrumental a mera força mecânica."
            ],
            "Alternativa (E).",
            "Identificar a figura: a substituição do sujeito humano integral ('operários') pela sua parte executora ('braços').",
            "Compreender a dupla valência poética: glorificação épica do trabalho construtor e denúncia da reificação humana pelo capital."
        ),
        # Q48 (A)
        (
            "Analise a imagem lírica: 'O som da flauta tinha a cor azul-clara de um céu sereno e o sabor fresco da hortelã'. Como a teoria das figuras categoriza e explica essa criação?",
            [
                "Sinestesia múltipla, fundindo audição (som da flauta), visão (cor azul-clara) e paladar (sabor fresco da hortelã) em uma única percepção artística.",
                "Metonímia de matéria-prima utilizada na fabricação de flautas de madeira importadas da Europa central.",
                "Onomatopeia que reproduz com exatidão matemática a frequência acústica em hertz das notas musicais.",
                "Antítese que opõe os instrumentos de sopro aos instrumentos musicais de percussão e cordas de aço.",
                "Hipérbole de proporções astronômicas que exagera o volume sonoro emitido pelos músicos da orquestra."
            ],
            "Alternativa (A).",
            "Identificar o entrelaçamento simultâneo de três esferas sensoriais distintas (auditiva, óptica e gustativa).",
            "Reconhecer a potência da sinestesia ao expandir a linguagem para além dos limites compartimentados dos sentidos comuns."
        ),
        # Q49 (B)
        (
            "Em uma estrofe com quatro versos, os dois versos centrais rimam entre si e os dois versos das pontas rimam entre si (esquema ABBA). Qual é a denominação técnica desse arranjo e qual efeito visual/sonoro ele produz?",
            [
                "Rimas cruzadas alternadas que criam um ritmo saltitante e alegre de dança popular.",
                "Rimas interpoladas ou opostas, criando uma moldura sonora envolvente onde os extremos abraçam o centro.",
                "Rimas emparelhadas que provocam a sensação de marcha militar rápida e ritmada no poema.",
                "Versos brancos soltos que recusam qualquer tipo de eco acústico no encerramento das linhas.",
                "Rimas internas preciosas que acontecem apenas no meio das orações gramaticais compostas."
            ],
            "Alternativa (B).",
            "Mapear a disposição das rimas no quarteto: 1º rima com 4º (A...A) e 2º rima com 3º (B-B) $\rightarrow$ Interpoladas.",
            "Constatar que a arquitetura 'em abraço' gera coesão sonora concêntrica de grande equilíbrio estético."
        ),
        # Q50 (C)
        (
            "Considere a transição de versos de um poema contemporâneo:\n'Caminhava sozinho pelas ruas escuras / esperando\nque a luz da aurora despertasse a cidade.'\nQue recurso estilístico de quebra de verso foi empregado?",
            [
                "Aliteração de consoantes labiais que imita o som de passos no asfalto molhado.",
                "Escansão clássica em decassílabos heroicos com chave de ouro conclusiva.",
                "Cavalgamento métrico (enjambement), no qual a frase não termina no fim da linha e projeta a expectativa de sentido para a seguinte.",
                "Uso de rimas ricas emparelhadas entre substantivos abstratos e adjetivos de cor.",
                "Construção de uma forma poética fixa oriental baseada no calendário das estações do ano."
            ],
            "Alternativa (C).",
            "Identificar a ruptura sintática na linha poética: o verbo 'esperando' fica suspenso no final do primeiro verso.",
            "Perceber que o enjambement dilata a expectativa do leitor, espelhando na forma a sensação de espera pela aurora."
        ),
        # Q51 (D)
        (
            "Ao ler um poema modernista em versos livres de Carlos Drummond de Andrade, o leitor percebe ausência de rimas e de métrica regular, mas sente uma cadência musical envolvente. Como esse ritmo é estruturado?",
            [
                "Pela utilização obrigatória de palavras escritas em ordem alfabética estrita em todas as estrofes.",
                "Pela inclusão de gravações de áudio de instrumentos de percussão anexadas às páginas do livro.",
                "Pelo fato de que o autor só escrevia poemas durante os dias de lua cheia no interior de Minas Gerais.",
                "Pela anáfora (repetição de palavras no início dos versos), equilíbrio de paralelismos sintáticos e pausas emotivas reflexivas.",
                "Pela exigência de que todos os versos tenham exatamente o mesmo número de letras maiúsculas."
            ],
            "Alternativa (D).",
            "Compreender a mecânica do ritmo no verso livre: superação da métrica silábica em prol de recursos expressivos dinâmicos.",
            "Identificar a anáfora, as gradações, as pausas intencionais e a respiração sintática como matrizes do ritmo moderno."
        ),
        # Q52 (E)
        (
            "No poema 'O Navio Negreiro', Castro Alves escreve: 'Chorai, arcanjos do Senhor! / Que o sangue lava a amplidão do mar! / E o pranto de mil gerações / Não basta para afagar tanta dor!'. Que figura lírica de intensidade dramática potencializa o protesto abolicionista?",
            [
                "Onomatopeia que imita o barulho de correntes metálicas batendo no chão de madeira.",
                "Sinestesia que confunde sabores de frutas tropicais com a luz das estrelas do céu.",
                "Metonímia do inventor pelo invento eletrônico que mede a profundidade dos oceanos.",
                "Paradoxo inconciliável que afirma que a dor e a alegria são sensações perfeitamente idênticas.",
                "Hipérbole visceral (sangue lavando o mar, pranto de mil gerações), ampliando o horror da escravidão a proporções cósmicas para sacudir a consciência do leitor."
            ],
            "Alternativa (E).",
            "Identificar o vulto grandiloquente e cósmico da hipérbole condoreira castro-alvina.",
            "Reconhecer que o exagero poético transcende o ornamento: funciona como instrumento de comoção ética e denúncia humanitária incontornável."
        ),
        # Q53 (A)
        (
            "Considere um poema em que o eu lírico afirma: 'Fui ferro bruto na montanha escura / Antes que a forja me tornasse espada / Para ceifar vidas na madrugada'. Como interpretar a identidade do enunciador poético?",
            [
                "Uma voz lírica personificada na própria espada de ferro, revelando seu destino trágico desde a origem mineral até a guerra.",
                "O relato autobiográfico do escritor que trabalhou como ferreiro durante toda a sua juventude na cidade.",
                "Uma poesia que dita normas de segurança para operadores de fornos industriais de metalurgia pesada.",
                "Um erro grave do autor que confundiu a biografia de reis medievais com ferramentas agrícolas de plantio.",
                "Um narrador onisciente de conto de fadas que observa as batalhas de dentro de um balão de ar quente."
            ],
            "Alternativa (A).",
            "Distinguir a biografia do autor da criação lírica autônoma: o eu poético encarna um objeto inanimado metalizado.",
            "Constatar a eficácia da personificação poética ao dotar a arma de consciência sobre sua transformação de mineral pacífico em instrumento de dor."
        ),
        # Q54 (B)
        (
            "Ao comparar um soneto clássico de Olavo Bilac com um poema concreto/visual contemporâneo, qual contraste composicional se revela?",
            [
                "O soneto é uma forma livre e o poema visual é obrigado a seguir quatorze versos decassílabos regulares.",
                "O soneto ancora-se na regularidade métrica, rimas e estrofes lineares; o poema visual explora a disposição gráfica das palavras e a espacialidade da página.",
                "Ambos os modelos poéticos recusam terminantemente o uso de metáforas e recursos expressivos sonoros.",
                "O soneto não utiliza a língua portuguesa e o poema concreto só pode ser lido em computadores digitais.",
                "O poema visual é sempre acompanhado por partituras musicais de instrumentos de corda clássicos."
            ],
            "Alternativa (B).",
            "Confrontar a arquitetura discursiva e espacial: a linearidade métrico-rímico-estrófica do soneto ocidental.",
            "Identificar a ruptura iconográfica da poesia concreta: o espaço em branco da página torna-se elemento semiótico ativo e estruturante."
        ),
        # Q55 (C)
        (
            "Analise a musicalidade na cantiga lírica: 'Ai flores, ai flores do verde pino, / se sabedes novas do meu amigo? / ai Deus, e u é?'. Quais recursos sonoros criam o efeito de cantilena melancólica?",
            [
                "Uso de termos técnicos de botânica descritiva e fórmulas matemáticas de altura de árvores.",
                "Emprego de versos alexandrinos compostos por doze sílabas poéticas em línguas estrangeiras arcaicas.",
                "O refrão repetitivo (paralelismo), as assonâncias e a cadência melódica cantabile própria da lírica trovadoresca tradicional.",
                "A presença de piadas bem-humoradas para provocar o riso imediato dos camponeses da aldeia.",
                "A inclusão de diálogos longos entre cavalheiros armados que disputam um torneio de lanças de madeira."
            ],
            "Alternativa (C).",
            "Identificar a matriz da canção popular medieval: a reiteração do vocativo ('ai flores'), o refrão e o paralelismo estrófico.",
            "Perceber que a musicalidade nasce da cadência vocalizada do lamento amoroso feminino característico das cantigas de amigo."
        ),
        # Q56 (D)
        (
            "No célebre soneto 'Nel Mezzo del Cammin...', Olavo Bilac reflete sobre o envelhecimento e a passagem contínua dos anos, culminando no verso: 'Chego à velhice sem chorar o passado!'. Qual é o papel da chave de ouro no arremate do raciocínio lírico?",
            [
                "Pedir desculpas aos leitores por ter escrito um poema sobre temas de tristeza e saudade da infância.",
                "Desmentir todas as afirmações feitas nos quartetos e declarar que o tempo nunca passa na vida real.",
                "Anunciar o valor monetário de venda daquele livro nas principais bancas de jornais de capitais brasileiras.",
                "Sintetizar a postura estoica e altiva do eu lírico perante a maturidade, transformando a melancolia em dignidade e serenidade reflexiva.",
                "Fazer uma oração religiosa pedindo que os deuses da Grécia devolvam a juventude aos poetas parnasianos."
            ],
            "Alternativa (D).",
            "Analisar o encadeamento dedutivo do soneto parnasiano: premissa nos quartetos, aprofundamento nos tercetos.",
            "Reconhecer que o verso derradeiro (chave de ouro) condensa a vitória moral da serenidade sobre o ressentimento ou o desespero existencial."
        ),
        # Q57 (E)
        (
            "Considere a estrofe: 'O trovão estrondou e o vento zunia nas frestas / enquanto a tempestade chicoteava as vidraças'. Que efeitos de sentido a articulação entre onomatopeia e personificação engendra?",
            [
                "Transmitem a ideia de uma tarde ensolarada e pacífica em que as crianças brincam no jardim da praça.",
                "Demonstram que as janelas da casa foram construídas com vidros à prova de qualquer som externo.",
                "Comprovam que o autor pretendia redigir uma notícia meteorológica com dados de umidade do ar.",
                "Impedem que as pessoas sintam qualquer tipo de emoção ou sensação física durante a leitura em voz alta.",
                "Materializam a violência climática como um organismo vivo ameaçador, combinando a imitação acústica do perigo com a fúria física do ataque da tempestade."
            ],
            "Alternativa (E).",
            "Identificar os ruídos imitativos ('estrondou', 'zunia') aliados à agressão voluntária personificada ('chicoteava as vidraças').",
            "Perceber que a sinergia estilística confere dramaticidade cósmica ao evento natural, gerando apreensão e imersão sensorial no leitor."
        ),
        # Q58 (A)
        (
            "Em relação ao uso de figuras de linguagem em poesias líricas, por que a metáfora é considerada superior ao clichê ou lugar-comum?",
            [
                "Porque a metáfora autêntica cria associações inéditas e surpreendentes, enquanto o clichê é uma imagem desgastada pela repetição mecânica.",
                "Porque metáforas só podem ser utilizadas por escritores que completaram cursos de pós-graduação em universidades.",
                "Porque o clichê é uma palavra estrangeira que foi permanentemente proibida pelas academias de letras do país.",
                "Porque a metáfora não permite o uso de palavras que tenham mais de duas sílabas gramaticais na oração.",
                "Porque o clichê é um recurso exclusivo de romances históricos e não pode aparecer em poemas curtos."
            ],
            "Alternativa (A).",
            "Compreender a função desautomatizadora da arte poética segundo o formalismo e a teoria literária.",
            "Reconhecer que o clichê esteriliza o olhar, enquanto a metáfora viva renova a percepção do mundo e expande a sensibilidade estética."
        ),
        # Q59 (B)
        (
            "Em versos populares infantis como 'Bate, bate, / coração, / nesta noite / de são João', qual é a medida métrica predominante?",
            [
                "Versos decassílabos nobres de dez sílabas poéticas cantados por poetas clássicos.",
                "Redondilhas menores (versos pentassílabos de 5 sílabas métricas), cuja brevidade confere ligeireza e ritmo saltitante.",
                "Versos alexandrinos eruditos compostos por doze sílabas poéticas de origem medieval francesa.",
                "Versos livres modernos que não possuem nenhuma cadência rítmica ou musical perceptível.",
                "Formas fixas orientais que exigem dezessete sílabas poéticas distribuídas em três versos."
            ],
            "Alternativa (B).",
            "Efetuar a escansão das linhas: Ba-te,-ba-te,-co-ra-ÇÃO (5 sílabas) / nes-ta-noi-te-de-são-JOÃO (5 sílabas).",
            "Classificar como Redondilha Menor (pentassílabo), a cadência rítmica perfeita para brincadeiras de roda e musicalização infantil."
        ),
        # Q60 (C)
        (
            "Ao concluir a jornada de Língua Portuguesa do 6º ano, qual síntese expressa o valor formativo e humano do estudo da poesia e seus recursos estéticos?",
            [
                "Serve apenas para aprender a classificar rimas com letras do alfabeto e memorizar regras para testes escolares.",
                "Prepara o estudante exclusivamente para prestar concursos de caligrafia tradicional em cartórios públicos.",
                "Capacita o jovem a decodificar as múltiplas camadas de sentido do mundo, refinando sua sensibilidade ética, seu domínio expressivo e seu encantamento diante da vida e da linguagem.",
                "Substitui a necessidade de estudar gramática, produção de textos argumentativos e ortografia na escola.",
                "Garante que todos os alunos devam se tornar poetas profissionais e publicar livros antes dos quinze anos."
            ],
            "Alternativa (C).",
            "Articular as competências gerais da BNCC relativas à sensibilidade estética, fruição literária e diversidade expressiva.",
            "Reconhecer que a poesia transcende a técnica instrumental: emancipa a imaginação, educa o afeto e humaniza integralmente o sujeito."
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

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF67LP32 | dificuldade: {dif} | objeto: poesia-formas-fixas-versos-livres-figuras -->\n"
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

- BILAC, Olavo; PASSOS, Guimarães. **Tratado de Versificação**. Rio de Janeiro: Francisco Alves, 1944.
- BOSI, Alfredo. **O Ser e o Tempo da Poesia**. 8. ed. São Paulo: Companhia das Letras, 2013.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília: MEC/SEB, 2018.
- CANDIDO, Antonio. **O Estudo Analítico do Poema**. 5. ed. São Paulo: Humanitas, 2006.
- GOLDSTEIN, Norma. **Versos, Sons, Ritmos**. 14. ed. São Paulo: Ática, 2006.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

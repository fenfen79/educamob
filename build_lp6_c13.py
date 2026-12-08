# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos do Capítulo 13 de Língua Portuguesa - 6º Ano:
Objeto: O Campo Jornalístico-Midiático I: A Centralidade da Notícia — Fato vs. Opinião, Lide, Pirâmide Invertida e Confiabilidade da Informação
Habilidades: EF06LP01, EF06LP02
Gabarito balanceado: exatas 12 A, 12 B, 12 C, 12 D, 12 E (total 60).
"""

import sys

DEST_FILE = "content/fundamental-2/6-ano/lingua-portuguesa/cap-13-campo-jornalistico-centralidade-noticia/ebooks/ef06lp01-ef06lp02-centralidade-noticia-exercicios.md"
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
unidade_temática: "Campo Jornalístico-Midiático e Compreensão Textual"
objeto_de_conhecimento: "O Campo Jornalístico-Midiático I: A Centralidade da Notícia — Fato vs. Opinião, Lide, Pirâmide Invertida e Confiabilidade da Informação"
habilidades: "EF06LP01, EF06LP02"
ebook_fonte: "ef06lp01-ef06lp02-centralidade-noticia.md"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
nível_dificuldade: "Misto (20 Básico, 20 Intermediário, 20 Difícil)"
status_de_revisao: "Homologado"
---

# Exercícios: O Campo Jornalístico e a Notícia

## Nível Básico (Questões 01 a 20)

"""

    q_data_basico = [
        # Q01 (A)
        (
            "Qual é o objetivo comunicativo central do gênero textual notícia?",
            [
                "Relatar um acontecimento real, atual e de interesse público para a sociedade.",
                "Narrar histórias fantásticas com dragões e personagens mágicos criados pelo autor.",
                "Ensinar o leitor a montar aparelhos eletrônicos através de instruções técnicas.",
                "Apresentar estrofes poéticas rimadas sobre sentimentos amorosos na infância.",
                "Divulgar piadas anônimas para divertir passageiros em estações de trem."
            ],
            "A notícia tem a função social e jornalística de informar sobre eventos reais e recentes com relevância coletiva."
        ),
        # Q02 (B)
        (
            "O que caracteriza formalmente um fato no jornalismo?",
            [
                "Uma preferência individual sobre qual cor de camisa é mais bonita.",
                "Um acontecimento objetivo que pode ser comprovado por documentos, fotos ou dados.",
                "Um pressentimento sobre o que acontecerá daqui a vinte anos no planeta.",
                "Uma lenda transmitida oralmente pelos povos antigos das montanhas.",
                "Um elogio caloroso feito por um fã ao seu artista musical favorito."
            ],
            "O fato é uma ocorrência verificável e empírica que independe de juízos de valor pessoais."
        ),
        # Q03 (C)
        (
            "Como se define uma opinião diante de um acontecimento noticiado?",
            [
                "A medida precisa da temperatura marcada em graus Celsius.",
                "A quantidade oficial de páginas que compõem um relatório escolar.",
                "O julgamento de valor, interpretação pessoal ou ponto de vista sobre um fato.",
                "A gravação em áudio de um discurso político em praça pública.",
                "O endereço geográfico de um museu histórico nacional."
            ],
            "A opinião expressa a avaliação subjetiva, a interpretação ou o juízo moral de quem analisa o fato."
        ),
        # Q04 (D)
        (
            "Assinale o enunciado que expressa estritamente um fato objetivo:",
            [
                "A peça de teatro foi o espetáculo mais emocionante da história da cidade.",
                "O filme sobre viagens espaciais era chato e excessivamente comprido.",
                "Aquele cientista é a pessoa mais inteligente do continente americano.",
                "A biblioteca municipal abriu as portas às oito horas da manhã de ontem.",
                "O novo uniforme escolar ficou incrivelmente bonito em todos os alunos."
            ],
            "A abertura da biblioteca às 8 horas é um evento real verificável no tempo e no espaço."
        ),
        # Q05 (E)
        (
            "Qual das frases abaixo expressa claramente uma opinião pessoal?",
            [
                "O censo demográfico registrou a população do município litorâneo.",
                "O satélite meteorológico fotografou a formação de nuvens sobre o oceano.",
                "A conferência internacional reuniu representantes de vinte países.",
                "O laboratório universitário desenvolveu um novo tipo de plástico biodegradável.",
                "O projeto ecológico apresentado pela turma é maravilhoso e impecável."
            ],
            "Classificar o projeto como 'maravilhoso e impecável' expressa um julgamento de valor opinativo."
        ),
        # Q06 (B)
        (
            "O que é o lide (ou lead) na estrutura clássica de uma notícia?",
            [
                "O desenho da capa do jornal impresso que ocupa meia página.",
                "O primeiro parágrafo da notícia, que responde às perguntas básicas do fato.",
                "O anúncio publicitário posicionado na parte inferior do site de notícias.",
                "A lista de livros recomendados para leitura durante as férias escolares.",
                "O comentário bem-humorado do leitor publicado na seção de cartas."
            ],
            "O lide sintetiza o núcleo informativo respondendo às perguntas capitais no início da notícia."
        ),
        # Q07 (C)
        (
            "Quais são as perguntas essenciais que o lide jornalístico costuma responder?",
            [
                "Quanto custa? Onde comprar? Quem vendeu? Qual é o desconto?",
                "Qual é o signo? Qual é a cor favorita? Quem é o melhor amigo?",
                "Quem? O quê? Onde? Quando? Como? Por quê?",
                "Qual é a rima? Quantos versos? Quem declamou? Onde está o livro?",
                "Qual é o segredo? Quem descobriu? Como esconder? Onde enterrar?"
            ],
            "As seis questões canônicas do jornalismo são: Quem? O quê? Onde? Quando? Como? Por quê?"
        ),
        # Q08 (D)
        (
            "Como funciona o modelo de redação da Pirâmide Invertida na notícia?",
            [
                "A história começa pelo passado distante e só conta o fato no final.",
                "Os detalhes menos importantes vêm no início para criar mistério no leitor.",
                "O texto não tem ordem e as frases são colocadas em sorteio aleatório.",
                "As informações mais importantes aparecem no início e os detalhes secundários depois.",
                "O autor esconde o que aconteceu para forçar a compra da edição seguinte."
            ],
            "A pirâmide invertida organiza o texto em ordem decrescente de relevância informativa."
        ),
        # Q09 (E)
        (
            "Qual é a função da manchete no topo de uma notícia jornalística?",
            [
                "Apresentar a biografia completa de todos os fotógrafos da matéria.",
                "Explicar a lista de patrocinadores comerciais do jornal diário.",
                "Contar o desfecho de um conto de fadas famoso da literatura.",
                "Substituir o uso de imagens coloridas na diagramação da página.",
                "Atrair a atenção do leitor e sintetizar o fato principal em destaque."
            ],
            "A manchete resume o evento central com letras grandes para captar o interesse imediato do público."
        ),
        # Q10 (A)
        (
            "Qual tempo verbal predomina nos títulos e manchetes de notícias para dar ideia de atualidade?",
            [
                "Presente do indicativo, transmitindo sensação de imediatismo e proximidade.",
                "Pretérito mais-que-perfeito, sugerindo acontecimentos de séculos passados.",
                "Futuro do pretérito, indicando dúvidas e hipóteses improváveis.",
                "Modo imperativo afirmativo, dando ordens expressas aos leitores.",
                "Infinitivo pessoal com pronomes reflexivos enclíticos."
            ],
            "O presente do indicativo em manchetes gera a sensação viva de que o fato acaba de se consumar."
        ),
        # Q11 (C)
        (
            "O que é a linha fina em uma publicação jornalística?",
            [
                "Um traço de régua colocado entre as colunas do jornal impresso.",
                "A assinatura do repórter colocada ao final de cada reportagem.",
                "O subtítulo que complementa a manchete trazendo informações adicionais sobre o fato.",
                "A margem de segurança utilizada na impressão das páginas de papel.",
                "O aviso legal sobre os direitos autorais da empresa de comunicação."
            ],
            "A linha fina localiza-se logo abaixo da manchete, fornecendo detalhes complementares sem repetição."
        ),
        # Q12 (D)
        (
            "Em uma notícia, para que servem as aspas nas falas de entrevistados?",
            [
                "Para indicar que o repórter discorda totalmente do que foi falado.",
                "Para sinalizar que o entrevistado cometeu um erro de pronúncia.",
                "Para marcar palavras estrangeiras que não possuem tradução no país.",
                "Para demarcar a citação direta e fiel das palavras ditas pela fonte da informação.",
                "Para transformar a fala da testemunha em um refrão poético musicado."
            ],
            "As aspas isolam o discurso direto, comprovando que as palavras reproduzem fielmente o que a fonte declarou."
        ),
        # Q13 (E)
        (
            "Por que os jornalistas ouvem especialistas e testemunhas ao produzir uma notícia?",
            [
                "Para aumentar o número de páginas e cobrar mais caro pelos jornais.",
                "Para ensinar gramática e regras de concordância verbal ao público.",
                "Para transformar a notícia em um roteiro de peça teatral infantil.",
                "Para evitar que o texto tenha manchete ou linha fina na capa.",
                "Para conferir credibilidade, checar versões e trazer dados confiáveis sobre o evento."
            ],
            "Depoimentos de especialistas e testemunhas conferem solidez, veracidade e múltiplas perspectivas à matéria."
        ),
        # Q14 (A)
        (
            "O que significa a prática da checagem de fatos (fact-checking)?",
            [
                "Verificar rigorosamente a veracidade de informações e dados antes de compartilhá-los.",
                "Contar quantas palavras foram escritas em um parágrafo de notícia.",
                "Mudar o tamanho das fotos para caber na tela do computador.",
                "Criar boatos engraçados sobre artistas para ganhar seguidores online.",
                "Apagar comentários que discordam do ponto de vista do autor."
            ],
            "A checagem de fatos é o processo investigativo de confirmar a veracidade de declarações e notícias."
        ),
        # Q15 (B)
        (
            "O que são manchetes caça-cliques (clickbait) no ambiente digital?",
            [
                "Títulos poéticos que ensinam regras de trânsito aos ciclistas.",
                "Títulos exagerados ou enganosos que buscam atrair cliques por curiosidade sem entregar o prometido.",
                "Textos de leis aprovadas por prefeituras em diários oficiais.",
                "Manchetes escritas com palavras em latim para estudos acadêmicos.",
                "Legendas explicativas de mapas geográficos da Amazônia brasileira."
            ],
            "O clickbait distorce ou infla informações para seduzir o leitor a clicar em links publicitários."
        ),
        # Q16 (D)
        (
            "Qual das seguintes atitudes ajuda a combater a disseminação de notícias falsas (fake news)?",
            [
                "Compartilhar o texto imediatamente em grupos de mensagens sem ler o conteúdo.",
                "Acreditar cegamente em manchetes bombásticas enviadas por desconhecidos.",
                "Repassar boatos que confirmam nossas preferências políticas pessoais.",
                "Verificar se a notícia foi publicada em veículos profissionais e consultar agências de checagem.",
                "Ignorar a data da publicação e assumir que qualquer imagem na internet é recente."
            ],
            "A apuração metódica da fonte e a busca em agências de checagem são práticas essenciais de cidadania digital."
        ),
        # Q17 (E)
        (
            "Em relação à autoria e à data de uma notícia, o leitor crítico deve:",
            [
                "Desprezar essas informações porque elas nunca têm relevância no texto.",
                "Confiar apenas em matérias anônimas publicadas em redes sociais.",
                "Preferir notícias que não informam o ano em que o fato ocorreu.",
                "Assumir que autores famosos nunca precisam de checagem factual.",
                "Verificar sempre quem assina a matéria e conferir se a data é atual e condizente com o fato."
            ],
            "Autoria transparente e datação precisa são indicadores fundamentais da credibilidade de qualquer informe."
        ),
        # Q18 (A)
        (
            "O que é a legenda no contexto de uma notícia ilustrada por fotografias?",
            [
                "Um pequeno texto explicativo posicionado junto à imagem que contextualiza o que ela retrata.",
                "A lista de todos os jornais concorrentes que existem na mesma cidade.",
                "Um resumo em versos rimados sobre a vida do fotógrafo profissional.",
                "Uma fórmula matemática que calcula a resolução digital da câmera.",
                "Um mapa rodoviário que indica a rota para chegar à redação do jornal."
            ],
            "A legenda ancora o sentido da imagem, esclarecendo quem, onde e o que está retratado na cena."
        ),
        # Q19 (B)
        (
            "Na oração 'A prefeitura municipal reformou a quadra esportiva do bairro', temos o relato de:",
            [
                "uma opinião subjetiva de um morador descontente",
                "um fato objetivo passível de verificação no mundo real",
                "uma fábula popular com animais falantes na praça",
                "uma profecia mística sobre o futuro da comunidade",
                "uma frase de duplo sentido planejada para gerar risos"
            ],
            "A reforma física de uma quadra é uma intervenção concreta que pode ser constatada e documentada."
        ),
        # Q20 (C)
        (
            "Assinale o elemento paratextual que NÃO pertence tipicamente à notícia jornalística:",
            [
                "Manchete em destaque gráfico no topo da matéria.",
                "Linha fina explicativa com informações complementares.",
                "Citação de versos com rima obrigatória no início de cada parágrafo.",
                "Lide que responde às perguntas básicas do acontecimento.",
                "Legenda informativa acompanhando a fotografia do evento."
            ],
            "O gênero notícia pauta-se na prosa informativa, não exigindo versos nem rimas métricas."
        )
    ]

    q_data_int = [
        # Q21 (E)
        (
            "Analise os pares de frases:\nI. 'O termômetro marcou 39 graus em Bangu.'\nII. 'O calor de Bangu estava infernal e insuportável.'\nComo se classificam I e II?",
            [
                "Ambas as frases são fatos científicos comprovados por satélite.",
                "Ambas as frases são opiniões subjetivas de moradores do bairro.",
                "I é opinião sobre a temperatura; II é fato físico mensurável.",
                "I e II são orações com ambiguidade estrutural e erro sintático.",
                "I é um fato objetivo verificável; II é uma opinião avaliativa sobre a sensação térmica."
            ],
            "A medição numérica de 39 graus é um fato empírico; qualificar o calor como 'infernal' expressa juízo opinativo."
        ),
        # Q22 (A)
        (
            "Considere os verbos de elocução em duas versões da mesma notícia:\nVersão 1: 'O senador afirmou ter participado do debate.'\nVersão 2: 'O senador confessou ter participado do debate.'\nQual é o efeito de sentido gerado pelo verbo 'confessar' na Versão 2?",
            [
                "Insinua uma culpa ou erro moral, atribuindo um julgamento implícito à participação do senador.",
                "Garante total neutralidade e isenção informativa ao relato jornalístico.",
                "Indica que o senador estava em um tribunal de justiça prestando depoimento sob juramento.",
                "Demonstra que o debate nunca aconteceu no calendário legislativo.",
                "Transforma a frase em uma oração coordenada adversativa de conclusão."
            ],
            "O verbo 'confessar' é modalizador e insinua que a ação envolveu desvio, culpa ou constrangimento."
        ),
        # Q23 (B)
        (
            "Observe os advérbios:\n'Lamentavelmente, a proposta de reforma foi rejeitada na sessão.'\nO termo 'Lamentavelmente' funciona no enunciado como:",
            [
                "um advérbio de tempo que marca o dia exato da votação",
                "um modalizador opinativo que expressa o desapontamento de quem redigiu o texto",
                "um adjunto de modo que ensina como votar em projetos de lei",
                "uma conjunção coordenativa que soma duas orações aditivas",
                "um vocativo que interpela o presidente da comissão parlamentar"
            ],
            "'Lamentavelmente' não é um fato, mas um juízo de valor que lamenta o desfecho da deliberação."
        ),
        # Q24 (C)
        (
            "Em uma notícia sobre uma descoberta paleontológica, o repórter escreve: 'O magnífico fóssil foi achado na bacia do Araripe'. Qual palavra trai a neutralidade objetiva da notícia?",
            [
                "fóssil",
                "bacia",
                "magnífico",
                "achado",
                "Araripe"
            ],
            "'Magnífico' é um adjetivo valorativo e subjetivo; a descrição neutra focar-se-ia na espécie e no estado do fóssil."
        ),
        # Q25 (D)
        (
            "Por que a técnica da pirâmide invertida beneficia o leitor com pouco tempo disponível?",
            [
                "Porque exige a leitura de todos os parágrafos para descobrir o tema central da notícia.",
                "Porque esconde as conclusões em um anexo técnico no fim da publicação.",
                "Porque o leitor é obrigado a consultar dicionários para compreender o primeiro parágrafo.",
                "Porque permite apreender a totalidade essencial do fato logo nas primeiras linhas do texto.",
                "Porque organiza as informações em forma de enigmas matemáticos fáceis de resolver."
            ],
            "Ao colocar o núcleo da notícia no lide, o leitor absorve o essencial do fato em poucos segundos de leitura."
        ),
        # Q26 (A)
        (
            "Leia o lide fictício:\n'Na manhã de ontem, a equipe de robótica da Escola Esperança venceu o torneio regional de automação em Curitiba após superar quinze concorrentes.'\nQual elemento responde à pergunta 'Onde?'",
            [
                "em Curitiba",
                "Na manhã de ontem",
                "a equipe de robótica da Escola Esperança",
                "venceu o torneio regional de automação",
                "após superar quinze concorrentes"
            ],
            "'Em Curitiba' indica a localização espacial do evento, respondendo à pergunta 'Onde?' do lide."
        ),
        # Q27 (B)
        (
            "Considerando a mesma notícia sobre a equipe de robótica, qual elemento textual indica o tempo (Quando?) do acontecimento?",
            [
                "em Curitiba",
                "Na manhã de ontem",
                "a equipe de robótica",
                "o torneio regional",
                "superar quinze concorrentes"
            ],
            "'Na manhã de ontem' localiza o acontecimento no eixo cronológico, respondendo a 'Quando?'."
        ),
        # Q28 (C)
        (
            "Ao analisar os agentes responsáveis pela vitória no torneio (Quem?), qual segmento do texto cumpre esse papel informativo?",
            [
                "quinze concorrentes de outras cidades",
                "o torneio regional de Curitiba",
                "a equipe de robótica da Escola Esperança",
                "na manhã de ontem",
                "automação e robótica aplicada"
            ],
            "'A equipe de robótica da Escola Esperança' é o sujeito/agente da ação noticiada, respondendo a 'Quem?'."
        ),
        # Q29 (D)
        (
            "Considere as duas citações:\nI. O cientista declarou: 'As vacinas testadas demonstraram 98% de proteção.'\nII. O cientista declarou que as vacinas testadas demonstraram 98% de proteção.\nComo se classificam formalmente I e II?",
            [
                "I é um fato; II é uma opinião inventada pelo jornalista.",
                "I é uma paráfrase livre; II é um erro grave de transcrição.",
                "Ambas são citações diretas isoladas por travessões de diálogo.",
                "I é discurso direto com citação literal entre aspas; II é discurso indireto com paráfrase autoral.",
                "I é uma manchete opinativa; II é uma legenda de foto colorida."
            ],
            "I transcreve verbatim as palavras do cientista (discurso direto); II reporta o conteúdo com palavras do relator (indireto)."
        ),
        # Q30 (E)
        (
            "Por que o jornalista deve buscar ouvir mais de uma fonte envolvida em um conflito ou polêmica?",
            [
                "Para fazer o jornal ficar mais pesado e difícil de dobrar.",
                "Para garantir que todos os entrevistados recebam pagamentos em dinheiro.",
                "Para atrasar a publicação e evitar que os concorrentes leiam o texto.",
                "Para escolher a versão mais engraçada e torná-la viral na internet.",
                "Para assegurar o princípio do contraditório, o equilíbrio das versões e a imparcialidade do relato."
            ],
            "Ouvir partes contrárias impede que a notícia torne-se panfleto unilateral, assegurando justiça e precisão informativa."
        ),
        # Q31 (B)
        (
            "Em relação ao uso de títulos sensacionalistas, qual é a principal consequência negativa para os leitores?",
            [
                "Melhorar a compreensão científica dos fenômenos climáticos.",
                "Desinformar a população, criar alarmismo desnecessário e distorcer a realidade dos fatos.",
                "Estimular o gosto pela poesia barroca e clássica nos estudantes.",
                "Tornar as pessoas mais pacientes e atentas na leitura de livros longos.",
                "Reduzir o consumo de aparelhos celulares durante a noite."
            ],
            "O sensacionalismo gera pânico infundado, desorienta a opinião pública e corrói a credibilidade das instituições."
        ),
        # Q32 (C)
        (
            "Observe a manchete: 'Incêndio em galpão florestal atinge três hectares no interior'. Por que o verbo 'atinge' está no presente do indicativo?",
            [
                "Porque o incêndio só começará na próxima semana após autorização legal.",
                "Porque a gramática proíbe verbos no pretérito em qualquer texto de jornal.",
                "Porque o presente do indicativo confere sensação de atualidade e dinamismo ao acontecimento.",
                "Porque os bombeiros exigiram que a manchete fosse escrita no tempo presente.",
                "Porque o autor da notícia não sabe em qual dia o fato ocorreu."
            ],
            "O presente jornalístico aproxima o evento do leitor, tornando a notícia viva e imediata."
        ),
        # Q33 (D)
        (
            "Qual das opções abaixo apresenta uma característica EXCLUSIVA da notícia quando comparada a um conto literário?",
            [
                "Uso de pontuação expressiva com pontos de exclamação e reticências.",
                "Presença de narrador que acompanha os passos dos personagens principais.",
                "Emprego de substantivos próprios e nomes de cidades reais do país.",
                "Compromisso ético e documental com a verdade verificável dos fatos relatados.",
                "Divisão do texto em parágrafos iniciados com letras maiúsculas."
            ],
            "A literatura possui licença ficcional poética; o jornalismo subordina-se categoricamente à fidelidade com o real."
        ),
        # Q34 (E)
        (
            "Em uma checagem de notícias, ao encontrar uma matéria sem indicação de autor nem de data, o leitor deve:",
            [
                "Compartilhar imediatamente com todos os contatos da sua família.",
                "Acreditar que a informação é verdadeira porque não tem dono aparente.",
                "Publicar a mesma história em seu próprio perfil pessoal como autor.",
                "Mudar o título da notícia e enviá-la para jornais estrangeiros.",
                "Desconfiar seriamente da autenticidade da informação e buscar confirmação em fontes oficiais."
            ],
            "A ausência de crédito autoral e de datação é um dos indícios mais recorrentes de conteúdos apócrifos e desinformativos."
        ),
        # Q35 (A)
        (
            "Analise o trecho: 'A comissão médica considerou a cirurgia um verdadeiro milagre da ciência moderna'. Como se analisa o segmento 'um verdadeiro milagre'?",
            [
                "Uma expressão opinativa e hiperbólica que revela admiração subjetiva diante do sucesso do procedimento.",
                "Um dado estatístico exato calculado por aparelhos de tomografia computadorizada.",
                "Uma citação direta que deve vir obrigatoriamente entre parênteses curvos.",
                "Um fato objetivo que prova que leis da física foram suspensas na sala.",
                "Um vocativo independente que chama a atenção dos enfermeiros presentes."
            ],
            "Rotular um procedimento médico de 'milagre' é uma metáfora opinativa de entusiasmo, não um diagnóstico técnico neutro."
        ),
        # Q36 (C)
        (
            "Em qual das opções abaixo encontramos um exemplo límpido de manchete do tipo 'clickbait'?",
            [
                "Ministério da Saúde divulga calendário nacional de vacinação para o inverno.",
                "Astrônomos descobrem nova galáxia a dez bilhões de anos-luz da Terra.",
                "Você não vai acreditar no que este famoso fez: o resultado é de arrepiar!",
                "Prefeitura abre concurso público com quinhentas vagas para professores.",
                "Temperatura cai dez graus e provoca geada nas serras do sul do país."
            ],
            "Títulos misteriosos com apelo emocional apelativo ('Você não vai acreditar...') são a marca clássica do caça-cliques."
        ),
        # Q37 (D)
        (
            "Considere a função das imagens em portais jornalísticos. Uma foto acompanhada de legenda serve para:",
            [
                "Substituir a necessidade de escrever o nome dos repórteres na matéria.",
                "Aumentar o tempo que o leitor passa procurando onde a notícia está escrita.",
                "Ocultar o que aconteceu para que o leitor compre a versão em papel.",
                "Ilustrar, comprovar visualmente e contextualizar o fato noticiado com objetividade.",
                "Enfeitar o site para deixá-lo parecido com uma história em quadrinhos."
            ],
            "A imagem jornalística atua como documento probatório e recurso visual de compreensão imediata da cena."
        ),
        # Q38 (E)
        (
            "O que diferencia a notícia de um artigo de opinião?",
            [
                "A notícia é sempre escrita em versos rimados e o artigo de opinião em prosa corrida.",
                "O artigo de opinião fala sobre viagens espaciais e a notícia só fala sobre esportes.",
                "A notícia nunca traz nomes de pessoas reais e o artigo traz personagens fictícios.",
                "O artigo de opinião não pode ser publicado na internet por proibição da constituição.",
                "A notícia tem foco no relato informativo de fatos; o artigo tem como meta defender uma tese opinativa."
            ],
            "A notícia prima pelo relato objetivo de eventos; o artigo de opinião é assumidamente argumentativo e autoral."
        ),
        # Q39 (A)
        (
            "Na cobertura de uma passeata pública, o repórter escreve: 'Mais de dez mil pessoas caminharam pacificamente pela avenida'. Que tipo de informação temos nessa frase?",
            [
                "Um fato quantitativo e descritivo sobre o volume e o comportamento pacífico dos manifestantes.",
                "Uma opinião pessoal de quem detesta aglomerações e barulho no trânsito.",
                "Uma mentira deslavada que não pode ser constatada por fotografias aéreas.",
                "Um poema comemorativo sobre os monumentos históricos daquela avenida.",
                "Uma frase ambígua que não permite saber onde as pessoas estavam."
            ],
            "A contagem e a constatação da ausência de violência são fatos objetivos baseados em observação empírica."
        ),
        # Q40 (B)
        (
            "Identifique a alternativa que apresenta um verbo de elocução NEUTRO adequado para a objetividade jornalística:",
            [
                "insinuou",
                "informou",
                "gabar-se de",
                "confessou",
                "lamentou"
            ],
            "'Informar' (assim como 'declarar', 'afirmar' e 'dizer') relata a transmissão de dados sem imputar culpa ou juízo de valor."
        )
    ]

    q_data_dif = [
        # Q41 (D)
        (
            "Analise os dois textos sobre o mesmo fato:\nTexto 1: 'A empresa demitiu duzentos funcionários da fábrica ontem.'\nTexto 2: 'A empresa realizou um corte brutal e desumano no quadro de colaboradores.'\nQual análise crítica diferencia os dois enunciados?",
            [
                "Ambos os textos são neutros e tratam apenas de dados matemáticos de economia.",
                "O Texto 1 é uma opinião maldosa e o Texto 2 é um fato científico incontestável.",
                "O Texto 2 é mais confiável porque traz adjetivos sonoros que comovem o leitor.",
                "O Texto 1 foca no fato objetivo comprovável; o Texto 2 embute adjetivação valorativa que direciona a interpretação do leitor.",
                "Nenhum dos dois textos tem valor jornalístico para os estudos do 6º ano."
            ],
            "Alternativa (D).",
            "Identificar em 1 o relato estritamente fático e quantitativo do desligamento de duzentos operários.",
            "Reconhecer em 2 a presença de modalizadores opinativos ('brutal e desumano') que convertem o fato em denúncia moral e política."
        ),
        # Q42 (E)
        (
            "Considere a notícia:\n'A jovem estudante indígena venceu a olimpíada nacional de matemática em Brasília. A premiação reuniu competidores de todos os estados brasileiros.'\nPor que a citação do local e da quantidade de competidores é indispensável?",
            [
                "Para tornar o texto maior e gastar mais tinta na impressora do jornal.",
                "Para confundir os leitores sobre qual matéria foi avaliada na prova.",
                "Para impedir que outros estudantes façam inscrições no próximo concurso.",
                "Para demonstrar que o repórter sabe geografia física das capitais.",
                "Para fundamentar o fato com precisão contextual e permitir a verificação documental da legitimidade da conquista."
            ],
            "Alternativa (E).",
            "Compreender a função dos dados de circunstância (onde, quando, quantos) no método jornalístico.",
            "Constatar que a contextualização espacial e quantitativa ancora a notícia no universo verificável da realidade factual."
        ),
        # Q43 (A)
        (
            "Avalie o lide: 'Na tarde de quarta-feira, biólogos do Instituto Marinho resgataram uma baleia jubarte encalhada no litoral paulista após cinco horas de operação contínua'. Qual é o núcleo do 'Como?' dessa notícia?",
            [
                "após cinco horas de operação contínua realizada pela equipe técnica",
                "no litoral paulista perto da praia movimentada",
                "biólogos dedicados do Instituto Marinho da região",
                "na tarde ensolarada de quarta-feira passada",
                "uma baleia jubarte jovem de grande porte"
            ],
            "Alternativa (A).",
            "Decompor os elementos do lide nas seis perguntas fundamentais.",
            "Identificar que 'após cinco horas de operação contínua' responde especificamente a 'Como?' o resgate foi executado."
        ),
        # Q44 (B)
        (
            "Observe as duas manchetes sobre a votação de uma lei municipal:\nManchete A: 'Câmara aprova novas diretrizes para o trânsito da cidade.'\nManchete B: 'Vereadores aprovam lei absurda que prejudicará todos os motoristas.'\nO que se conclui sobre a ética jornalística de A e B?",
            [
                "A manchete B é a única correta porque expressa o sentimento de todos os cidadãos da cidade.",
                "A manchete A respeita a neutralidade informativa do jornalismo; a manchete B viola a isenção ao emitir juízo de valor condenatório no título.",
                "Ambas as manchetes são neutras e poderiam ser publicadas em qualquer diário oficial do país.",
                "A manchete A é caça-cliques porque não usa letras coloridas no site de notícias.",
                "A manchete B é um conto de fadas que não tem relação com o parlamento."
            ],
            "Alternativa (B).",
            "Analisar o dever ético da neutralidade referencial no título das notícias informativas.",
            "Reconhecer que adjetivar a lei como 'absurda' na Manchete B constitui doutrinação opinativa inadequada para o jornalismo factual."
        ),
        # Q45 (C)
        (
            "Considere a estrutura da pirâmide invertida em uma notícia sobre um terremoto. O que deve constar no topo (lide) e o que deve constar no final do texto?",
            [
                "No topo, a história de como a cidade foi fundada; no final, a magnitude do tremor e o número de feridos.",
                "No topo, um poema sobre as forças da terra; no final, o nome do repórter que escreveu o texto.",
                "No topo, a ocorrência do tremor, a magnitude, o local e as vítimas; no final, dados históricos sobre abalos sísmicos antigos na região.",
                "No topo, a lista de doações de cobertores; no final, a escala Richter e o epicentro do sismo.",
                "No topo, as fotos dos animais assustados; no final, as orações sem sujeito meteorológicas."
            ],
            "Alternativa (C).",
            "Aplicar a lógica da pirâmide invertida à cobertura de desastres naturais.",
            "Verificar que a urgência máxima (magnitude, local, impacto humano) ocupa o lide, enquanto antecedentes geológicos e históricos fecham o texto."
        ),
        # Q46 (D)
        (
            "Analise o trecho com aspas:\nO coordenador da Defesa Civil afirmou: 'A tempestade causou alagamentos pontuais, mas todas as famílias em áreas de risco foram evacuadas com segurança'. Qual é a importância pedagógica desse procedimento?",
            [
                "Permite que o repórter invente falas que tornem a história mais assustadora.",
                "Evita que o coordenador precise dar entrevistas para outras emissoras de televisão.",
                "Obriga os leitores a consultarem mapas topográficos para localizar os pontos de enchente.",
                "Confere autoridade documental ao relato, distinguindo a apuração do repórter da fala oficial da autoridade pública responsável.",
                "Transforma a matéria jornalística em uma crônica lírica sobre as águas da chuva."
            ],
            "Alternativa (D).",
            "Examinar a função probatória da citação direta na cobertura de serviços de utilidade pública.",
            "Constatar que as aspas demarcam o testemunho da autoridade legítima, garantindo transparência sobre quem emitiu a informação."
        ),
        # Q47 (E)
        (
            "Considere um anúncio que circula na internet com a manchete: 'Médicos descobrem fruta milagrosa que cura todas as doenças em três dias!'. Quais elementos denunciam a provável falsidade desse conteúdo?",
            [
                "A utilização de verbos conjugados na 3ª pessoa do plural do indicativo.",
                "O fato de a matéria falar sobre frutas brasileiras da região amazônica.",
                "A menção a médicos especialistas em saúde preventiva da família.",
                "O uso de ponto de exclamação no encerramento da frase declarativa.",
                "A promessa de cura universal imediata ('todas as doenças em três dias'), o tom sensacionalista e a ausência de estudos científicos comprovados."
            ],
            "Alternativa (E).",
            "Avaliar os sinais de alerta clássicos da desinformação em saúde (panaceia universal, milagre, imediatismo).",
            "Reconhecer que alegações extraordinárias sem chancela de órgãos sanitários oficiais caracterizam fraudes e embustes digitais."
        ),
        # Q48 (A)
        (
            "Em uma notícia sobre o lançamento de um foguete espacial, o jornalista escreve no lide: 'A agência espacial lançou com êxito o foguete lunar na madrugada de terça-feira a partir da base costeira'. Qual pergunta do lide NÃO foi explicitada nesse primeiro parágrafo?",
            [
                "Por quê? (Os motivos científicos específicos e os objetivos da missão na Lua).",
                "Quem? (A agência espacial responsável pela missão tecnológica).",
                "O quê? (O lançamento bem-sucedido do foguete espacial lunar).",
                "Quando? (Na madrugada de terça-feira em horário programado).",
                "Onde? (A partir da base costeira de lançamentos aeroespaciais)."
            ],
            "Alternativa (A).",
            "Mapear as respostas presentes no lide: Quem (agência), O quê (lançamento), Quando (madrugada de terça), Onde (base costeira).",
            "Constatar que a justificativa ou objetivo detalhado da missão ('Por quê?') foi reservada para o sublide ou corpo do texto."
        ),
        # Q49 (B)
        (
            "Observe as duas formulações:\nI. 'O festival de música reuniu cinquenta mil jovens no parque da cidade.'\nII. 'O festival de música foi uma baderna caótica e ensurdecedora.'\nO que diferencia a postura dos dois emissores?",
            [
                "O emissor de I cometeu erro de contagem e o emissor de II corrigiu o número de ingressos.",
                "O emissor de I adota a objetividade do relato de fatos; o emissor de II projeta um preconceito e juízo de valor opinativo sobre o evento.",
                "Ambos os emissores escreveram frases perfeitamente neutras e de valor histórico idêntico.",
                "O emissor de II usou termos técnicos da teoria musical clássica para definir o concerto.",
                "A frase I é uma lenda urbana e a frase II é um documento de valor cartorial."
            ],
            "Alternativa (B).",
            "Comparar o registro numérico e descritivo neutro em I com o ataque pejorativo carregado de adjetivos depreciativos em II ('baderna caótica').",
            "Reconhecer o contraste entre a postura do repórter informativo e a do crítico opinativo ressentido."
        ),
        # Q50 (C)
        (
            "Em relação à checagem de fatos em imagens virais na internet, qual ferramenta ou procedimento é mais recomendado para descobrir se uma foto é antiga ou manipulada?",
            [
                "Alterar o brilho e o contraste da tela do celular para ver se a imagem clareia.",
                "Imprimir a fotografia em papel sulfite e pedir para um colega analisar com lupa.",
                "Realizar a busca reversa de imagens em motores de busca para verificar publicações anteriores e o contexto original da foto.",
                "Contar o número de pessoas retratadas na fotografia e somar com a data do dia.",
                "Acreditar que toda imagem que possui cores vivas é autêntica e recente."
            ],
            "Alternativa (C).",
            "Conhecer as práticas básicas de verificação digital e letramento midiático.",
            "Compreender que a busca reversa de imagens permite rastrear a primeira vez em que a foto apareceu na rede e identificar manipulações de contexto."
        ),
        # Q51 (D)
        (
            "Considere a manchete: 'População de abelhas nativas cai 30% em cinco anos, apontam pesquisadores'. Por que a inclusão de 'apontam pesquisadores' é essencial para a credibilidade?",
            [
                "Porque os pesquisadores exigem o pagamento de direitos autorais para citar porcentagens.",
                "Porque frases com porcentagens são gramaticalmente proibidas sem sujeitos oracionais.",
                "Porque a palavra abelhas é um substantivo coletivo que exige complemento nominal.",
                "Porque explicita a fonte científica responsável pelos dados, distinguindo a notícia de um boato infundado.",
                "Porque os leitores preferem notícias que tenham mais de dez palavras na manchete."
            ],
            "Alternativa (D).",
            "Examinar a função da atribuição de fontes nas manchetes de divulgação científica.",
            "Concluir que ancorar a informação em pesquisadores identificados comprova o rigor metodológico e a sustentação fática da notícia."
        ),
        # Q52 (E)
        (
            "Leia o trecho de um relatório jornalístico:\n'A prefeitura construiu dez creches no último ano. Contudo, essa medida paliativa é insuficiente para atender à demanda da população carente.'\nO que podemos afirmar sobre o período?",
            [
                "É um texto 100% ficcional que inventou a existência da prefeitura municipal.",
                "O período é composto por duas orações sem sujeito que tratam de fenômenos naturais.",
                "Trata-se de um poema satírico que critica a arquitetura dos edifícios públicos.",
                "Ambas as orações são fatos objetivos comprováveis por medições de engenharia.",
                "A primeira oração relata um fato (construção de dez creches); a segunda oração introduz uma opinião crítica sobre a suficiência da medida."
            ],
            "Alternativa (E).",
            "Decompor o período em seus dois eixos semânticos: o dado factual concreto (dez creches erguidas) e a ponderação política e avaliativa ('medida paliativa insuficiente').",
            "Constatar a transição explícita do fato objetivo para a crítica analítica e opinativa."
        ),
        # Q53 (A)
        (
            "Em relação ao uso de títulos interrogativos no jornalismo, como em: 'Será que o preço dos alimentos vai cair no próximo mês?', qual é o seu principal efeito no leitor?",
            [
                "Despertar a curiosidade e o interesse do público, convidando-o a ler o texto para encontrar as respostas dos especialistas.",
                "Indicar que os repórteres do jornal não sabem nada sobre o assunto e precisam de ajuda.",
                "Informar de maneira definitiva que os preços já caíram trinta por cento nos mercados.",
                "Obrigar o leitor a responder à pergunta enviando uma mensagem de texto para a redação.",
                "Substituir o uso de lide e de pirâmide invertida na organização da notícia."
            ],
            "Alternativa (A).",
            "Analisar o recurso retórico da pergunta reflexiva em títulos e manchetes de reportagens e análises econômicas.",
            "Reconhecer que a interrogação cria engajamento e antecipa o debate que será aprofundado com dados no corpo da matéria."
        ),
        # Q54 (B)
        (
            "Considere a afirmação: 'As redes sociais tornaram a comunicação mais ágil, mas aumentaram a velocidade de circulação de notícias falsas'. Que análise reflete a postura do leitor crítico?",
            [
                "Acreditar que tudo o que circula nas redes sociais é mentira e deixar de ler qualquer notícia.",
                "Reconhecer a agilidade das plataformas digitais e adotar uma postura vigilante de checagem prévia antes de compartilhar qualquer conteúdo.",
                "Achar que notícias falsas são divertidas e devem ser multiplicadas sem nenhuma preocupação.",
                "Defender que apenas jornais impressos em papel têm autorização legal para divulgar informações.",
                "Esperar que computadores façam a leitura sozinhos sem a interferência do raciocínio humano."
            ],
            "Alternativa (B).",
            "Avaliar a complexidade do ecossistema informacional contemporâneo.",
            "Concluir que a agilidade tecnológica deve ser acompanhada do discernimento crítico e da responsabilidade cidadã na verificação de fontes."
        ),
        # Q55 (C)
        (
            "Em uma matéria de jornal, o que diferencia o papel do repórter da função do colunista de opinião?",
            [
                "O repórter só trabalha aos domingos e o colunista escreve apenas de madrugada.",
                "O colunista inventa histórias de fantasia e o repórter só tira fotografias com câmeras antigas.",
                "O repórter foca na apuração e no relato objetivo dos fatos; o colunista tem espaço assinado para opinar, interpretar e analisar os acontecimentos.",
                "O repórter deve usar apenas verbos no futuro e o colunista só pode usar verbos no pretérito.",
                "Nenhum dos dois tem ligação com o jornalismo profissional e ambos atuam como atores."
            ],
            "Alternativa (C).",
            "Diferenciar os papéis editoriais em uma publicação jornalística profissional.",
            "Reconhecer que o repórter responde pelo compromisso fático da apuração, enquanto o colunista de opinião expressa sua visão crítica assinada."
        ),
        # Q56 (D)
        (
            "Analise a manchete: 'Descoberta de nova espécie de rã na Mata Atlântica surpreende biólogos do mundo inteiro'. Qual termo funciona como elemento de atração expressiva na frase?",
            [
                "Atlântica",
                "espécie",
                "rã",
                "surpreende",
                "Mata"
            ],
            "Alternativa (D).",
            "Identificar o verbo predicador que dinamiza a manchete e valoriza o ineditismo do achado.",
            "Constatar que 'surpreende' mobiliza o interesse público e reforça a relevância extraordinária do evento científico."
        ),
        # Q57 (E)
        (
            "Considere o texto: 'O museu de artes recebeu cinquenta mil visitantes no fim de semana. Esse sucesso retumbante comprova que a exposição foi a melhor de toda a década.' O que a frase 'Esse sucesso retumbante comprova...' revela?",
            [
                "Uma fórmula matemática de cálculo de público por metro quadrado.",
                "A citação de um artigo de lei publicado no diário oficial do município.",
                "Um dado objetivo que foi registrado em ata pelo diretor financeiro.",
                "Uma frase com duplo sentido intencional para promover piadas no rádio.",
                "Um salto interpretativo que transforma um número real (fato) em uma exaltação opinativa exagerada e subjetiva."
            ],
            "Alternativa (E).",
            "Analisar a articulação entre o dado empírico inicial e a conclusão subsequente.",
            "Reconhecer a introdução de linguagem modalizadora ('sucesso retumbante', 'melhor de toda a década') que excede o relato estritamente fático."
        ),
        # Q58 (A)
        (
            "Por que os jornais profissionais mantêm uma seção específica para 'Erramos' ou 'Retificações'?",
            [
                "Para demonstrar compromisso ético com a verdade e reparar equívocos fáticos cometidos em edições anteriores com transparência.",
                "Para preencher o espaço que sobrou quando os anúncios publicitários foram cancelados.",
                "Para fazer piadas sobre as falhas cometidas pelos estagiários da redação.",
                "Para desafiar os leitores a encontrarem outros erros de ortografia no jornal.",
                "Para evitar pagar impostos devidos aos governos estadual e federal."
            ],
            "Alternativa (A).",
            "Compreender a autocrítica e a responsabilidade social como pilares deontológicos do jornalismo sério.",
            "Constatar que corrigir publicamente os próprios enganos reforça a credibilidade institucional perante o público leitor."
        ),
        # Q59 (B)
        (
            "Observe as duas afirmações sobre a vacinação infantil:\n1. 'A taxa de vacinação contra o sarampo atingiu 82% no estado este ano.'\n2. 'É inaceitável e preocupante que a taxa de vacinação tenha ficado em 82%.'\nQual é a relação lógica e discursiva entre 1 e 2?",
            [
                "1 e 2 são opiniões médicas divergentes sobre a eficácia biológica da vacina.",
                "1 apresenta o dado fático mensurável e 2 formula a avaliação crítica sobre o risco coletivo decorrente dessa porcentagem.",
                "1 é uma mentira criada por redes sociais e 2 é uma verdade revelada por profetas antigos.",
                "Ambas as frases foram extraídas de poemas líricos infantis sem base científica.",
                "2 é a causa mecânica que provocou a queda registrada na afirmação 1."
            ],
            "Alternativa (B).",
            "Identificar em 1 a estatística objetiva fornecida pelos órgãos de saúde pública.",
            "Reconhecer em 2 a reação opinativa legítima de especialistas que consideram a cobertura insuficiente para a imunidade coletiva."
        ),
        # Q60 (C)
        (
            "Qual síntese expressa com máxima precisão o benefício do estudo do campo jornalístico para o aluno de 6º ano?",
            [
                "Serve apenas para aprender a cortar tirinhas de jornal e colar em cartolinas escolares.",
                "Prepara o estudante exclusivamente para prestar concursos públicos de nível superior no futuro.",
                "Desenvolve a capacidade crítica de diferenciar fato de opinião, blindando o jovem contra a desinformação e formando cidadãos conscientes.",
                "Substitui a necessidade de estudar literatura e gramática no currículo de língua portuguesa.",
                "Garante que todos os alunos devam seguir a carreira profissional de jornalistas esportivos."
            ],
            "Alternativa (C).",
            "Sintetizar o propósito formativo e cidadão das habilidades BNCC de análise do campo jornalístico-midiático.",
            "Reconhecer que dominar a distinção entre fato e opinião e os mecanismos da notícia capacita o jovem a navegar com lucidez e autonomia pelo mundo contemporâneo."
        )
    ]

    all_q = []
    # 1-20
    for idx, (enunc, alts, res) in enumerate(q_data_basico, 1):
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

        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EF06LP01 | dificuldade: {dif} | objeto: campo-jornalistico-centralidade-noticia -->\n"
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

- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília: MEC/SEB, 2018.
- CHAPARRO, Manuel Carlos. **Sotaques D’Aquém e D’Além-Mar: Travessias para uma Nova Teoria dos Gêneros Jornalísticos**. São Paulo: Summus, 2008.
- KOVACH, Bill; ROSENSTIEL, Tom. **Os Elementos do Jornalismo: O que os Jornalistas Devem Saber e o Público Deve Exigir**. 4. ed. São Paulo: Geração Editorial, 2017.
- LAGE, Nilson. **A Estrutura da Notícia**. 6. ed. São Paulo: Ática, 2011.
- MEDINA, Cremilda. **Notícia: Um Produto à Venda**. São Paulo: Summus, 2014.
"""

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(body)
    print("temp_draft.md escrito com sucesso.")

if __name__ == "__main__":
    generate()

# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação Automática - Língua Portuguesa (5º Ano)
Capítulo 08: Semântica: Polissemia, Sinonímia, Antonímia e Uso do Dicionário
60 Questões no Padrão-Ouro (20 Básicas, 20 Intermediárias, 20 Difíceis)
Linguagem simples, direta e adequada aos 10 anos (5º Ano EF1).
"""

import os, sys, subprocess, re, difflib
from collections import Counter

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
VALIDATOR = os.path.join(BASE_DIR, "validador_educamob.py")
DEST_DIR = os.path.join(BASE_DIR, r"content\fundamental-1\5-ano\lingua-portuguesa\cap-08-semantica-polissemia-dicionario\ebooks")
DEST_FILE = os.path.join(DEST_DIR, "ef05lp02-semantica-polissemia-exercicios.md")
TEMP_FILE = os.path.join(BASE_DIR, "temp_draft.md")

OBJETO_SLUG = "semantica-polissemia-sinonimia-dicionario"
HAB = "EF05LP02"

questions = [
    # ==========================================
    # NÍVEL BÁSICO (q01 - q20)
    # ==========================================
    {
        "id": 1, "dif": "basico", "gab": "A",
        "enunciado": "A parte do estudo da língua que investiga o significado e o sentido das palavras e frases é chamada de:",
        "a": "Semântica.",
        "b": "Pontuação.",
        "c": "Caligrafia.",
        "d": "Numeração.",
        "e": "Geometria.",
        "res": "Alternativa (A). A Semântica é a área que estuda os significados que as palavras, expressões e frases constroem."
    },
    {
        "id": 2, "dif": "basico", "gab": "B",
        "enunciado": "Quando uma mesma palavra pode ter vários significados diferentes conforme a frase (como a palavra 'banco'), temos a:",
        "a": "Abreviatura.",
        "b": "Polissemia.",
        "c": "Pontuação final.",
        "d": "Ordem alfabética.",
        "e": "Divisão de sílabas.",
        "res": "Alternativa (B). Polissemia (muitos sentidos) é a capacidade de uma única palavra apresentar vários significados de acordo com o contexto."
    },
    {
        "id": 3, "dif": "basico", "gab": "C",
        "enunciado": "Em 'Sentei no banco da praça' e 'Meu pai foi ao banco pagar uma conta', o que nos ajuda a saber o sentido de 'banco'?",
        "a": "O tamanho da letra usada no papel.",
        "b": "A quantidade de vogais da palavra.",
        "c": "O contexto da frase em que a palavra aparece.",
        "d": "O ponto final colocado na linha.",
        "e": "A cor da caneta do estudante.",
        "res": "Alternativa (C). É sempre o contexto (as palavras ao redor e a situação) que mostra qual sentido da palavra está sendo usado."
    },
    {
        "id": 4, "dif": "basico", "gab": "D",
        "enunciado": "Na frase 'O marceneiro bateu o martelo na cabeça do prego', a palavra 'cabeça' significa:",
        "a": "A parte superior do corpo humano.",
        "b": "O líder de uma equipe esportiva.",
        "c": "Uma pessoa muito inteligente em cálculos.",
        "d": "A parte de cima achatada do prego de metal.",
        "e": "Uma quantidade de gado na fazenda.",
        "res": "Alternativa (D). Pelo contexto ('martelo' e 'prego'), 'cabeça' refere-se à extremidade superior da peça de metal."
    },
    {
        "id": 5, "dif": "basico", "gab": "E",
        "enunciado": "Palavras que possuem significados muito parecidos ou equivalentes, como 'belo' e 'bonito' ou 'morar' e 'residir', são:",
        "a": "Antônimos.",
        "b": "Parônimos.",
        "c": "Sinais gráficos.",
        "d": "Verbos no futuro.",
        "e": "Sinônimos.",
        "res": "Alternativa (E). Sinônimos são palavras diferentes que apresentam sentidos próximos ou semelhantes."
    },
    {
        "id": 6, "dif": "basico", "gab": "A",
        "enunciado": "Palavras que apresentam sentidos contrários e opostos entre si, como 'claro' e 'escuro' ou 'rápido' e 'lento', são chamadas de:",
        "a": "Antônimos.",
        "b": "Sinônimos.",
        "c": "Verbetes.",
        "d": "Abreviaturas.",
        "e": "Pronomes.",
        "res": "Alternativa (A). Antônimos são palavras que expressam ideias opostas dentro de um mesmo tema."
    },
    {
        "id": 7, "dif": "basico", "gab": "B",
        "enunciado": "Qual prefixo foi colocado no começo da palavra 'feliz' para formar o seu antônimo 'infeliz'?",
        "a": "Des-.",
        "b": "In-.",
        "c": "Re-.",
        "d": "Sub-.",
        "e": "Pos-.",
        "res": "Alternativa (B). O prefixo de negação 'in-' (ou 'im-') junta-se à palavra para formar o sentido contrário ('feliz -> infeliz')."
    },
    {
        "id": 8, "dif": "basico", "gab": "C",
        "enunciado": "Assinale o par de palavras em que o antônimo foi formado pelo acréscimo do prefixo de oposição 'des-':",
        "a": "Certo e errado.",
        "b": "Alto e baixo.",
        "c": "Fazer e desfazer.",
        "d": "Possível e impossível.",
        "e": "Bom e mau.",
        "res": "Alternativa (C). O prefixo 'des-' indica ação contrária ou negação ao transformar 'fazer' em 'desfazer'."
    },
    {
        "id": 9, "dif": "basico", "gab": "D",
        "enunciado": "No dicionário, cada palavra explicada com seus vários significados numerados, exemplos e classe gramatical chama-se:",
        "a": "Índice final.",
        "b": "Capa dura.",
        "c": "Margem direita.",
        "d": "Verbete.",
        "e": "Reticências.",
        "res": "Alternativa (D). Cada bloco informativo de uma palavra catalogada no dicionário recebe o nome de verbete."
    },
    {
        "id": 10, "dif": "basico", "gab": "E",
        "enunciado": "Em qual ordem as palavras aparecem organizadas dentro de um dicionário da Língua Portuguesa?",
        "a": "Por tamanho, das menores para as maiores.",
        "b": "Por importância nas aulas de ciências.",
        "c": "Pela data em que foram inventadas.",
        "d": "Misturadas sem nenhuma regra fixa.",
        "e": "Em rigorosa ordem alfabética (de A até Z).",
        "res": "Alternativa (E). Os dicionários organizam os verbetes em ordem alfabética (observando a 1ª letra, a 2ª letra, a 3ª letra e assim por diante)."
    },
    {
        "id": 11, "dif": "basico", "gab": "A",
        "enunciado": "Em 'Fomos ao concerto da orquestra' e 'Fizemos o conserto da bicicleta', por que usamos C na primeira e S na segunda?",
        "a": "Porque 'concerto' com C é apresentação musical e 'conserto' com S é reparo de algo quebrado.",
        "b": "Porque as duas palavras têm o mesmo significado e podem ser trocadas.",
        "c": "Porque antes de bicicleta toda palavra deve ser escrita com S.",
        "d": "Porque 'concerto' com C significa loja de ferramentas.",
        "e": "Porque 'conserto' com S significa cantar em um coral.",
        "res": "Alternativa (A). São palavras de mesmo som e escritas diferentes: 'concerto' (com C) refere-se à música; 'conserto' (com S) refere-se a arrumar um objeto."
    },
    {
        "id": 12, "dif": "basico", "gab": "B",
        "enunciado": "Na conversa do dia a dia, a palavra 'massa' pode significar macarrão. Já na aula de Ciências, 'massa' significa:",
        "a": "Um grupo grande de torcedores no estádio.",
        "b": "A quantidade de matéria de um corpo, medida em quilogramas.",
        "c": "Uma receita de pão doce caseiro.",
        "d": "Uma gíria para dizer que algo é muito legal.",
        "e": "O tempero colocado na salada do almoço.",
        "res": "Alternativa (B). Na linguagem científica da Física e da Química, 'massa' tem um sentido único e exato: a quantidade de matéria medida em quilogramas."
    },
    {
        "id": 13, "dif": "basico", "gab": "C",
        "enunciado": "Para medir quantos metros tem uma mesa, devemos escrever 'comprimento' (com O) ou 'cumprimento' (com U)?",
        "a": "Cumprimento com U, porque indica saudação educada.",
        "b": "Qualquer um dos dois, pois têm o mesmo sentido.",
        "c": "Comprimento com O, porque se refere a tamanho e medida de extensão.",
        "d": "Cumprimento com U, porque vem da palavra comprido.",
        "e": "Comprimento com O, porque significa dar bom-dia a alguém.",
        "res": "Alternativa (C). 'Comprimento' (com O, de comprido) indica medida e tamanho; 'cumprimento' (com U) indica saudação ou ato de cumprir uma tarefa."
    },
    {
        "id": 14, "dif": "basico", "gab": "D",
        "enunciado": "No verbete do dicionário, o que significa a abreviatura '[s. m.]' colocada logo depois da palavra 'banco'?",
        "a": "Sentido musical.",
        "b": "Sílaba maior.",
        "c": "Sinal matemático.",
        "d": "Substantivo masculino.",
        "e": "Som muito alto.",
        "res": "Alternativa (D). A abreviatura 's. m.' informa a classe gramatical e o gênero da palavra: substantivo masculino."
    },
    {
        "id": 15, "dif": "basico", "gab": "E",
        "enunciado": "Em 'O cavaleiro montou em seu cavalo branco', qual peça vai no lombo do animal: 'cela' (com C) ou 'sela' (com S)?",
        "a": "Cela com C, que significa pequeno quarto fechado.",
        "b": "Cela com C, que significa assento de couro.",
        "c": "As duas formas estão corretas para o cavalo.",
        "d": "Nenhuma das duas existe no dicionário.",
        "e": "Sela com S, que significa o assento colocado sobre o cavalo.",
        "res": "Alternativa (E). 'Sela' (com S) é o assento de montaria; já 'cela' (com C) é o pequeno quarto de prisão ou mosteiro."
    },
    {
        "id": 16, "dif": "basico", "gab": "A",
        "enunciado": "Na linguagem das Ciências Biológicas, o que significa a palavra 'célula'?",
        "a": "A menor unidade viva que forma o corpo de todos os seres vivos.",
        "b": "Uma sala pequena onde os monges costumam rezar.",
        "c": "Um aparelho de telefone portátil usado para ligar.",
        "d": "Uma bateria de carro guardada na oficina.",
        "e": "Um grupo de rimas dentro de um poema.",
        "res": "Alternativa (A). Na Biologia, 'célula' designa com precisão a unidade fundamental que compõe os seres vivos."
    },
    {
        "id": 17, "dif": "basico", "gab": "B",
        "enunciado": "Quando dizemos 'O homem educado abriu a porta com gentileza', devemos chamá-lo de 'cavaleiro' ou 'cavalheiro'?",
        "a": "Cavaleiro, pois ele está andando a cavalo.",
        "b": "Cavalheiro, que significa homem gentil, educado e cortês.",
        "c": "Cavaleiro, que significa pessoa que mora na cidade.",
        "d": "Cavalheiro, que significa competidor de hipismo.",
        "e": "Tanto faz, pois as duas palavras são idênticas.",
        "res": "Alternativa (B). São palavras parecidas (parônimas): 'cavalheiro' (com LH) é o homem cortês e educado; 'cavaleiro' (com L) é quem monta a cavalo."
    },
    {
        "id": 18, "dif": "basico", "gab": "C",
        "enunciado": "Em 'Esperamos o ônibus no ponto final da rua', a palavra polissêmica 'ponto' tem o sentido de:",
        "a": "Sinal gráfico que termina uma frase.",
        "b": "Costura feita pelo médico em um machucado.",
        "c": "Local de parada para embarque e desembarque de passageiros.",
        "d": "Nota ganha pelo aluno em uma prova escolar.",
        "e": "Figura da geometria que não tem dimensão.",
        "res": "Alternativa (C). Diante das palavras 'ônibus' e 'rua', o sentido ativado para 'ponto' é o de parada de transporte público."
    },
    {
        "id": 19, "dif": "basico", "gab": "D",
        "enunciado": "Onde a cozinheira guarda os pacotes de arroz e feijão da casa: na 'dispensa' (com I) ou na 'despensa' (com E)?",
        "a": "Na dispensa com I, que é o armário de comida.",
        "b": "Em qualquer uma, pois o som das duas é parecido.",
        "c": "Na dispensa com I, que significa licença do trabalho.",
        "d": "Na despensa com E, que é o cômodo ou armário onde se guardam alimentos.",
        "e": "Na despensa com E, que significa liberar um aluno da aula.",
        "res": "Alternativa (D). 'Despensa' (com E) é o local de guardar mantimentos; 'dispensa' (com I) é o ato de dispensar ou dar licença."
    },
    {
        "id": 20, "dif": "basico", "gab": "E",
        "enunciado": "Qual é o antônimo (sentido oposto) da palavra 'fértil' na frase 'Aquele terreno da fazenda é muito fértil'?",
        "a": "Produtivo.",
        "b": "Verde.",
        "c": "Molhado.",
        "d": "Rico.",
        "e": "Estéril (terra que não produz plantas).",
        "res": "Alternativa (E). O oposto de um solo 'fértil' (produtivo) é um solo 'estéril' (que não gera frutos nem vegetação)."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 - q40)
    # ==========================================
    {
        "id": 21, "dif": "intermediario", "gab": "A",
        "enunciado": "No estudo do signo linguístico (de Saussure), qual é a diferença entre o 'significante' e o 'significado' da palavra 'casa'?",
        "a": "O significante são os sons e as letras (c-a-s-a), e o significado é a ideia de moradia que se forma em nossa mente.",
        "b": "O significante é o telhado de tijolos, e o significado é a quantidade de sílabas da palavra.",
        "c": "Ambos representam apenas o desenho colorido da casa no papel.",
        "d": "O significante é o antônimo de rua, e o significado é o ponto final.",
        "e": "Não existe nenhuma relação entre os sons da palavra e a ideia na mente.",
        "res": "Alternativa (A). Todo signo linguístico une duas faces: a forma material de letras/sons (significante) e o conceito mental (significado)."
    },
    {
        "id": 22, "dif": "intermediario", "gab": "B",
        "enunciado": "Qual é a principal diferença entre uma palavra usada na conversa cotidiana e a mesma palavra usada na linguagem científica?",
        "a": "Na conversa cotidiana é proibido usar palavras com mais de dois sentidos.",
        "b": "A linguagem cotidiana aceita sentidos figurados e variados, enquanto a ciência exige um significado único e exato.",
        "c": "A ciência inventa gírias novas todos os dias para confundir os leitores.",
        "d": "As palavras científicas não aparecem em nenhum dicionário da língua.",
        "e": "Na conversa do dia a dia só podemos falar usando fórmulas matemáticas.",
        "res": "Alternativa (B). Enquanto a fala comum é flexível e cheia de sentidos figurados, a ciência precisa de precisão (um único sentido exato para cada termo)."
    },
    {
        "id": 23, "dif": "intermediario", "gab": "C",
        "enunciado": "Um aluno segurou uma mochila pesada parado no mesmo lugar por dez minutos e disse que realizou muito 'trabalho'. Para a Física:",
        "a": "Ele realizou trabalho máximo porque seus braços ficaram cansados.",
        "b": "Trabalho na Física significa conseguir um emprego remunerado.",
        "c": "Não houve trabalho físico, pois na ciência só existe trabalho quando a força provoca deslocamento (movimento) do objeto.",
        "d": "Qualquer esforço mental para ler um livro é medido como trabalho mecânico.",
        "e": "O sentido científico de trabalho é exatamente igual ao cansaço muscular.",
        "res": "Alternativa (C). Na conversa comum, 'trabalho' é esforço ou emprego; mas na Física só há trabalho quando a força move o corpo de lugar."
    },
    {
        "id": 24, "dif": "intermediario", "gab": "D",
        "enunciado": "Compare o termo 'raiz' em: 1. 'A raiz absorve água do solo.' / 2. 'A raiz quadrada de 9 é 3.' / 3. 'Tenho orgulho das minhas raízes familiares.'",
        "a": "Nas três frases a palavra raiz tem sentido de conta matemática.",
        "b": "Apenas a frase 3 apresenta um uso científico de laboratório.",
        "c": "As frases 1 e 2 são gírias informais sem precisão técnica.",
        "d": "A frase 1 traz o sentido científico da Botânica; a 2 traz o sentido da Matemática; e a 3 traz o sentido figurado cotidiano de origem.",
        "e": "A palavra raiz mudou de escrita e de som em cada uma das frases.",
        "res": "Alternativa (D). A mesma palavra polissêmica assume sentido técnico na Biologia (órgão da planta), na Matemática (operação) e sentido figurado na fala comum (origem)."
    },
    {
        "id": 25, "dif": "intermediario", "gab": "E",
        "enunciado": "Por que os verbos 'falecer', 'morrer' e a expressão 'bater as botas', mesmo tendo sentidos parecidos, não podem ser trocados em qualquer texto?",
        "a": "Porque são palavras antônimas que indicam o nascimento de alguém.",
        "b": "Porque 'falecer' é uma gíria proibida nos jornais e hospitais.",
        "c": "Porque 'morrer' só pode ser usado para plantas e objetos de plástico.",
        "d": "Porque sinônimos nunca possuem o mesmo significado básico.",
        "e": "Porque cada sinônimo tem um grau de formalidade diferente: 'falecer' é formal e respeitoso, enquanto 'bater as botas' é informal.",
        "res": "Alternativa (E). Não existem sinônimos perfeitos para todas as situações; devemos escolher a palavra de acordo com a seriedade e o respeito do momento."
    },
    {
        "id": 26, "dif": "intermediario", "gab": "A",
        "enunciado": "Analise as frases com 'sessão', 'seção' e 'cessão': Qual alternativa preenche corretamente: 'Fui à _____ de cinema depois de passar na _____ de brinquedos'?",
        "a": "Sessão (tempo de duração de um filme ou reunião) e seção (setor ou divisão de uma loja).",
        "b": "Seção (filme) e cessão (divisão de loja).",
        "c": "Cessão (reunião) e sessão (repartição pública).",
        "d": "Sessão (doação) e sessão (departamento).",
        "e": "Seção (cinema) e seção (loja), pois só existe uma forma escrita.",
        "res": "Alternativa (A). 'Sessão' (com SS) indica o tempo de um espetáculo ou reunião; 'seção' (com Ç) indica setor/parte; e 'cessão' (com C inicial) indica ato de ceder."
    },
    {
        "id": 27, "dif": "intermediario", "gab": "B",
        "enunciado": "Qual frase emprega corretamente o par de palavras parecidas 'tráfego' (com F) e 'tráfico' (sem F)?",
        "a": "O tráfico de ônibus e carros estava lento na avenida principal hoje.",
        "b": "O tráfego de veículos ficou intenso na ponte, e a polícia combateu o tráfico ilegal de animais silvestres.",
        "c": "A polícia prendeu os criminosos acusados de tráfego de mercadorias proibidas.",
        "d": "O semáforo organiza o tráfico de pedestres em frente à escola.",
        "e": "As duas palavras significam trânsito livre nas rodovias brasileiras.",
        "res": "Alternativa (B). 'Tráfego' refere-se sempre ao trânsito e circulação de veículos; já 'tráfico' designa comércio clandestino e ilegal."
    },
    {
        "id": 28, "dif": "intermediario", "gab": "C",
        "enunciado": "Em uma notícia sobre tempestade: 'A defesa civil avisou que o risco de alagamento era _____'. Usa-se 'eminente' ou 'iminente'?",
        "a": "Eminente (com E), porque significa que a chuva é muito famosa.",
        "b": "Eminente (com E), porque significa algo que vai acontecer agora mesmo.",
        "c": "Iminente (com I), porque significa algo que está prestes a acontecer imediatamente.",
        "d": "Iminente (com I), porque significa uma pessoa ilustre e importante.",
        "e": "Qualquer uma das duas, pois são sinônimos de chuva forte.",
        "res": "Alternativa (C). 'Iminente' (com I) é aquilo que está prestes a ocorrer; 'eminente' (com E) é um adjetivo que significa ilustre, notável, excelente."
    },
    {
        "id": 29, "dif": "intermediario", "gab": "D",
        "enunciado": "Observe: 1. 'Peguei uma colher de sopa na gaveta.' / 2. 'Fomos ao pomar colher laranjas maduras.' As palavras destacadas têm:",
        "a": "O mesmo som fechado e a mesma classe de substantivo.",
        "b": "Escritas diferentes e significados iguais.",
        "c": "Apenas sentido figurado de astronomia.",
        "d": "A mesma escrita (homógrafas), mas pronúncias e classes diferentes (substantivo na 1 e verbo na 2).",
        "e": "Relações de antonímia por causa do prefixo des-.",
        "res": "Alternativa (D). 'A colher' (substantivo, som fechado) e 'colher' (verbo, som aberto) escrevem-se exatamente igual, mas mudam de som e de classe."
    },
    {
        "id": 30, "dif": "intermediario", "gab": "E",
        "enunciado": "Ao ler 'O foguete entrou na órbita da Lua', o aluno achou no dicionário: '1. Anat. Cavidade do olho; 2. Astr. Caminho de um astro'. Qual escolher?",
        "a": "O significado 1, porque todo foguete possui olhos humanos.",
        "b": "Nenhum dos dois, pois o dicionário sempre traz informações erradas.",
        "c": "Os dois significados ao mesmo tempo para misturar biologia e espaço.",
        "d": "Apenas a primeira linha do verbete, sem ler o restante.",
        "e": "O significado 2, pois a abreviatura 'Astr.' (Astronomia) combina com o contexto de foguete e Lua.",
        "res": "Alternativa (E). Ao consultar o dicionário, nunca devemos parar no significado número 1; é preciso ler todas as opções e escolher a que combina com o texto."
    },
    {
        "id": 31, "dif": "intermediario", "gab": "A",
        "enunciado": "No dicionário, para que servem as abreviaturas como 'Geol.' (Geologia), 'Inform.' (Informática) e 'Biol.' (Biologia) antes de uma explicação?",
        "a": "Para avisar que aquele significado pertence ao vocabulário científico de uma área específica de estudo.",
        "b": "Para mostrar que aquelas palavras estão escritas com erro de ortografia.",
        "c": "Para indicar o nome do autor que desenhou a capa do dicionário.",
        "d": "Para proibir que estudantes do quinto ano leiam aquela página.",
        "e": "Para separar as sílabas das palavras estrangeiras.",
        "res": "Alternativa (A). Essas etiquetas técnicas indicam em qual ciência ou área especializada a palavra assume aquele significado exato."
    },
    {
        "id": 32, "dif": "intermediario", "gab": "B",
        "enunciado": "Compare o uso de 'vírus': 1. 'O médico explicou que a gripe é causada por um vírus.' / 2. 'O computador travou porque pegou um vírus.'",
        "a": "Na frase 1 o sentido é da informática; na frase 2 é da medicina.",
        "b": "Na frase 1 está o sentido biológico original; na frase 2 o termo foi levado por semelhança para a informática (programa malicioso).",
        "c": "O vírus do computador é um ser vivo que dá espirros no teclado.",
        "d": "As duas frases usam a palavra vírus com sentido de peça de madeira.",
        "e": "Na linguagem científica da Biologia, vírus significa qualquer defeito elétrico.",
        "res": "Alternativa (B). Da Biologia (agente infeccioso microscópico), a palavra 'vírus' ganhou por polissemia um novo sentido na tecnologia (código que infecta sistemas)."
    },
    {
        "id": 33, "dif": "intermediario", "gab": "C",
        "enunciado": "Qual é a diferença de significado entre 'censo' (com C) e 'senso' (com S)?",
        "a": "Censo com C é ter juízo; senso com S é a contagem de moradores.",
        "b": "Ambos significam fazer uma festa de aniversário na escola.",
        "c": "Censo com C é a pesquisa que conta a população (como o Censo do IBGE); senso com S é juízo, raciocínio (como bom senso).",
        "d": "Censo com C é um assento de cavalo; senso com S é uma prisão.",
        "e": "Censo com C é o verbo sentar; senso com S é o adjetivo sensível.",
        "res": "Alternativa (C). São homônimos de mesmo som: 'censo' (com C) é o recenseamento estatístico da população; 'senso' (com S) é discernimento ou juízo."
    },
    {
        "id": 34, "dif": "intermediario", "gab": "D",
        "enunciado": "Por que não podemos dizer que o antônimo da palavra 'triste' é a palavra 'alto'?",
        "a": "Porque 'alto' começa com a letra A e 'triste' começa com T.",
        "b": "Porque palavras tristes não possuem nenhum antônimo na língua.",
        "c": "Porque 'alto' é um verbo e 'triste' é um pronome pessoal.",
        "d": "Porque o antônimo precisa estar no mesmo campo de sentido: 'triste' opõe-se a 'alegre' (sentimento), e 'alto' opõe-se a 'baixo' (altura).",
        "e": "Porque 'alto' e 'triste' são palavras sinônimas de mesmo significado.",
        "res": "Alternativa (D). A oposição dos antônimos atua dentro da mesma ideia: sentimento contra sentimento ('triste / alegre'), medida contra medida ('alto / baixo')."
    },
    {
        "id": 35, "dif": "intermediario", "gab": "E",
        "enunciado": "Em qual das alternativas todas as palavras formam seus antônimos usando corretamente os prefixos 'in-', 'im-' ou 'i-'?",
        "a": "Feliz -> desfeliz; possível -> despossível; legal -> deslegal.",
        "b": "Feliz -> afeliz; possível -> inpossível (com N); legal -> imlegal.",
        "c": "Feliz -> refeliz; possível -> subpossível; legal -> ilegal.",
        "d": "Feliz -> infeliz; possível -> inpossível (com N); legal -> inlegal.",
        "e": "Feliz -> infeliz; possível -> impossível (com M antes de P); legal -> ilegal.",
        "res": "Alternativa (E). O prefixo assume a forma 'in-' (infeliz), muda para 'im-' antes de P e B (impossível) e fica 'i-' antes de L e R (ilegal)."
    },
    {
        "id": 36, "dif": "intermediario", "gab": "A",
        "enunciado": "Na fala comum dizemos: 'Tenha força para superar esse momento difícil!'. Já nas aulas de Ciências, 'força' significa:",
        "a": "Uma ação física capaz de tirar um corpo do repouso, mudar sua velocidade ou deformá-lo.",
        "b": "Apenas a coragem emocional que sentimos no coração.",
        "c": "A quantidade de água que cabe dentro de uma garrafa.",
        "d": "Um elogio feito para animar um amigo triste.",
        "e": "O tempo que o Sol leva para iluminar a Terra.",
        "res": "Alternativa (A). Enquanto no cotidiano 'força' equivale a coragem ou ânimo, na Física é a grandeza capaz de alterar o movimento de um corpo."
    },
    {
        "id": 37, "dif": "intermediario", "gab": "B",
        "enunciado": "No verbete 'ban.co', por que algumas frases aparecem escritas em letra inclinada (itálico) depois da definição?",
        "a": "Para mostrar que aquelas frases nunca devem ser usadas pelos alunos.",
        "b": "Para dar exemplos práticos de como a palavra é usada naquele sentido dentro de uma frase.",
        "c": "Para indicar a língua estrangeira de onde a palavra veio há mil anos.",
        "d": "Para substituir a ordem alfabética das páginas seguintes.",
        "e": "Para separar os substantivos masculinos dos verbos.",
        "res": "Alternativa (B). Os exemplos em itálico no verbete ilustram o uso real da palavra em cada um dos seus significados."
    },
    {
        "id": 38, "dif": "intermediario", "gab": "C",
        "enunciado": "O que têm em comum os diversos sentidos da palavra polissêmica 'cabeça' (cabeça humana, cabeça do prego, cabeça da equipe)?",
        "a": "Não têm nada em comum; foram juntados por puro erro de digitação.",
        "b": "Todos indicam partes feitas de ferro e madeira.",
        "c": "Todos guardam uma semelhança com a ideia principal de 'parte superior, de comando ou da ponta'.",
        "d": "Todos pertencem exclusivamente à linguagem da Medicina.",
        "e": "Todos são verbos conjugados no tempo passado.",
        "res": "Alternativa (C). Na polissemia, os diferentes sentidos de uma mesma palavra mantêm um fio de semelhança com a ideia original."
    },
    {
        "id": 39, "dif": "intermediario", "gab": "D",
        "enunciado": "Em 'Eu almoço ao meio-dia' e 'O almoço estava saboroso', o que muda na palavra 'almoço' da primeira para a segunda frase?",
        "a": "Muda a escrita, pois uma se escreve com SS e a outra com Ç.",
        "b": "Ambas têm o som fechado de 'ô' e são substantivos.",
        "c": "Na primeira é um adjetivo e na segunda é uma preposição.",
        "d": "Na primeira tem som aberto ('ó') e é verbo; na segunda tem som fechado ('ô') e é substantivo.",
        "e": "Na primeira significa jantar e na segunda significa café da manhã.",
        "res": "Alternativa (D). São palavras de mesma grafia (homógrafas) que se diferenciam pela pronúncia aberta no verbo ('eu almóço') e fechada no substantivo ('o almôço')."
    },
    {
        "id": 40, "dif": "intermediario", "gab": "E",
        "enunciado": "Como a história da palavra 'você' (que veio de 'Vossa Mercê -> Vosmecê -> Você') mostra que a língua muda com o tempo?",
        "a": "Mostra que as palavras nunca mudam de forma nem de sentido.",
        "b": "Prova que hoje em dia ninguém mais consegue conversar em português.",
        "c": "Indica que 'você' só pode ser usado para falar com reis e imperadores.",
        "d": "Mostra que o dicionário proíbe palavras que vieram do passado.",
        "e": "Mostra que tanto a forma quanto o uso das palavras evoluem ao longo dos séculos conforme a sociedade se transforma.",
        "res": "Alternativa (E). A língua é viva: um tratamento que antes era solene para reis ('Vossa Mercê') transformou-se no pronome cotidiano 'você'."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 - q60)
    # ==========================================
    {
        "id": 41, "dif": "dificil", "gab": "A",
        "enunciado": "Analise as frases: I. 'O engenheiro mediu o _____ da ponte.' / II. 'Eles trabalharam pelo _____ das regras.' Quais palavras completam?",
        "a": "I. comprimento (medida de extensão); II. cumprimento (ato de cumprir um dever).",
        "b": "I. cumprimento; II. comprimento.",
        "c": "I. comprimento; II. comprimento.",
        "d": "I. cumprimento; II. cumprimento.",
        "e": "I. tráfego; II. tráfico.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Na frase I, medir a ponte refere-se ao tamanho físico em metros, exigindo 'comprimento' (com O).\n\n- **Etapa 2:** Na frase II, obedecer e realizar as regras deriva do verbo cumprir, exigindo 'cumprimento' (com U)."
    },
    {
        "id": 42, "dif": "dificil", "gab": "B",
        "enunciado": "Compare a palavra 'peso' e 'massa': Na feira dizemos 'Comprei dois quilos de peso de batata', mas na Ciência dizemos que 2 kg é a:",
        "a": "Velocidade da batata, pois massa significa apenas macarrão.",
        "b": "Massa da batata (quantidade de matéria invariável), enquanto peso na Física é a força da gravidade que puxa o corpo.",
        "c": "Célula da batata, que muda de acordo com o planeta.",
        "d": "Órbita da batata ao redor da balança da feira.",
        "e": "Força muscular do feirante medida em metros.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Na fala popular, costumamos misturar 'peso' e 'massa' como se fossem a mesma coisa.\n\n- **Etapa 2:** Na linguagem científica, quilograma mede a 'massa' (quantidade de matéria), enquanto 'peso' é a força gravitacional."
    },
    {
        "id": 43, "dif": "dificil", "gab": "C",
        "enunciado": "Complete as três lacunas com a grafia certa: 1. 'A _____ de teatro lotou.' / 2. 'Comprei livros na _____ infantil.' / 3. 'A prefeitura fez a _____ do terreno.'",
        "a": "1. seção; 2. sessão; 3. cessão.",
        "b": "1. cessão; 2. seção; 3. sessão.",
        "c": "1. sessão (tempo do espetáculo); 2. seção (setor da livraria); 3. cessão (ato de ceder o terreno).",
        "d": "1. sessão; 2. cessão; 3. seção.",
        "e": "1. seção; 2. seção; 3. seção.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** O espetáculo de teatro tem duração no tempo ('sessão'), e a divisão da loja é um setor ('seção').\n\n- **Etapa 2:** O ato de a prefeitura ceder o terreno escreve-se com C inicial e dois S ('cessão')."
    },
    {
        "id": 44, "dif": "dificil", "gab": "D",
        "enunciado": "Leia o verbete: 'rede [s. f.] 1. Tecido de fios para pescar. 2. Tecido suspenso para dormir. 3. Inform. Computadores interligados.' Em 'Enviei o arquivo pela rede', vale o:",
        "a": "Sentido 1, porque o computador pesca peixes no rio.",
        "b": "Sentido 2, porque o arquivo está dormindo na varanda.",
        "c": "Qualquer um dos três sentidos, pois rede tem apenas um significado.",
        "d": "Sentido 3, indicado pela abreviatura 'Inform.' (Informática) e pelo contexto de enviar arquivo no computador.",
        "e": "Nenhum deles, pois a palavra rede é um verbo no passado.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** A palavra 'rede' é polissêmica e apresenta três significados numerados no verbete.\n\n- **Etapa 2:** O contexto ('enviei o arquivo') ativa a definição 3, marcada com a etiqueta técnica de Informática ('Inform.')."
    },
    {
        "id": 45, "dif": "dificil", "gab": "E",
        "enunciado": "Sobre a diferença entre os parônimos 'eminente' (com E) e 'iminente' (com I), marque o par de frases correto:",
        "a": "O cientista iminente recebeu uma medalha / A tempestade eminente vai cair agora.",
        "b": "O perigo era eminente na ponte / Aquele médico iminente escreveu um livro.",
        "c": "Ambos os termos significam que algo ficou no passado distante.",
        "d": "O gol da equipe era eminente no último segundo / O juiz iminente apitou.",
        "e": "O eminente (ilustre) professor deu uma palestra / A chegada do trem era iminente (prestes a acontecer).",
        "res": "Alternativa (E).\n\n- **Etapa 1:** O adjetivo 'eminente' (com E) qualifica pessoas de grande destaque e mérito ('eminente professor').\n\n- **Etapa 2:** O adjetivo 'iminente' (com I) qualifica acontecimentos que estão a poucos instantes de ocorrer ('chegada iminente')."
    },
    {
        "id": 46, "dif": "dificil", "gab": "A",
        "enunciado": "Quando alguém digita a palavra 'banco' em um buscador da internet junto com a palavra 'jardim', como o computador descobre o sentido certo?",
        "a": "Analisando as palavras vizinhas ('jardim') para identificar que o usuário procura um assento, e não uma agência financeira.",
        "b": "Apagando a palavra jardim e mostrando apenas fotos de moedas.",
        "c": "Escolhendo sempre o sentido de banco de areia no fundo do mar.",
        "d": "Contando quantas consoantes existem na palavra banco.",
        "e": "Mostrando apenas palavras antônimas de jardim.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Assim como os leitores humanos, os sistemas de busca lidam com palavras polissêmicas.\n\n- **Etapa 2:** O sistema observa o contexto (a palavra 'jardim' ao lado de 'banco') para selecionar o significado de móvel/assento."
    },
    {
        "id": 47, "dif": "dificil", "gab": "B",
        "enunciado": "Observe os sentidos de 'ponto': 1. 'O médico deu três pontos no corte.' / 2. 'Desci no ponto de ônibus.' / 3. 'Esqueci o ponto final.' Isso comprova que:",
        "a": "Existem três palavras com escritas diferentes para ponto.",
        "b": "A polissemia permite que uma única palavra nomeie realidades diferentes na Medicina, no transporte e na Gramática sem confundir o leitor.",
        "c": "A palavra ponto não possui nenhum significado próprio no dicionário.",
        "d": "O sentido da frase 1 é o mesmo sentido da frase 3.",
        "e": "Na língua portuguesa cada palavra só pode ter um único significado.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** A grafia e o som de 'ponto' são idênticos nos três enunciados.\n\n- **Etapa 2:** Graças à polissemia e às pistas de cada frase ('médico/corte', 'ônibus', 'final'), o leitor compreende imediatamente cada acepção."
    },
    {
        "id": 48, "dif": "dificil", "gab": "C",
        "enunciado": "Leia: 'O bombeiro teve muita força (1) de vontade para estudar a força (2) da gravidade'. Qual é a diferença entre 'força (1)' e 'força (2)'?",
        "a": "Ambas são medidas em laboratório com uma balança de cozinha.",
        "b": "A primeira é um termo da Física e a segunda é uma gíria.",
        "c": "A primeira está no sentido cotidiano (determinação, ânimo) e a segunda está no sentido científico da Física (atração gravitacional).",
        "d": "As duas palavras são antônimas e anulam o sentido da frase.",
        "e": "A primeira significa velocidade e a segunda significa cansaço.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Em 'força de vontade', a palavra expressa uma qualidade emocional e subjetiva da linguagem cotidiana.\n\n- **Etapa 2:** Em 'força da gravidade', o mesmo termo assume seu significado científico rigoroso nas Ciências da Natureza."
    },
    {
        "id": 49, "dif": "dificil", "gab": "D",
        "enunciado": "Em qual ordem alfabética as seguintes palavras aparecem dentro de uma mesma página do dicionário: 'carta, carro, casa, carimbo, cavalo'?",
        "a": "Carro, carta, carimbo, casa, cavalo.",
        "b": "Casa, cavalo, carro, carta, carimbo.",
        "c": "Carimbo, carta, carro, cavalo, casa.",
        "d": "Carimbo, carro, carta, casa, cavalo (observando a 3ª e a 4ª letra de cada palavra).",
        "e": "Cavalo, casa, carta, carro, carimbo.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Como todas começam com 'ca-', olhamos a 3ª letra: as que têm 'car-' vêm antes de 'cas-' (casa) e 'cav-' (cavalo).\n\n- **Etapa 2:** Entre 'carimbo', 'carro' e 'carta', olhamos a 4ª letra (I vem antes de R, e R vem antes de T): carimbo -> carro -> carta -> casa -> cavalo."
    },
    {
        "id": 50, "dif": "dificil", "gab": "E",
        "enunciado": "Qual opção preenche com exatidão: 'A mãe guardou o leite na _____ da cozinha depois que o filho conseguiu a _____ da aula de natação'?",
        "a": "Dispensa / despensa.",
        "b": "Sela / cela.",
        "c": "Seção / sessão.",
        "d": "Cessão / seção.",
        "e": "Despensa (local de guardar alimentos) / dispensa (licença ou liberação de uma obrigação).",
        "res": "Alternativa (E).\n\n- **Etapa 1:** O compartimento doméstico onde se armazenam alimentos escreve-se com E ('despensa').\n\n- **Etapa 2:** A autorização para faltar ou ser liberado de uma atividade escreve-se com I ('dispensa')."
    },
    {
        "id": 51, "dif": "dificil", "gab": "A",
        "enunciado": "Como devemos procurar o verbo 'cantávamos' e o adjetivo 'belíssimas' quando queremos achar seus significados no dicionário?",
        "a": "Procurando pelas formas básicas de entrada (o verbo no infinitivo 'cantar' e o adjetivo no masculino singular 'belo').",
        "b": "Procurando apenas na última página do dicionário, na letra Z.",
        "c": "Dicionários não registram nenhum verbo nem adjetivo.",
        "d": "Procurando exatamente 'cantávamos' no passado e 'belíssimas' no plural.",
        "e": "Olhando apenas as figuras coloridas sem ler a ordem alfabética.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Os dicionários não listam separadamente todas as conjugações de cada verbo nem os plurais e aumentativos.\n\n- **Etapa 2:** A palavra de entrada (lema) aparece na sua forma base: verbos no infinitivo ('cantar') e nomes no singular ('belo')."
    },
    {
        "id": 52, "dif": "dificil", "gab": "B",
        "enunciado": "Analise os pares: 1. 'Progresso / retrocesso' e 2. 'Simétrico / assimétrico'. Como foi construída a oposição de sentidos (antonímia) em cada par?",
        "a": "Em ambos os pares usou-se o prefixo 'des-'.",
        "b": "No par 1 usaram-se palavras de radicais diferentes; no par 2 usou-se o prefixo de negação 'a-' (com SS para manter o som).",
        "c": "Os dois pares são formados por palavras sinônimas de mesmo sentido.",
        "d": "No par 1 há homônimos e no par 2 há parônimos.",
        "e": "Nenhuma das palavras possui sentido oposto na língua portuguesa.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** 'Progresso' (avanço) e 'retrocesso' (recuo) opõem-se por palavras distintas.\n\n- **Etapa 2:** Já em 'simétrico -> assimétrico', o antônimo foi formado adicionando o prefixo de negação 'a-' (dobrando o S para manter o som)."
    },
    {
        "id": 53, "dif": "dificil", "gab": "C",
        "enunciado": "Um jornal publicou: 'O médico afirmou que o paciente bateu as botas ontem'. Por que a escolha desse sinônimo foi inadequada?",
        "a": "Porque 'bateu as botas' significa que o paciente comprou sapatos novos.",
        "b": "Porque notícias de jornal só podem usar palavras em inglês.",
        "c": "Porque uma notícia séria e um comunicado médico exigem vocabulário formal e respeitoso ('faleceu' ou 'veio a óbito'), e não expressões informais.",
        "d": "Porque o verbo bater não possui nenhum sinônimo no dicionário.",
        "e": "Porque 'bateu as botas' é um termo técnico exclusivo da Física.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Embora 'bater as botas' e 'falecer' remetam ao mesmo fato, pertencem a níveis de formalidade opostos.\n\n- **Etapa 2:** A escolha do sinônimo correto depende do contexto comunicativo: situações solenes e notícias pedem respeito e formalidade."
    },
    {
        "id": 54, "dif": "dificil", "gab": "D",
        "enunciado": "Nas frases: 1. 'Estou com muita sede, quero água.' e 2. 'A sede do clube esportivo fica no centro.', as palavras 'sede' são:",
        "a": "Antônimos que indicam calor e frio.",
        "b": "Sinônimos de piscina e garrafa.",
        "c": "Verbos conjugados na primeira pessoa.",
        "d": "Homógrafas (mesma escrita), mas na 1 tem som fechado ('sêde' = vontade de beber) e na 2 tem som aberto ('séde' = local principal).",
        "e": "Abreviaturas de nomes de cidades brasileiras.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** As duas palavras escrevem-se exatamente com as mesmas letras ('s-e-d-e').\n\n- **Etapa 2:** Na frase 1 pronuncia-se com E fechado (necessidade de água), e na frase 2 pronuncia-se com E aberto (prédio central de uma instituição)."
    },
    {
        "id": 55, "dif": "dificil", "gab": "E",
        "enunciado": "Leia: 'O censo (1) mostrou que a cidade cresceu, por isso precisamos agir com bom senso (2) no tráfego (3) das ruas'. As 3 palavras significam:",
        "a": "1. Juízo; 2. Contagem; 3. Comércio ilegal.",
        "b": "1. Assento; 2. Prisão; 3. Saudação.",
        "c": "1. Filme; 2. Loja; 3. Tamanho.",
        "d": "1. Música; 2. Reparo; 3. Cavalo.",
        "e": "1. Pesquisa populacional; 2. Juízo e equilíbrio; 3. Trânsito de veículos.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** 'Censo' (com C) é o levantamento estatístico dos habitantes, e 'senso' (com S) é a capacidade de julgar com equilíbrio.\n\n- **Etapa 2:** 'Tráfego' (com F) designa corretamente o fluxo de veículos nas vias urbanas."
    },
    {
        "id": 56, "dif": "dificil", "gab": "A",
        "enunciado": "Examine os usos da palavra 'estrela': 1. 'O Sol é uma estrela que produz luz própria.' / 2. 'Aquela atriz é a grande estrela do cinema.' Qual a diferença?",
        "a": "Na frase 1 está o sentido próprio e científico da Astronomia; na frase 2 está o sentido figurado de pessoa famosa que brilha na profissão.",
        "b": "Na frase 1 há uma gíria; na frase 2 há uma definição da Biologia.",
        "c": "A atriz do cinema é feita de gases quentes no espaço sideral.",
        "d": "As duas frases apresentam sentido literal de pedra preciosa.",
        "e": "A palavra estrela é um antônimo de cinema e de Sol.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Na Astronomia (frase 1), 'estrela' tem sentido literal e científico (astro luminoso como o Sol).\n\n- **Etapa 2:** Na linguagem cotidiana (frase 2), por semelhança com o brilho do astro, 'estrela' ganha sentido figurado para designar um artista de destaque."
    },
    {
        "id": 57, "dif": "dificil", "gab": "B",
        "enunciado": "No verbete de dicionário da palavra 'planta', aparece no final a nota: '[Do latim planta]'. Para que serve essa informação?",
        "a": "Para proibir que a palavra seja escrita em português.",
        "b": "Para informar a origem histórica da palavra (de qual língua antiga ela nasceu).",
        "c": "Para mostrar o antônimo da palavra planta.",
        "d": "Para ensinar como regar uma flor no jardim.",
        "e": "Para indicar que a palavra só tem uma sílaba.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** Além dos significados e da classe gramatical, bons dicionários trazem a história da palavra.\n\n- **Etapa 2:** A nota entre colchetes revela a língua de origem (neste caso, o latim) de onde o vocábulo evoluiu até chegar ao português."
    },
    {
        "id": 58, "dif": "dificil", "gab": "C",
        "enunciado": "Assinale a alternativa em que TODAS as palavras destacadas foram grafadas de modo correto de acordo com o sentido da frase:",
        "a": "O cavaleiro gentil fez um comprimento educado antes do conserto da orquestra.",
        "b": "Fomos à seção de cinema ver o filme sobre o tráfico de carros na avenida.",
        "c": "O cavalheiro educado fez um cumprimento gentil antes de assistir ao concerto musical.",
        "d": "Guardamos o feijão na dispensa e medimos o cumprimento da mesa da sala.",
        "e": "O perigo de chuva era eminente durante o senso da população.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Homem educado é 'cavalheiro' (com LH), e saudação cortês é 'cumprimento' (com U).\n\n- **Etapa 2:** Apresentação de música escreve-se com C ('concerto'), tornando a alternativa C 100% correta."
    },
    {
        "id": 59, "dif": "dificil", "gab": "D",
        "enunciado": "Em 'O dentista cuidou da coroa do dente', 'O rei usava uma coroa de ouro' e 'Plantamos uma coroa de flores', o fenômeno presente em 'coroa' é:",
        "a": "Antonímia, pois os três sentidos são inimigos entre si.",
        "b": "Paronímia, pois cada frase escreve a palavra de um jeito diferente.",
        "c": "Erro gramatical, pois dente não pode ter coroa.",
        "d": "Polissemia, pois a mesma palavra nomeia três coisas diferentes que compartilham o formato circular ou de topo.",
        "e": "Uso exclusivo da linguagem da Informática.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** A palavra 'coroa' mantém a mesma origem e grafia nas três frases.\n\n- **Etapa 2:** Pela polissemia, o sentido original (adorno circular no topo da cabeça do rei) estendeu-se para a parte superior do dente e para o arranjo circular de flores."
    },
    {
        "id": 60, "dif": "dificil", "gab": "E",
        "enunciado": "Qual é a atitude correta de um leitor do 5º ano quando encontra uma palavra conhecida sendo usada com um sentido estranho em um texto de Ciências?",
        "a": "Fechar o livro imediatamente e desistir de estudar o assunto.",
        "b": "Inventar qualquer significado sem olhar a frase nem o dicionário.",
        "c": "Ficar apenas com o sentido de gíria que ouviu na rua.",
        "d": "Riscar a palavra do livro achando que o autor errou.",
        "e": "Observar o contexto da frase e consultar o dicionário procurando a definição marcada com a área da Ciência estudada.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Palavras comuns (como trabalho, força, massa, célula, órbita) possuem significados específicos nas Ciências.\n\n- **Etapa 2:** O leitor atento analisa o contexto científico e verifica no verbete do dicionário a acepção técnica correspondente."
    }
]

# Auditoria Preliminar de Regras
print("--> Iniciando auditoria preliminar das 60 questões (Cap 08)...")

assert len(questions) == 60, f"Total incorreto: {len(questions)}"

gabs = [q["gab"] for q in questions]
cont_gabs = Counter(gabs)
print(f"Distribuição de Gabaritos: {dict(cont_gabs)}")
for letra in ["A", "B", "C", "D", "E"]:
    assert cont_gabs[letra] == 12, f"Letra {letra} não tem 12 ocorrências (tem {cont_gabs[letra]})"

streak = 1
for i in range(1, len(gabs)):
    if gabs[i] == gabs[i-1]:
        streak += 1
        assert streak <= 3, f"Streak de {gabs[i]} maior que 3 na questão {i+1}"
    else:
        streak = 1

for q in questions:
    q_id = q["id"]
    enunc = q["enunciado"]
    assert len(enunc) <= 340, f"Questão {q_id}: Enunciado longo ({len(enunc)} chars): {enunc}"
    for alt_letra in ["a", "b", "c", "d", "e"]:
        alt_txt = q[alt_letra]
        assert len(alt_txt) <= 150, f"Questão {q_id} ({alt_letra}): Alternativa longa ({len(alt_txt)} chars): {alt_txt}"

enuncs = [(q["id"], q["enunciado"]) for q in questions]
too_similar = []
for i in range(len(enuncs)):
    for j in range(i + 1, len(enuncs)):
        id1, t1 = enuncs[i]
        id2, t2 = enuncs[j]
        ratio = difflib.SequenceMatcher(None, t1, t2).ratio()
        if ratio >= 0.55:
            too_similar.append((id1, id2, ratio, t1, t2))

if too_similar:
    print(f"ALERTA: {len(too_similar)} pares com similaridade >= 55%:")
    for id1, id2, r, t1, t2 in too_similar:
        print(f" - [{id1} e {id2}] {r:.1%}: '{t1[:50]}' vs '{t2[:50]}'")
    for id1, id2, r, t1, t2 in too_similar:
        assert r < 0.60, f"Similaridade excessiva ({r:.1%}) entre questão {id1} e {id2}"

prefixos = []
for _, txt in enuncs:
    palavras = txt.split()
    if len(palavras) >= 3:
        prefixo = " ".join([re.sub(r'[^\w\s]', '', p).lower() for p in palavras[:3]])
        prefixos.append(prefixo)
cont_pref = Counter(prefixos)
top_pref, top_qtd = cont_pref.most_common(1)[0]
print(f"Prefixo mais comum: '{top_pref}' ({top_qtd} vezes)")
assert top_qtd <= 6, f"Prefixo '{top_pref}' repetiu {top_qtd} vezes (máximo 6)"

print("--> Todas as checagens preliminares passaram com 100% de sucesso!")

lines = []
lines.append("---")
lines.append('série: "5º Ano"')
lines.append('disciplina: "Língua Portuguesa"')
lines.append('unidade_temática: "Análise linguística/semiótica (Ortografização)"')
lines.append('objeto_de_conhecimento: "Semântica: Polissemia, Sinonímia, Antonímia e Uso do Dicionário"')
lines.append('ebook_fonte: "ef05lp02-semantica-polissemia.md"')
lines.append('habilidades: "EF05LP02"')
lines.append("total_exercicios: 60")
lines.append("distribuicao:")
lines.append("  basico: 20")
lines.append("  intermediario: 20")
lines.append("  dificil: 20")
lines.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
lines.append('tempo_estimado_resolucao: "120 minutos"')
lines.append('status_de_revisao: "Homologado"')
lines.append('palavras_chave: ["Semântica", "Polissemia", "Sentido Literal e Figurado", "Linguagem Científica vs Linguagem Usual", "Sinonímia e Antonímia", "Homonímia e Paronímia", "Estrutura do Verbete de Dicionário"]')
lines.append('fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); Dicionário Houaiss da Língua Portuguesa; Manual de Semântica (Rodolfo Ilari); Nova Gramática do Português Contemporâneo (Cunha & Cintra); Moderna Gramática Portuguesa (Evanildo Bechara)."')
lines.append("---\n")

lines.append("# Exercícios: Semântica: Polissemia, Sinonímia, Antonímia e Uso do Dicionário\n")

for q in questions:
    q_id = q["id"]
    if q_id == 1:
        lines.append("## Nível Básico (Questões 01-20)\n")
    elif q_id == 21:
        lines.append("## Nível Intermediário (Questões 21-40)\n")
    elif q_id == 41:
        lines.append("## Nível Difícil (Questões 41-60)\n")

    lines.append(f"<!-- id: q{q_id:02d} | tipo: multipla-escolha | habilidade: {HAB} | dificuldade: {q['dif']} | objeto: {OBJETO_SLUG} -->")
    lines.append(f"### Questão {q_id}")
    lines.append(f"{q['enunciado']}\n")
    lines.append(f"- (A) {q['a']}")
    lines.append(f"- (B) {q['b']}")
    lines.append(f"- (C) {q['c']}")
    lines.append(f"- (D) {q['d']}")
    lines.append(f"- (E) {q['e']}\n")
    lines.append(f"> **Gabarito:** {q['res']}\n")

lines.append("## Referências\n")
lines.append("- BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. rev. e ampl. Rio de Janeiro: Nova Fronteira, 2019.")
lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/CONSED/UNDIME, 2018.")
lines.append("- CUNHA, Celso; CINTRA, Luís Filipe Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017.")
lines.append("- HOUAISS, Antônio; VILLAR, Mauro de Salles. Dicionário Houaiss da Língua Portuguesa. Rio de Janeiro: Objetiva, 2009.")
lines.append("- ILARI, Rodolfo; GERALDI, João Wanderley. Semântica para o Ensino Fundamental e Médio. São Paulo: Contexto, 2013.")
lines.append("- ROCHA LIMA, Carlos Henrique da. Gramática Normativa da Língua Portuguesa. 53. ed. Rio de Janeiro: José Olympio, 2016.")

md_content = "\n".join(lines)

with open(TEMP_FILE, "w", encoding="utf-8") as f:
    f.write(md_content)

print(f"--> Arquivo rascunho salvo em: {TEMP_FILE}")
print("--> Acionando validador_educamob.py contra o destino final...")

res = subprocess.run(["python", VALIDATOR, TEMP_FILE, DEST_FILE], capture_output=True, text=True, encoding="utf-8")
print(res.stdout)
if res.stderr:
    print("STDERR:", res.stderr)

if res.returncode == 0:
    print(f"\n[SUCESSO ABSOLUTO] Capítulo 08 homologado com Exit Code 0!")
else:
    print(f"\n[FALHA] Validador retornou código {res.returncode}")
    sys.exit(1)

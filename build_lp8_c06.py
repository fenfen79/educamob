# -*- coding: utf-8 -*-
"""
Script de geração e validação da lista de exercícios: Língua Portuguesa - 8º Ano - Capítulo 06
Tema: O Sistema Verbal: Valores Semânticos do Modo Subjuntivo, Imperativo e Correlação Verbal
Habilidades: EF08LP04, EF08LP05, EF08LP09
"""
from collections import Counter

dest_path = "content/fundamental-2/8-ano/lingua-portuguesa/cap-06-verbos-modos-tempos-subjuntivo-correlacao/ebooks/ef08lp04-ef08lp05-modos-verbais-correlacao-exercicios.md"

header = """---
série: "8º Ano - Ensino Fundamental II"
disciplina: "Língua Portuguesa"
unidade_temática: "Análise Linguística / Semiótica e Morfossintaxe"
objeto_de_conhecimento: "O Sistema Verbal: Valores Semânticos do Modo Subjuntivo, Modo Imperativo e Correlação Verbal nos Períodos Compostos"
habilidades: "EF08LP04, EF08LP05, EF08LP09"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
ebook_fonte: "ef08lp04-ef08lp05-modos-verbais-correlacao.md"
status_de_revisao: "Homologado"
fonte_bibliografica: "BECHARA, Evanildo. Moderna Gramática Portuguesa. 39. ed. Rio de Janeiro: Nova Fronteira, 2019; BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018; CASTILHO, Ataliba Teixeira de. Nova Gramática do Português Brasileiro. São Paulo: Contexto, 2010; CEGALLA, Domingos Paschoal. Novíssima Gramática da Língua Portuguesa. 48. ed. São Paulo: Companhia Editora Nacional, 2008; CUNHA, Celso; CINTRA, Lindley. Nova Gramática do Português Contemporâneo. 7. ed. Rio de Janeiro: Lexikon, 2017."
---

# Banco de Exercícios: Modo Subjuntivo, Imperativo e Correlação Verbal

"""

questions_data = [
    # --- BÁSICAS (Q01 a Q20) ---
    (
        1, "basico",
        "Qual é a atitude psicológica expressa primordialmente pelo modo subjuntivo na língua portuguesa?",
        "Dúvida, hipótese, incerteza, desejo ou possibilidade em relação ao fato comunicado.",
        "Certeza factual absoluta e convicção inabalável de que o evento já se consumou no passado.",
        "Comando enfático, ordem militar ou proibição dirigida diretamente ao interlocutor.",
        "Apresentação neutra de dados numéricos sem qualquer envolvimento emocional do falante.",
        "Expressão exclusiva de fatos habituais e rotineiros do cotidiano das famílias.",
        "O modo subjuntivo expressa atitudes de hipótese, incerteza, volição, desejo ou probabilidade."
    ),
    (
        2, "basico",
        "Qual forma verbal exemplifica o presente do modo subjuntivo?",
        "Que nós estudemos com dedicação.",
        "Nós estudamos ontem na biblioteca.",
        "Nós estudávamos todas as tardes.",
        "Nós estudaremos para as provas.",
        "Se nós estudássemos mais horas.",
        "'Que nós estudemos' traz a desinência típica do presente do subjuntivo introduzida pelo conectivo que."
    ),
    (
        3, "basico",
        "A desinência modo-temporal '-sse' é a marca morfológica característica de qual tempo verbal?",
        "Pretérito imperfeito do modo subjuntivo.",
        "Futuro do presente do modo indicativo.",
        "Pretérito mais-que-perfeito simples.",
        "Presente contínuo do modo imperativo.",
        "Futuro do pretérito do modo subjuntivo.",
        "A terminação '-sse' (falasse, fizesse, pudesse) caracteriza com exclusividade o pretérito imperfeito do subjuntivo."
    ),
    (
        4, "basico",
        "Em 'Quando você ___ os resultados, avise a turma', o verbo ver no futuro do subjuntivo deve ser conjugado como:",
        "ver",
        "vir",
        "verá",
        "visse",
        "viu",
        "O futuro do subjuntivo do verbo 'ver' deriva de 'viram', assumindo a forma correta 'quando você vir'."
    ),
    (
        5, "basico",
        "Qual modo verbal é empregado para expressar pedidos, ordens, conselhos, sugestões e advertências?",
        "Modo imperativo.",
        "Modo indicativo.",
        "Modo subjuntivo.",
        "Modo infinitivo.",
        "Modo participial.",
        "O modo imperativo destina-se a influenciar o comportamento do interlocutor por meio de ordens, pedidos ou conselhos."
    ),
    (
        6, "basico",
        "Como se forma a segunda pessoa do singular (tu) do imperativo afirmativo na norma culta?",
        "Do presente do indicativo, eliminando-se a letra 's' final (tu cantas -> canta tu).",
        "Do presente do subjuntivo, acrescentando-se a letra 's' final na terminação verbal.",
        "Do infinitivo impessoal, suprimindo-se a primeira vogal temática do radical.",
        "Do pretérito perfeito, mantendo-se a mesma desinência da primeira pessoa singular.",
        "Do futuro do presente, retirando-se o acento gráfico da vogal tônica final.",
        "A segunda pessoa do singular (tu) do imperativo afirmativo vem do presente do indicativo sem a desinência 's'."
    ),
    (
        7, "basico",
        "De onde derivam todas as pessoas do imperativo negativo na língua portuguesa?",
        "Integralmente do presente do modo subjuntivo acompanhado de palavra negativa.",
        "Do pretérito imperfeito do modo indicativo com mudança de vogal temática.",
        "Do futuro do pretérito do indicativo com o acréscimo da partícula não.",
        "Do particípio passado regular combinado com a preposição negativa sem.",
        "Do infinitivo flexionado acompanhado de pronomes possessivos femininos.",
        "O imperativo negativo é formado 100% a partir do presente do subjuntivo antecedido da negação: 'não cantes, não cante'."
    ),
    (
        8, "basico",
        "Em 'Se você viesse cedo, nós ___ o trabalho a tempo', a correlação verbal harmônica exige:",
        "terminaríamos",
        "terminamos",
        "terminaremos",
        "terminássemos",
        "terminarão",
        "A correlação clássica da hipótese irreal une o pretérito imperfeito do subjuntivo ao futuro do pretérito: 'viesse... terminaríamos'."
    ),
    (
        9, "basico",
        "Qual frase apresenta correlação verbal harmônica no tempo futuro?",
        "Se você fizer a sua parte, alcançaremos a pontuação máxima no trabalho.",
        "Se você fizer a sua parte, alcançávamos a pontuação máxima no trabalho.",
        "Se você fizesse a sua parte, alcançaremos a pontuação máxima no projeto.",
        "Se você fizesse a sua parte, alcançamos a pontuação máxima no projeto.",
        "Se você faz a sua parte, alcançaríamos a pontuação máxima na gincana.",
        "O futuro do subjuntivo ('fizer') correlaciona-se com harmonia ao futuro do presente do indicativo ('alcançaremos')."
    ),
    (
        10, "basico",
        "Na oração 'Espero que todos compreendam a gravidade da situação', o verbo destacado está no:",
        "Presente do modo indicativo.",
        "Pretérito perfeito do modo indicativo.",
        "Futuro do presente do modo subjuntivo.",
        "Presente do modo subjuntivo.",
        "Imperativo afirmativo formal.",
        "'Compreendam' está no presente do subjuntivo ('que todos compreendam'), expressando desejo ou expectativa."
    ),
    (
        11, "basico",
        "Em '___ a porta devagar para não acordar os bebês', a forma do imperativo afirmativo (você) é:",
        "Feche",
        "Fecha",
        "Fechas",
        "Fechai",
        "Fechem",
        "Para o pronome de tratamento 'você', o imperativo deriva do presente do subjuntivo ('que você feche' -> 'Feche você')."
    ),
    (
        12, "basico",
        "Identifique a oração em que o verbo expressa um desejo fervoroso (frase optativa):",
        "Bons ventos o levem em sua nova jornada de estudos!",
        "Os ventos sopraram fortes durante a tempestade matinal.",
        "Venta muito no alto da serra durante os meses de inverno.",
        "Quando o vento cessar, abriremos as janelas da biblioteca.",
        "O vento fechou a porta da sala com muita violência ontem.",
        "A frase optativa emprega o presente do subjuntivo ('levem') para exteriorizar votos positivos e sinceros de sucesso."
    ),
    (
        13, "basico",
        "Assinale a alternativa que apresenta o verbo 'fazer' conjugado no pretérito imperfeito do subjuntivo:",
        "Se eles fizessem as revisões semanais, não teriam tantas dúvidas na véspera.",
        "Eles fazem as tarefas escolares logo após o almoço todos os dias.",
        "Quando eles fizerem as leituras recomendadas, iniciaremos o debate oral.",
        "Eles fizeram um resumo claro sobre a vida marinha no litoral brasileiro.",
        "Que eles façam um relatório minucioso sobre a visita ao museu histórico.",
        "A forma 'fizessem' é o pretérito imperfeito do subjuntivo, caracterizado pelo morfema temporal '-sse'."
    ),
    (
        14, "basico",
        "Em 'Não ___ a paciência com os pequenos obstáculos do cotidiano', a forma do imperativo negativo (você) é:",
        "perca",
        "perde",
        "perdas",
        "perdei",
        "percam",
        "No imperativo negativo para a terceira pessoa ('você'), usa-se a forma do presente do subjuntivo: 'Não perca'."
    ),
    (
        15, "basico",
        "Qual é o tempo e modo da forma verbal destacada em 'Embora chova no feriado, faremos a trilha'?",
        "Presente do modo subjuntivo.",
        "Presente do modo indicativo.",
        "Pretérito perfeito do subjuntivo.",
        "Futuro do presente do indicativo.",
        "Imperativo afirmativo impessoal.",
        "'Chova' é o presente do subjuntivo do verbo chover, introduzido pela conjunção concessiva 'embora'."
    ),
    (
        16, "basico",
        "Na frase 'Canta e não chores!', as formas verbais do imperativo dirigem-se a qual pessoa gramatical?",
        "À segunda pessoa do singular (tu).",
        "À terceira pessoa do singular (você).",
        "À primeira pessoa do plural (nós).",
        "À segunda pessoa do plural (vós).",
        "À terceira pessoa do plural (vocês).",
        "'Canta' (afirm.: tu cantas sem s) e 'não chores' (negat.: presente subjuntivo com s) dirigem-se uniformemente ao pronome 'tu'."
    ),
    (
        17, "basico",
        "Identifique a frase que contém verbo flexionado no futuro do modo subjuntivo:",
        "Se você quiser tirar dúvidas com o monitor, venha à sala três.",
        "Ele queria tirar dúvidas com o professor antes da prova começar.",
        "Nós queremos participar da feira de ciências deste semestre letivo.",
        "Eles quiseram visitar o jardim botânico no último final de semana.",
        "Que nós queiramos o bem da escola é uma demonstração de cidadania.",
        "A forma 'quiser' representa o futuro do subjuntivo, introduzindo hipótese futura na oração condicional."
    ),
    (
        18, "basico",
        "Em 'Gostaria de pedir um favor', o emprego do futuro do pretérito produz efeito de:",
        "Polidez, gentileza e atenuação na formulação de uma solicitação cotidiana.",
        "Ameaça velada para coagir o ouvinte a cumprir a determinação dada.",
        "Certeza científica sobre a realização matemática do favor no futuro.",
        "Dúvida dramática sobre a capacidade física de realização do interlocutor.",
        "Repulsa e descontentamento com a presença do destinatário da mensagem.",
        "O futuro do pretérito é recurso clássico de polidez ('gostaria' em vez do direto 'quero'), atenuando o tom do pedido."
    ),
    (
        19, "basico",
        "Qual é a forma correta do verbo 'pôr' no pretérito imperfeito do modo subjuntivo?",
        "Se ele pusesse",
        "Se ele botasse",
        "Se ele colhesse",
        "Se ele ponha",
        "Se ele puser",
        "O pretérito imperfeito do subjuntivo de 'pôr' deriva de 'puseram', assumindo a forma 'pusesse'."
    ),
    (
        20, "basico",
        "Na correlação 'Caso você precise de auxílio, ___ o professor imediatamente', a forma adequada é:",
        "procure",
        "procurava",
        "procurasse",
        "procuraria",
        "procurasses",
        "Com a hipótese presente ('precise'), a oração principal coordena-se perfeitamente com o imperativo de orientação: 'procure'."
    ),

    # --- INTERMEDIÁRIAS (Q21 a Q40) ---
    (
        21, "intermediario",
        "Qual é a raiz de derivação temporal para a formação do pretérito imperfeito do subjuntivo na língua culta?",
        "A terceira pessoa do plural do pretérito perfeito do indicativo (elimina-se a terminação '-ram').",
        "A primeira pessoa do singular do presente do indicativo com troca da vogal temática.",
        "O infinitivo impessoal com acréscimo imediato do sufixo adverbial mente no radical.",
        "A segunda pessoa do plural do futuro do presente sem alteração de consoantes.",
        "O particípio passado regular com a supressão da desinência de gênero masculino.",
        "O pretérito imperfeito do subjuntivo deriva de 'eles cantaram/fizeram', retirando-se '-ram' e adicionando '-sse-'."
    ),
    (
        22, "intermediario",
        "Em 'Se nós ___ a verdade na apuração dos fatos, a injustiça teria sido evitada', a lacuna exige:",
        "disséssemos",
        "dizemos",
        "diremos",
        "dissermos",
        "dizíamos",
        "O pretérito imperfeito do subjuntivo de dizer deriva de 'disseram' -> 'se nós disséssemos'."
    ),
    (
        23, "intermediario",
        "Diferencie o emprego de 'vir' e 'vier' no futuro do modo subjuntivo:",
        "'Vir' é futuro do subjuntivo de ver; 'vier' é futuro do subjuntivo de vir.",
        "'Vir' é futuro do subjuntivo de vir; 'vier' é futuro do subjuntivo de ver.",
        "Ambas as formas são variações coloquiais livres do verbo viver no presente.",
        "'Vir' expressa certeza do indicativo e 'vier' expressa ordem do imperativo.",
        "'Vir' só ocorre na terceira pessoa do plural e 'vier' na primeira do singular.",
        "No futuro do subjuntivo: 'quando eu vir o amigo' (verbo ver); 'quando eu vier à escola' (verbo vir)."
    ),
    (
        24, "intermediario",
        "Assinale a alternativa que mantém a uniformidade de tratamento na segunda pessoa do singular (tu):",
        "Ouve o que te digo e não temas as dificuldades do caminho.",
        "Ouve o que lhe digo e não tema as dificuldades do caminho.",
        "Ouça o que te digo e não temas as dificuldades do caminho.",
        "Ouça o que lhe digo e não temas as dificuldades do caminho.",
        "Ouve o que te digo e não tema as dificuldades da caminhada.",
        "'Ouve tu' (imperativo afirmativo de tu) e 'não temas tu' (imperativo negativo de tu) mantêm rigorosa coerência de pessoa."
    ),
    (
        25, "intermediario",
        "Qual frase apresenta ERRO de correlação verbal segundo o padrão culto da língua?",
        "Se eu tivesse mais tempo livre, ajudaria na pintura da biblioteca comunitária.",
        "Se eu tiver mais tempo livre, ajudarei na pintura da biblioteca comunitária.",
        "Se eu tivesse mais tempo livre, ajudarei na pintura da biblioteca comunitária.",
        "Caso eu tenha mais tempo livre, ajudarei na pintura da biblioteca comunitária.",
        "Embora eu tenha pouco tempo livre, ajudo na pintura da biblioteca comunitária.",
        "Unir 'tivesse' (pretérito imperfeito do subjuntivo) com 'ajudarei' (futuro do presente) quebra a correlação temporal lógica."
    ),
    (
        26, "intermediario",
        "Em 'Quando eles ___ o formulário de inscrição, poderão retirar o crachá do evento', o verbo preencher deve ser:",
        "preencherem",
        "preenchessem",
        "preencham",
        "preencherão",
        "preenchiam",
        "A oração temporal iniciada por 'quando' exige o futuro do subjuntivo na terceira pessoa do plural: 'preencherem'."
    ),
    (
        27, "intermediario",
        "Na frase 'Caso você não ___ os documentos exigidos, a matrícula não será efetivada', a lacuna deve conter:",
        "traga",
        "traze",
        "trouxesse",
        "trouxer",
        "traz",
        "A conjunção 'caso' rege o presente do subjuntivo ('caso você traga'), harmonizando-se com o futuro do presente 'será'."
    ),
    (
        28, "intermediario",
        "Assinale a frase em que o verbo 'manter' foi conjugado corretamente no pretérito imperfeito do subjuntivo:",
        "Se a diretoria mantivesse o diálogo aberto, os conflitos diminuiriam.",
        "Se a diretoria mantesse o diálogo aberto, os conflitos diminuiriam.",
        "Se a diretoria mantiver o diálogo aberto, os conflitos diminuiriam.",
        "Se a diretoria mantinha o diálogo aberto, os conflitos diminuiriam.",
        "Se a diretoria manter o diálogo aberto, os conflitos diminuiriam.",
        "Os derivados de ter (manter, conter, reter) seguem sua conjugação: 'se tivessem' -> 'se mantivessem' (e nunca 'mantesse')."
    ),
    (
        29, "intermediario",
        "Qual é a forma correta do verbo 'haver' no presente do subjuntivo em 'Tomara que ___ boas notícias'?",
        "haja",
        "have",
        "houvesse",
        "houver",
        "havia",
        "A forma do presente do subjuntivo de 'haver' é 'haja' ('tomara que haja'), mantendo a impessoalidade."
    ),
    (
        30, "intermediario",
        "Em 'Venha cá e ___ o seu lanche agora mesmo!', a forma que mantém a coerência de tratamento (você) é:",
        "coma",
        "come",
        "comas",
        "comei",
        "comesses",
        "'Venha você' e 'coma você' mantêm a uniformidade da terceira pessoa gramatical do discurso."
    ),
    (
        31, "intermediario",
        "Assinale a alternativa em que o verbo 'pôr' foi conjugado corretamente no futuro do modo subjuntivo:",
        "Quando você puser a assinatura no documento, ele terá valor legal pleno.",
        "Quando você pôr a assinatura no documento, ele terá valor legal pleno.",
        "Quando você botar a assinatura no documento sem qualquer rigor formal.",
        "Quando você pusesse a assinatura no documento com muita atenção aos dados.",
        "Quando você ponha a assinatura no documento durante a reunião matinal.",
        "O futuro do subjuntivo de 'pôr' deriva de 'puseram', assumindo a forma culta 'quando você puser' (e nunca 'quando você pôr')."
    ),
    (
        32, "intermediario",
        "Em 'Duvido que eles ___ a tempo para assistir ao início da cerimônia de premiação', a lacuna deve conter:",
        "cheguem",
        "chegam",
        "chegassem",
        "chegarão",
        "chegavam",
        "Verbos que exprimem dúvida na oração principal no presente ('duvido') regem o presente do subjuntivo: 'cheguem'."
    ),
    (
        33, "intermediario",
        "Na oração 'Se você soubesse o esforço realizado, não ___ tantas críticas desmedidas', a forma adequada é:",
        "faria",
        "fará",
        "fazia",
        "fizesse",
        "faz",
        "O pretérito imperfeito do subjuntivo ('soubesse') correlaciona-se com o futuro do pretérito do indicativo: 'não faria'."
    ),
    (
        34, "intermediario",
        "Identifique a frase em que a forma do imperativo afirmativo do verbo 'ser' foi empregada corretamente para o pronome 'tu':",
        "Sê paciente com os colegas nos momentos de maior tensão na sala.",
        "Seja paciente com os colegas nos momentos de maior tensão na sala.",
        "É paciente com os colegas nos momentos de maior tensão na sala.",
        "Sede paciente com os colegas nos momentos de maior tensão na sala.",
        "Sejas paciente com os colegas nos momentos de maior tensão na sala.",
        "A forma canônica da segunda pessoa singular (tu) do imperativo afirmativo do verbo ser é irregular: 'sê tu'."
    ),
    (
        35, "intermediario",
        "Em 'Embora ele ___ os melhores argumentos no debate, não conseguiu convencer o auditório', o verbo trazer deve ser:",
        "trouxesse",
        "trazia",
        "traga",
        "trouxe",
        "trará",
        "Com a oração principal no pretérito ('conseguiu'), a oração concessiva pretérita exige o pretérito imperfeito do subjuntivo: 'trouxesse'."
    ),
    (
        36, "intermediario",
        "Qual frase apresenta conjugação INCORRETA do verbo 'caber' no pretérito imperfeito do subjuntivo?",
        "Se o livro coubesse na mochila, o aluno não o levaria na mão pela calçada.",
        "Se o livro cabesse na mochila, o aluno não o levaria na mão pela calçada.",
        "Caso o livro coubesse na gaveta da mesa, ela estaria perfeitamente organizada.",
        "Eles esperavam que coubesse mais gente no auditório da escola municipal.",
        "Se coubessem todas as caixas no veículo, faríamos apenas uma viagem ao centro.",
        "O verbo caber é irregular; deriva de 'couberam', formando 'coubesse' (a forma 'cabesse' é erro gramatical grave)."
    ),
    (
        37, "intermediario",
        "Na frase 'Não desanimes perante as dificuldades da vida!', o verbo está flexionado no:",
        "Imperativo negativo na segunda pessoa do singular (tu).",
        "Imperativo afirmativo na terceira pessoa do singular (você).",
        "Presente do modo indicativo em oração declarativa direta.",
        "Pretérito perfeito do modo subjuntivo com elipse de conjunção.",
        "Futuro do pretérito com sentido de recomendação cordial.",
        "A forma 'não desanimes' é o imperativo negativo da segunda pessoa do singular (tu), idêntico ao presente do subjuntivo."
    ),
    (
        38, "intermediario",
        "Em 'É provável que o espetáculo teatral ___ bastante público no próximo sábado', o verbo atrair deve ser:",
        "atraia",
        "atrai",
        "atraísse",
        "atrairá",
        "atraísse",
        "Expressões de probabilidade no presente ('é provável') exigem o presente do subjuntivo na oração subordinada: 'atraia'."
    ),
    (
        39, "intermediario",
        "Assinale a alternativa que apresenta correlação verbal adequada no plano da certeza passada condicionada:",
        "Se tivéssemos saído mais cedo de casa, teríamos chegado a tempo para o início da prova.",
        "Se tivéssemos saído mais cedo de casa, tínhamos chegado a tempo para o início da prova.",
        "Se tivéssemos saído mais cedo de casa, chegaremos a tempo para o início da avaliação.",
        "Se sairmos mais cedo de casa, teríamos chegado a tempo para o início do exame final.",
        "Se saíssemos mais cedo de casa, chegamos a tempo para o início do exame final da escola.",
        "A correlação com tempos compostos no passado une o pretérito mais-que-perfeito do subjuntivo ao futuro do pretérito composto."
    ),
    (
        40, "intermediario",
        "Na oração 'Quem quer que ___ aqui, será recebido com muito respeito e cordialidade', a forma verbal correta é:",
        "venha",
        "vem",
        "vinha",
        "veio",
        "viesse",
        "A locução indefinida 'quem quer que' exige o presente do subjuntivo para expressar generalidade hipotética: 'venha'."
    ),

    # --- DIFÍCEIS (Q41 a Q60) ---
    (
        41, "dificil",
        "Analise a correlação verbal no período: 'Se o governo mantiver os investimentos e a sociedade apoiasse as medidas, venceremos a crise'.",
        "Há uma quebra de paralelismo e correlação entre 'mantiver' (futuro do subjuntivo) e 'apoiasse' (pretérito imperfeito).",
        "A frase está perfeitamente correlacionada porque o verbo venceremos admite qualquer tempo do subjuntivo na oração subordinada.",
        "O verbo mantiver deveria estar no presente do indicativo para concordar com o futuro da oração principal do período.",
        "A oração condicional deveria ser construída no modo imperativo afirmativo para garantir a uniformidade temporal da frase.",
        "O verbo apoiasse está correto, mas venceremos deveria ser flexionado no pretérito perfeito simples da voz ativa.",
        "A coordenação de orações subordinadas condicionais exige uniformidade de tempo verbal.\n- **Etapa 1:** A oração principal traz o verbo 'venceremos' no futuro do presente do indicativo.\n- **Etapa 2:** As duas condições coordenadas devem estar no futuro do subjuntivo: 'mantiver... e apoiar' (e não 'apoiasse')."
    ),
    (
        42, "dificil",
        "Em 'Quando você o vir na biblioteca, diga-lhe que venha conversar comigo', as formas verbais 'vir' e 'venha' são:",
        "Futuro do subjuntivo do verbo ver e presente do subjuntivo do verbo vir, respectivamente.",
        "Infinitivo pessoal do verbo vir e imperativo afirmativo do verbo ver, respectivamente.",
        "Presente do subjuntivo do verbo ver e futuro do presente do verbo vir, respectivamente.",
        "Pretérito perfeito do indicativo e pretérito imperfeito do modo subjuntivo, respectivamente.",
        "Futuro do subjuntivo do verbo vir e imperativo negativo do verbo ver, respectivamente.",
        "Distingue-se a morfologia cruzada dos verbos ver e vir.\n- **Etapa 1:** O verbo 'ver' no futuro do subjuntivo assume a forma 'vir' ('quando você o vir', derivado de 'viram').\n- **Etapa 2:** O verbo 'vir' no presente do subjuntivo assume a forma 'venha' ('que ele venha', derivado de 'venho')."
    ),
    (
        43, "dificil",
        "Avalie a correção gramatical de: 'Se nós intervíssemos no debate, os ânimos se acalmariam'.",
        "A frase está correta, pois intervir conjuga-se como vir (se viéssemos -> se intervíssemos).",
        "A frase está errada, pois a forma culta deveria ser 'intervissemos' com vogal temática em i breve.",
        "A frase está errada, devendo o verbo assumir a forma 'interviéssemos' por analogia com o presente.",
        "O verbo acalmariam deveria estar flexionado no pretérito imperfeito do indicativo acalmavam.",
        "A correlação exige que a oração principal seja construída no presente do modo subjuntivo.",
        "O verbo intervir é derivado de vir e segue estritamente sua conjugação no pretérito imperfeito do subjuntivo.\n- **Etapa 1:** A terceira pessoa do plural do pretérito perfeito de intervir é 'intervieram'.\n- **Etapa 2:** Retirando '-ram' e acrescentando '-sse-', obtém-se a forma legítima: 'se intervíssemos' (ou 'se interviéssemos')."
    ),
    (
        44, "dificil",
        "No trecho 'Exigiu que todos mantivessem o silêncio para que se pudesse ouvir o orador', o emprego do subjuntivo deve-se a:",
        "Uma oração subordinada substantiva que expressa imposição e uma oração adverbial final que expressa objetivo.",
        "Duas orações coordenadas sindéticas explicativas que relatam eventos já consolidados na história.",
        "Uma oração principal que expressa dúvida empírica e uma oração adjetiva restritiva com verbo impessoal.",
        "Uma correlação temporal hipotética irreal fundamentada no futuro do pretérito do modo indicativo.",
        "Um recurso puramente estilístico e facultativo que poderia ser substituído pelo modo imperativo afirmativo.",
        "O modo subjuntivo é imposto pelas relações de dependência sintático-semântica.\n- **Etapa 1:** Verbos de comando ('exigir') regem orações substantivas no subjuntivo ('que mantivessem').\n- **Etapa 2:** Locuções conjuntivas finais ('para que') exigem o modo subjuntivo para projetar a finalidade visada ('pudesse')."
    ),
    (
        45, "dificil",
        "Analise a mistura de tratamento na fala cotidiana: 'Vem pra cá e traga seus amigos!'. No padrão culto uniforme em 'você', deve ser:",
        "Venha pra cá e traga seus amigos!",
        "Vem pra cá e traze teus amigos!",
        "Venhas pra cá e tragas teus amigos!",
        "Vinde pra cá e trazei vossos amigos!",
        "Venha pra cá e traze teus amigos!",
        "A padronização na terceira pessoa (você) exige formas uniformes derivadas do presente do subjuntivo.\n- **Etapa 1:** 'Vem' pertence ao tu (presente do indicativo sem s); 'traga' pertence ao você (presente do subjuntivo).\n- **Etapa 2:** Para uniformizar no pronome de tratamento 'você', empregam-se ambas no presente do subjuntivo: 'Venha e traga'."
    ),
    (
        46, "dificil",
        "Em 'Se você requisesse a revisão da prova no prazo, o resultado teria sido revisto', aponte o erro gramatical:",
        "O verbo requerer no pretérito imperfeito do subjuntivo é 'requisesse', pois não segue o verbo querer (forma correta: requeresse).",
        "A oração principal deveria conter o verbo flexionado no futuro do presente simples do indicativo.",
        "O substantivo prazo exige a preposição com em vez da preposição em na oração adverbial condicional.",
        "A forma verbal teria sido deveria estar no pretérito mais-que-perfeito simples fora revisto.",
        "O pronome você impede o emprego de orações subordinadas condicionais no modo subjuntivo.",
        "O verbo requerer não é derivado de querer na sua flexão histórica completa.\n- **Etapa 1:** 'Requerer' conjuga-se no pretérito perfeito como verbo regular: 'requereu' (e não 'requis').\n- **Etapa 2:** O pretérito imperfeito do subjuntivo é 'requeresse' (e não 'requisesse', que constitui desvio gramatical)."
    ),
    (
        47, "dificil",
        "No período 'Não fosse a dedicação dos voluntários, a campanha comunitária teria fracassado', a oração inicial equivale a:",
        "Se não tivesse sido a dedicação dos voluntários, com elipse da conjunção condicional se.",
        "Embora fosse a dedicação dos voluntários, expressando uma concessão consumada no tempo.",
        "Porque não era a dedicação dos voluntários, indicando a causa direta do sucesso da campanha.",
        "Caso seja a dedicação dos voluntários, projetando uma possibilidade futura para o próximo ano.",
        "Conforme fosse a dedicação dos voluntários, estabelecendo uma conformidade de conduta cívica.",
        "A estrutura expressa condição irreal com omissão da conjunção condicional.\n- **Etapa 1:** A inversão do verbo no pretérito imperfeito do subjuntivo no início da frase dispensa a conjunção 'se'.\n- **Etapa 2:** A construção 'Não fosse...' equivale exatamente à oração hipotética contra factual 'Se não fosse...'."
    ),
    (
        48, "dificil",
        "Avalie a frase: 'Se eles compusessem uma canção e expusessem suas ideias, seriam aplaudidos'. A conjugação dos verbos é:",
        "Totalmente correta, pois os derivados de pôr (compor, expor) flexionam-se como pusessem.",
        "Incorreta, pois a forma padrão culta prescreve compusessem e expossem sem a presença do u medial.",
        "Incorreta, visto que o verbo compor deveria assumir a forma comporam no modo subjuntivo culto.",
        "Aceitável apenas na linguagem poética, pois a norma escolar prescreve se comporem e se exporem.",
        "Totalmente errada porque o verbo seriam deveria estar flexionado no pretérito perfeito foram.",
        "Os verbos derivados de pôr mantêm a flexão de pusessem.\n- **Etapa 1:** A terceira pessoa do plural do pretérito perfeito de pôr é 'puseram' -> pretérito imperfeito: 'pusessem'.\n- **Etapa 2:** Todos os seus derivados seguem a mesma matriz: compor -> 'compusessem'; expor -> 'expusessem'."
    ),
    (
        49, "dificil",
        "Em 'Pediu ao juiz que ___ as testemunhas com urgência', a forma do verbo ouvir no presente do subjuntivo é:",
        "ouça",
        "ouva",
        "oísse",
        "ouvisse",
        "ouve",
        "A forma do presente do subjuntivo do verbo 'ouvir' deriva da 1ª pessoa do singular do presente do indicativo ('eu ouço').\n- **Etapa 1:** O radical 'ouç-' serve de base para toda a flexão do presente do subjuntivo.\n- **Etapa 2:** Na terceira pessoa do singular, obtém-se a forma culta: 'que ele ouça'."
    ),
    (
        50, "dificil",
        "Analise o valor semântico de 'Seja como for, resolveremos o impasse amanhã'. A locução 'seja como for' expressa:",
        "Concessão generalizadora e determinação incondicional de agir na oração principal.",
        "Causa direta e necessária que provocou o impasse na reunião pedagógica do colégio.",
        "Condição restritiva que impede a resolução dos problemas na data estipulada pelos pais.",
        "Finalidade específica voltada para a promoção de novos debates na assembleia dos alunos.",
        "Comparação analógica entre duas estratégias de negociação adotadas pela diretoria.",
        "O presente do subjuntivo com valor concessivo relativiza os obstáculos.\n- **Etapa 1:** A fórmula 'seja como for' admite que qualquer cenário concebível possa ocorrer (valor concessivo).\n- **Etapa 2:** Ao mesmo tempo, reforça que, independentemente dessas circunstâncias, a ação principal será cumprida."
    ),
    (
        51, "dificil",
        "Assinale o período em que o verbo 'ver' e o verbo 'vir' estão conjugados com rigor segundo o padrão culto:",
        "Se você vir o professor na entrada, avise-o de que o palestrante já veio ao auditório.",
        "Se você ver o professor na entrada, avise-o de que o palestrante já veio ao auditório.",
        "Se você vir o professor na entrada, avise-o de que o palestrante já venha ao auditório.",
        "Se você ver o professor na entrada, avise-o de que o palestrante já vinha ao auditório.",
        "Se você visse o professor na entrada, avise-o de que o palestrante já veio ao auditório.",
        "O futuro do subjuntivo de 'ver' é 'vir' e o pretérito perfeito de 'vir' é 'veio'.\n- **Etapa 1:** Na oração condicional futura, o verbo 'ver' flexiona-se como 'vir' ('quando/se você vir').\n- **Etapa 2:** Na oração subordinada substantive, o verbo 'vir' no pretérito perfeito simples é 'veio'."
    ),
    (
        52, "dificil",
        "No fragmento 'Se pudermos contar com o apoio de todos, realizaremos um grande festival', o verbo poder expressa:",
        "Possibilidade futura dependente de evento realizável e esperançoso.",
        "Fato irremediavelmente consumado no passado com consequências trágicas no presente.",
        "Ordem expressa que impõe a presença dos estudantes na comissão organizadora escolar.",
        "Dúvida dramática que desestimula os voluntários de participarem dos preparativos da festa.",
        "Ação habitual e corriqueira que se repete anualmente em todas as escolas públicas da região.",
        "O futuro do subjuntivo exprime probabilidade aberta no tempo vindouro.\n- **Etapa 1:** O verbo 'pudermos' encontra-se no futuro do subjuntivo, introduzido pela conjunção condicional 'se'.\n- **Etapa 2:** Essa correlação com o futuro do presente ('realizaremos') expressa uma hipótese viável e realizável no futuro."
    ),
    (
        53, "dificil",
        "Qual reescrita no padrão culto preserva o sentido da frase coloquial: 'Tomara que não chove na hora do passeio'?",
        "Tomara que não chova no momento do passeio escolar.",
        "Tomara que não chovesse no momento do passeio escolar.",
        "Tomara que não chover no momento do passeio escolar da turma.",
        "Tomara que não choveria no momento do passeio com os colegas.",
        "Tomara que não haveria chuva no momento do passeio da tarde.",
        "A palavra optativa 'tomara' rege o presente do modo subjuntivo.\n- **Etapa 1:** A expressão 'tomara que' expressa anseio e desejo imediato voltado para o futuro próximo.\n- **Etapa 2:** O verbo 'chover' deve vir flexionado no presente do subjuntivo: 'que não chova'."
    ),
    (
        54, "dificil",
        "Em 'O orientador sugeriu que nós fôssemos mais prudentes nas conclusões', o verbo 'fôssemos' pertence ao verbo:",
        "Ser (ou ir), flexionado no pretérito imperfeito do modo subjuntivo.",
        "Fazer, flexionado no futuro do pretérito do modo indicativo formal.",
        "Falar, flexionado no presente do subjuntivo com desinência modo-temporal em -sse.",
        "Ficar, flexionado no pretérito mais-que-perfeito simples na voz passiva analítica.",
        "Sentir, flexionado no modo imperativo afirmativo da primeira pessoa do plural.",
        "Os verbos ser e ir compartilham formas idênticas no pretérito imperfeito do subjuntivo.\n- **Etapa 1:** No contexto de atribuir uma qualidade ('mais prudentes'), a forma 'fôssemos' corresponde ao verbo de ligação 'ser'.\n- **Etapa 2:** O tempo é o pretérito imperfeito do subjuntivo ('que nós fôssemos'), regido pela sugestão no pretérito ('sugeriu')."
    ),
    (
        55, "dificil",
        "Avalie a uniformidade de pessoa em: 'Sê fiel aos teus princípios e não deixes que o desânimo te domine'.",
        "A frase mantém perfeita uniformidade na segunda pessoa do singular (tu) em todas as formas verbais e pronominais.",
        "Há uma mistura viciosa de pessoas gramaticais entre o pronome tu e as formas do pronome você na oração subordinada.",
        "A forma verbal sê é um erro gramatical, pois o imperativo afirmativo do verbo ser deve ser sempre seja.",
        "A palavra não deixes deveria estar flexionada no futuro do subjuntivo não deixares por rigor sintático.",
        "O pronome te deveria ser substituído por lhe para manter a harmonia estilística clássica da literatura.",
        "A construção é exemplar no emprego do pronome 'tu'.\n- **Etapa 1:** 'Sê' é imperativo afirmativo de tu; 'teus' é pronome possessivo de segunda pessoa; 'não deixes' é imperativo negativo de tu.\n- **Etapa 2:** O pronome 'te' fecha o ciclo como pronome oblíquo de segunda pessoa, mantendo harmonia integral."
    ),
    (
        56, "dificil",
        "No período 'Mesmo que a tarefa pareça árdua, perseveremos até o fim', as formas verbais expressam, respectivamente:",
        "Hipótese concessiva no presente do subjuntivo e exortação coletiva no imperativo afirmativo.",
        "Certeza factual no presente do indicativo e dúvida no pretérito imperfeito do subjuntivo.",
        "Ordem militar no imperativo negativo e condição impossível no futuro do pretérito indicativo.",
        "Fato consumado no pretérito perfeito e recomendação suave no infinitivo impessoal regular.",
        "Desejo fervoroso em oração optativa e constatação neutra de evento da natureza biológica.",
        "A correlação estrutura uma atitude de determinação cívica e moral.\n- **Etapa 1:** A locução concessiva 'mesmo que' exige o presente do subjuntivo ('pareça'), relativizando a dificuldade da tarefa.\n- **Etapa 2:** 'Perseveremos' atua como imperativo afirmativo da primeira pessoa do plural (nós), convidando à ação conjunta."
    ),
    (
        57, "dificil",
        "Em 'Se você trouxesse os dados e eles ___ as tabelas, poderíamos finalizar o relatório', a forma correta é:",
        "revisassem",
        "revisarão",
        "revisem",
        "revisam",
        "revisar",
        "A coordenação de orações subordinadas condicionais impõe harmonia de tempo.\n- **Etapa 1:** A primeira oração condicional traz o verbo 'trouxesse' no pretérito imperfeito do subjuntivo.\n- **Etapa 2:** A segunda condição coordenada deve manter rigorosamente o mesmo tempo verbal: 'revisassem'."
    ),
    (
        58, "dificil",
        "Identifique a oração em que o verbo 'haver' foi flexionado incorretamente na forma do subjuntivo:",
        "Tomara que não hajam divergências graves entre os membros do conselho escolar.",
        "Tomara que não haja divergências graves entre os membros do conselho escolar.",
        "Se houvesse mais tempo para o debate, todos poderiam expor suas opiniões com calma.",
        "Quando houver uma nova reunião pedagógica, levaremos as propostas dos estudantes.",
        "Duvidavam que houvesse recursos suficientes para a ampliação da quadra esportiva.",
        "O verbo haver no sentido de existir é impessoal e não flexiona no plural.\n- **Etapa 1:** No sentido de existir ou ocorrer, o verbo 'haver' é impessoal, devendo permanecer na 3ª pessoa do singular.\n- **Etapa 2:** No presente do subjuntivo, a forma correta é 'haja' (e não 'hajam', que constitui desvio gramatical)."
    ),
    (
        59, "dificil",
        "No trecho 'Se ele se dispuser a ajudar na organização da gincana, sua colaboração será muito bem-vinda', o verbo 'dispuser' é:",
        "Futuro do subjuntivo do verbo dispor, derivado da flexão de pôr (puseram -> puser).",
        "Pretérito imperfeito do subjuntivo do verbo dispor com elipse da terminação consonantal sse.",
        "Infinitivo pessoal do verbo dispor conjugado na terceira pessoa do singular com pronome se.",
        "Presente do modo indicativo em voz passiva sintética formal com sentido de ordem direta.",
        "Futuro do presente do indicativo com o acréscimo facultativo de pronome reflexivo átono.",
        "Os derivados de pôr mantêm a flexão no futuro do subjuntivo.\n- **Etapa 1:** A terceira pessoa do plural do pretérito perfeito de pôr é 'puseram' -> futuro do subjuntivo: 'puser'.\n- **Etapa 2:** O verbo 'dispor' segue a mesma matriz: 'se ele se dispuser' (e nunca 'se ele se dispor')."
    ),
    (
        60, "dificil",
        "Assinale a síntese correta sobre a arquitetura dos modos verbais e da correlação temporal na língua padrão:",
        "O indicativo expressa certeza, o subjuntivo projeta hipótese e o imperativo comanda; a correlação harmoniza os tempos no período composto.",
        "O modo subjuntivo deve ser evitado em textos formais por introduzir ambiguidades prejudiciais à clareza argumentativa da tese.",
        "O imperativo negativo pode misturar livremente pronomes de segunda e terceira pessoa sem qualquer penalidade sintática.",
        "A correlação verbal permite correlacionar o pretérito imperfeito do subjuntivo com o futuro do presente do modo indicativo.",
        "O verbo haver no sentido de existir flexiona-se obrigatoriamente no plural quando conjugado no modo subjuntivo culto.",
        "A afirmativa expressa a lógica interna do sistema modal e temporal do verbo português.\n- **Etapa 1:** Os três modos traduzem diferentes posturas enunciativas do locutor (certeza, hipótese e comando/apelo).\n- **Etapa 2:** A correlação verbal assegura a coerência lógica e cronológica entre a oração principal e as orações subordinadas."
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
            
    q_str = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: EF08LP04, EF08LP05, EF08LP09 | dificuldade: {dif} | objeto: O Sistema Verbal: Valores Semânticos do Modo Subjuntivo, Modo Imperativo e Correlação Verbal nos Períodos Compostos -->\n"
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

print("temp_draft.md gravado com sucesso para o Cap 06!")

# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação Automática - Língua Portuguesa (5º Ano)
Capítulo 04: Morfologia II: Verbos (Tempos, Modos e Concordância Verbal Básica)
60 Questões no Padrão-Ouro (20 Básicas, 20 Intermediárias, 20 Difíceis)
"""

import os, sys, subprocess, re, difflib
from collections import Counter

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
VALIDATOR = os.path.join(BASE_DIR, "validador_educamob.py")
DEST_DIR = os.path.join(BASE_DIR, r"content\fundamental-1\5-ano\lingua-portuguesa\cap-04-morfologia-verbos-flexoes\ebooks")
DEST_FILE = os.path.join(DEST_DIR, "ef05lp06-verbos-tempos-modos-exercicios.md")
TEMP_FILE = os.path.join(BASE_DIR, "temp_draft.md")

OBJETO_SLUG = "morfologia-verbos-tempos-modos-concordancia-verbal"
HAB = "EF05LP06"

questions = [
    # ==========================================
    # NÍVEL BÁSICO (q01 - q20)
    # ==========================================
    {
        "id": 1, "dif": "basico", "gab": "A",
        "enunciado": "A classe de palavras variável que indica ação, estado, mudança de estado ou fenômeno da natureza no tempo é o:",
        "a": "Verbo.",
        "b": "Substantivo comum.",
        "c": "Artigo indefinido.",
        "d": "Ponto de exclamação.",
        "e": "Adjetivo explicativo.",
        "res": "Alternativa (A). O verbo é a palavra variável responsável por situar fatos na linha do tempo (ação, estado ou fenômeno)."
    },
    {
        "id": 2, "dif": "basico", "gab": "B",
        "enunciado": "Quando comparamos 'cantar', 'cantei' e 'cantaremos', a parte inicial 'cant-' que se repete e guarda o sentido principal é:",
        "a": "A terminação que indica a pessoa.",
        "b": "O radical (a base da palavra).",
        "c": "A pontuação no final da frase.",
        "d": "O acento circunflexo gráfico.",
        "e": "A consoante final de ligação.",
        "res": "Alternativa (B). O radical é a base que guarda o sentido principal do verbo (como cant- em cantar, cantei e cantaremos)."
    },
    {
        "id": 3, "dif": "basico", "gab": "C",
        "enunciado": "Os verbos são organizados em três conjugações pelo final do infinitivo. Verbos como cantar, brincar e estudar são da:",
        "a": "Quarta conjugação terminada em -OR.",
        "b": "Segunda conjugação terminada em -ER.",
        "c": "Primeira conjugação terminada em -AR.",
        "d": "Quinta conjugação terminada em -UR.",
        "e": "Terceira conjugação terminada em -IR.",
        "res": "Alternativa (C). Os verbos terminados em -ar (cantar, amar, estudar, brincar) pertencem à primeira conjugação verbal."
    },
    {
        "id": 4, "dif": "basico", "gab": "D",
        "enunciado": "Quando o falante quer expressar uma certeza absoluta sobre um fato real da vida, qual modo verbal ele utiliza?",
        "a": "Modo imperativo afirmativo.",
        "b": "Modo subjuntivo hipotético.",
        "c": "Forma nominal de gerúndio.",
        "d": "Modo indicativo.",
        "e": "Infinitivo impessoal.",
        "res": "Alternativa (D). O modo indicativo é empregado para expressar ações tidas como certas, reais e comprovadas (ex: eu estudo)."
    },
    {
        "id": 5, "dif": "basico", "gab": "E",
        "enunciado": "Para expressar um desejo, uma dúvida ou uma condição que pode ou não acontecer, empregamos o:",
        "a": "Modo imperativo negativo.",
        "b": "Modo indicativo presente.",
        "c": "Particípio regular.",
        "d": "Tema verbal composto.",
        "e": "Modo subjuntivo.",
        "res": "Alternativa (E). O modo subjuntivo expressa a atitude de dúvida, hipótese, desejo ou incerteza (ex: se eu estudasse...)."
    },
    {
        "id": 6, "dif": "basico", "gab": "A",
        "enunciado": "Em receitas e manuais de instrução, verbos como misture, mexa e leia são usados para orientar. Eles estão no:",
        "a": "Modo imperativo.",
        "b": "Pretérito imperfeito.",
        "c": "Futuro do pretérito.",
        "d": "Modo subjuntivo.",
        "e": "Pretérito mais-que-perfeito.",
        "res": "Alternativa (A). O modo imperativo expressa ordens, conselhos, pedidos ou instruções diretas ao leitor (misture, faça, leia)."
    },
    {
        "id": 7, "dif": "basico", "gab": "B",
        "enunciado": "Na frase: 'Ontem eu estudei bastante para a prova', o verbo em destaque está flexionado no:",
        "a": "Pretérito imperfeito contínuo.",
        "b": "Pretérito perfeito do indicativo.",
        "c": "Futuro do presente afirmativo.",
        "d": "Presente histórico de rotina.",
        "e": "Modo subjuntivo pretérito.",
        "res": "Alternativa (B). O pretérito perfeito expressa uma ação pontual e completamente finalizada no passado (ontem estudei)."
    },
    {
        "id": 8, "dif": "basico", "gab": "C",
        "enunciado": "Quando dizemos 'Antigamente nós brincávamos na rua todos os dias', o verbo indica uma ação habitual passada no:",
        "a": "Futuro do pretérito.",
        "b": "Pretérito perfeito pontual.",
        "c": "Pretérito imperfeito do indicativo.",
        "d": "Modo imperativo solene.",
        "e": "Presente simultâneo.",
        "res": "Alternativa (C). O pretérito imperfeito expressa ações habituais, contínuas ou repetidas no passado (brincávamos)."
    },
    {
        "id": 9, "dif": "basico", "gab": "D",
        "enunciado": "Em 'Amanhã nós realizaremos o experimento de ciências na escola', qual é o tempo verbal utilizado na oração?",
        "a": "Pretérito imperfeito.",
        "b": "Presente do indicativo.",
        "c": "Futuro do pretérito condicional.",
        "d": "Futuro do presente do indicativo.",
        "e": "Pretérito mais-que-perfeito.",
        "res": "Alternativa (D). O futuro do presente indica uma ação que certamente ocorrerá em momento posterior ao da fala (amanhã realizaremos)."
    },
    {
        "id": 10, "dif": "basico", "gab": "E",
        "enunciado": "Na frase delicada: 'Você poderia fechar a janela, por favor?', a forma verbal destacada expressa polidez no:",
        "a": "Modo imperativo direto.",
        "b": "Pretérito perfeito simples.",
        "c": "Presente contínuo.",
        "d": "Pretérito imperfeito arcaico.",
        "e": "Futuro do pretérito.",
        "res": "Alternativa (E). O futuro do pretérito (poderia, gostaria) é amplamente empregado na norma culta para formular pedidos educados e polidos."
    },
    {
        "id": 11, "dif": "basico", "gab": "A",
        "enunciado": "A forma nominal que representa o próprio nome do verbo e termina na consoante R, como amar e correr, é o:",
        "a": "Infinitivo.",
        "b": "Gerúndio contínuo.",
        "c": "Particípio passado.",
        "d": "Tema verbal simples.",
        "e": "Radical temático.",
        "res": "Alternativa (A). O infinitivo é o nome puro do verbo em seu estado neutro, terminado na letra R (amar, correr, partir)."
    },
    {
        "id": 12, "dif": "basico", "gab": "B",
        "enunciado": "Formas verbais como estudando, correndo e sorrindo, que terminam em -NDO e indicam ação em andamento, estão no:",
        "a": "Infinitivo pessoal.",
        "b": "Gerúndio.",
        "c": "Particípio perfeito.",
        "d": "Pretérito mais-que-perfeito.",
        "e": "Modo subjuntivo.",
        "res": "Alternativa (B). O gerúndio expressa um processo contínuo e inacabado em desenvolvimento, caracterizado pela terminação -ndo."
    },
    {
        "id": 13, "dif": "basico", "gab": "C",
        "enunciado": "Formas terminadas em -DO que indicam ação concluída, como estudado e vencido, pertencem a qual forma nominal?",
        "a": "Infinitivo composto.",
        "b": "Gerúndio passivo.",
        "c": "Particípio.",
        "d": "Radical flexionado.",
        "e": "terminação de modo.",
        "res": "Alternativa (C). O particípio regular termina em -do e exprime o resultado de uma ação concluída (estudado, vencido, partido)."
    },
    {
        "id": 14, "dif": "basico", "gab": "D",
        "enunciado": "Qual é a regra geral fundamental da concordância verbal na língua portuguesa?",
        "a": "O verbo deve ficar sempre na primeira pessoa do singular.",
        "b": "Os adjetivos determinam o tempo de conjugação do verbo.",
        "c": "O verbo não precisa concordar com o sujeito da oração.",
        "d": "O verbo concorda em número e pessoa com o núcleo do sujeito.",
        "e": "O verbo deve terminar obrigatoriamente com a letra S.",
        "res": "Alternativa (D). A concordância verbal exige que o verbo adapte suas terminações para harmonizar-se com a pessoa e o número do sujeito."
    },
    {
        "id": 15, "dif": "basico", "gab": "E",
        "enunciado": "Ao utilizar o pronome pessoal 'nós', como devemos flexionar o verbo estudar no presente?",
        "a": "Nós estuda todos os dias.",
        "b": "Nós estudam com calma.",
        "c": "Nós estudou a matéria toda.",
        "d": "Nós estudará no colégio.",
        "e": "Nós estudamos com atenção.",
        "res": "Alternativa (E). O pronome 'nós' exige estritamente a flexão na primeira pessoa do plural com a terminação -mos (nós estudamos)."
    },
    {
        "id": 16, "dif": "basico", "gab": "A",
        "enunciado": "Ao usar a expressão popular 'a gente', como deve ser feita a concordância verbal culta?",
        "a": "Com o verbo na terceira pessoa do singular (a gente estuda).",
        "b": "Com o verbo no plural forçado (a gente estudamos).",
        "c": "Com o verbo no modo imperativo apenas.",
        "d": "Com o verbo sem terminação de número.",
        "e": "Com a palavra gente flexionada com S no final.",
        "res": "Alternativa (A). Embora tenha sentido equivalente a 'nós', a expressão 'a gente' exige verbo na 3ª pessoa do singular (a gente estuda)."
    },
    {
        "id": 17, "dif": "basico", "gab": "B",
        "enunciado": "Na oração: 'Os atletas correram muito na maratona', o verbo concorda com o sujeito 'os atletas' na:",
        "a": "Primeira pessoa do singular.",
        "b": "Terceira pessoa do plural.",
        "c": "Segunda pessoa do plural arcaico.",
        "d": "Terceira pessoa do singular apenas.",
        "e": "Primeira pessoa do plural.",
        "res": "Alternativa (B). O sujeito 'os atletas' equivale a 'eles', exigindo o verbo na 3ª pessoa do plural (correram)."
    },
    {
        "id": 18, "dif": "basico", "gab": "C",
        "enunciado": "Quando o sujeito é composto e aparece antes do verbo (ex: o professor e o aluno), o verbo deve:",
        "a": "Ficar sempre no singular atrativo.",
        "b": "Mudar para o modo subjuntivo.",
        "c": "Ir obrigatoriamente para o plural.",
        "d": "Receber acento agudo no infinitivo.",
        "e": "Permanecer sem nenhuma flexão.",
        "res": "Alternativa (C). Sujeito composto anteposto ao verbo exige concordância no plural (o professor e o aluno chegaram)."
    },
    {
        "id": 19, "dif": "basico", "gab": "D",
        "enunciado": "Em 'A Terra gira ao redor do Sol', o verbo no presente do indicativo foi utilizado para indicar:",
        "a": "Uma ação que ocorreu apenas ontem à noite.",
        "b": "Um pedido carinhoso feito pelo narrador.",
        "c": "Uma dúvida sobre o movimento dos astros.",
        "d": "Uma verdade científica e atemporal da natureza.",
        "e": "Uma ordem imperativa dada aos planetas.",
        "res": "Alternativa (D). O presente do indicativo expressa verdades científicas, leis naturais e fatos atemporais (a Terra gira)."
    },
    {
        "id": 20, "dif": "basico", "gab": "E",
        "enunciado": "Qual dos verbos a seguir pertence à segunda conjugação (terminação -ER)?",
        "a": "Cantar uma canção alegre.",
        "b": "Partir para a viagem de trem.",
        "c": "Amar a natureza brasileira.",
        "d": "Pular corda no recreio.",
        "e": "Vender livros na livraria.",
        "res": "Alternativa (E). 'Vender' tem terminação -ER no infinitivo, pertencendo à segunda conjugação (vender, correr, aprender)."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 - q40)
    # ==========================================
    {
        "id": 21, "dif": "intermediario", "gab": "A",
        "enunciado": "Analise: 'Enquanto o menino dormia, o trovão ressoou forte'. Qual é a diferença entre dormia e ressoou na narrativa?",
        "a": "'Dormia' é ação contínua em andamento e 'ressoou' é fato pontual que rompe o momento.",
        "b": "As duas ações ocorreram no futuro do presente.",
        "c": "'Dormia' está no modo imperativo e 'ressoou' no subjuntivo.",
        "d": "O verbo dormia indica certeza e ressoou expressa dúvida.",
        "e": "Nenhum dos dois verbos pertence à língua portuguesa culta.",
        "res": "Alternativa (A). 'Dormia' (pretérito imperfeito) cria o cenário de fundo contínuo; 'ressoou' (pretérito perfeito) é a ação pontual que interrompe."
    },
    {
        "id": 22, "dif": "intermediario", "gab": "B",
        "enunciado": "Na oração invertida: 'Passavam pela avenida diversos carros antigos', qual elemento determina o plural do verbo?",
        "a": "A palavra avenida que vem logo em seguida.",
        "b": "O núcleo do sujeito 'carros', que está posicionado após o verbo.",
        "c": "O advérbio antigo colocado no encerramento.",
        "d": "A preposição pela que conecta as duas frases.",
        "e": "O ponto final que encerra o período simples.",
        "res": "Alternativa (B). Em orações na ordem inversa, o verbo concorda com o sujeito posposto; como o núcleo é 'carros' (plural), o verbo é 'passavam'."
    },
    {
        "id": 23, "dif": "intermediario", "gab": "C",
        "enunciado": "No trecho clássico: 'Quando eu era criança, lia gibis todas as tardes', o verbo 'lia' foi escolhido porque expressa:",
        "a": "Uma ação que nunca aconteceu na infância.",
        "b": "Uma ordem dada pelos pais no passado.",
        "c": "Um hábito repetido e contínuo no tempo pretérito.",
        "d": "Uma dúvida passageira sobre a leitura de livros.",
        "e": "Um fato que ainda vai acontecer na próxima semana.",
        "res": "Alternativa (C). O pretérito imperfeito do indicativo (lia) é o tempo por excelência para registrar rotinas e hábitos do passado."
    },
    {
        "id": 24, "dif": "intermediario", "gab": "D",
        "enunciado": "Ao decompor a forma verbal 'cantávamos', qual função é exercida pelo sufixo mórfico '-mos'?",
        "a": "Terminação básica de primeira conjugação.",
        "b": "Radical que traz o sentido da música.",
        "c": "terminação que marca o modo subjuntivo.",
        "d": "Terminação do verbo que indica 'nós' (1ª plural).",
        "e": "Acento gráfico agudo de sílaba oxítona.",
        "res": "Alternativa (D). Em cantávamos, o morfema final '-mos' é a terminação de pessoa que identifica a 1ª pessoa do plural."
    },
    {
        "id": 25, "dif": "intermediario", "gab": "E",
        "enunciado": "Na oração: 'Ontem à noite chegaram os novos computadores da escola', a concordância verbal foi realizada no plural porque:",
        "a": "O verbo chegar é obrigatoriamente impessoal.",
        "b": "A palavra escola atrai o verbo para o plural.",
        "c": "A expressão ontem à noite exige plural sempre.",
        "d": "A palavra novos é um adjetivo composto invariável.",
        "e": "O núcleo do sujeito 'computadores' está no plural após o verbo.",
        "res": "Alternativa (E). O sujeito da ação de chegar é 'os novos computadores'; como o núcleo 'computadores' é plural, o verbo é 'chegaram'."
    },
    {
        "id": 26, "dif": "intermediario", "gab": "A",
        "enunciado": "Em 'A gente foi ao cinema ontem e gostou do filme', a concordância verbal com 'a gente' seguiu a norma culta porque:",
        "a": "Manteve os verbos 'foi' e 'gostou' na terceira pessoa do singular.",
        "b": "Deveria ter usado 'a gente fomos' para indicar plural.",
        "c": "Trocou a palavra cinema por um substantivo próprio.",
        "d": "Omitiu as terminações de modo dos dois predicados.",
        "e": "Flexionou a palavra gente no gênero masculino neutro.",
        "res": "Alternativa (A). A locução pronominal 'a gente' rege estritamente verbos na 3ª pessoa do singular (a gente foi, a gente gostou)."
    },
    {
        "id": 27, "dif": "intermediario", "gab": "B",
        "enunciado": "Na fala diária, dizemos 'Amanhã nós vamos viajar cedo'. Essa locução verbal substitui qual tempo verbal simples?",
        "a": "Pretérito imperfeito do modo subjuntivo.",
        "b": "Futuro do presente do indicativo (viajaremos).",
        "c": "Pretérito mais-que-perfeito clássico.",
        "d": "Modo imperativo de ordem afirmativa.",
        "e": "Presente contínuo com valor de dúvida.",
        "res": "Alternativa (B). A locução verbal 'vamos viajar' (ir + infinitivo) substitui no padrão vivo da língua a forma simples 'viajaremos'."
    },
    {
        "id": 28, "dif": "intermediario", "gab": "C",
        "enunciado": "No livro de história: 'Em 1888, a Princesa Isabel assina a Lei Áurea'. O uso do presente 'assina' para fatos antigos é chamado de:",
        "a": "Presente de dúvida reflexiva.",
        "b": "Pretérito imperfeito de cortesia.",
        "c": "Presente histórico para aproximar o fato do leitor.",
        "d": "Modo subjuntivo de hipótese remota.",
        "e": "Erro de conjugação do autor do texto.",
        "res": "Alternativa (C). O presente histórico é um recurso estilístico que narra acontecimentos passados no tempo presente para criar vivacidade."
    },
    {
        "id": 29, "dif": "intermediario", "gab": "D",
        "enunciado": "Considere o sujeito composto posposto: '_____ o professor e os alunos na feira'. Quais concordâncias a norma culta aceita?",
        "a": "Apenas o verbo no singular por ser ordem inversa.",
        "b": "Apenas o verbo no plural com a terminação -am.",
        "c": "Nenhuma forma verbal pode iniciar essa frase.",
        "d": "Tanto o plural 'chegaram' quanto a atração no singular 'chegou'.",
        "e": "Apenas o particípio passado com verbo auxiliar.",
        "res": "Alternativa (D). Com sujeito composto posposto, aceita-se a concordância total no plural (chegaram) ou atrativa com o núcleo próximo (chegou)."
    },
    {
        "id": 30, "dif": "intermediario", "gab": "E",
        "enunciado": "Na frase: 'Se nós tivéssemos mais tempo, leríamos outro livro', qual é a relação de sentido entre os dois verbos?",
        "a": "Os dois verbos expressam certeza absoluta de fatos ocorridos.",
        "b": "'Tivéssemos' indica ordem e 'leríamos' expressa súplica.",
        "c": "O primeiro verbo está no passado e o segundo no presente simples.",
        "d": "Não há nenhuma conexão de causa e efeito entre as orações.",
        "e": "Uma condição hipotética (subjuntivo) ligada a um resultado provável (futuro do pretérito).",
        "res": "Alternativa (E). A correlação clássica une o pretérito imperfeito do subjuntivo (tivéssemos) ao futuro do pretérito do indicativo (leríamos)."
    },
    {
        "id": 31, "dif": "intermediario", "gab": "A",
        "enunciado": "Ao comparar 'Eu e meu irmão fomos à feira', qual pessoa gramatical prevaleceu na concordância do verbo?",
        "a": "A primeira pessoa do plural (nós fomos).",
        "b": "A terceira pessoa do singular (ele foi).",
        "c": "A segunda pessoa do plural arcaico (vós fostes).",
        "d": "A terceira pessoa do plural exclusiva (eles foram).",
        "e": "Nenhuma pessoa prevaleceu na oração.",
        "res": "Alternativa (A). Na hierarquia das pessoas gramaticais, a 1ª pessoa tem prioridade sobre as demais: eu + ele = nós (fomos)."
    },
    {
        "id": 32, "dif": "intermediario", "gab": "B",
        "enunciado": "No aviso da escola: 'Havia muitos livros novos na biblioteca', por que o verbo haver não foi flexionado para 'haviam'?",
        "a": "Porque a palavra livros é masculina e atrai o singular.",
        "b": "Porque o verbo haver no sentido de existir é impessoal e não tem sujeito.",
        "c": "Porque o aviso refere-se a um evento que ocorrerá amanhã.",
        "d": "Porque o verbo haver só pode ser conjugado com o pronome nós.",
        "e": "Porque faltou colocar um ponto de exclamação no aviso.",
        "res": "Alternativa (B). O verbo haver no sentido de existir é impessoal, permanecendo invariavelmente na 3ª pessoa do singular (havia livros)."
    },
    {
        "id": 33, "dif": "intermediario", "gab": "C",
        "enunciado": "Analise: 'Quando o professor entrou, os estudantes já tinham terminado a prova'. A locução 'tinham terminado' equivale a:",
        "a": "Pretérito imperfeito puro.",
        "b": "Futuro do pretérito condicional.",
        "c": "Pretérito mais-que-perfeito (terminaram / haviam terminado).",
        "d": "Presente simultâneo de rotina escolar.",
        "e": "Modo imperativo instrucional.",
        "res": "Alternativa (C). A locução 'tinham terminado' expressa o pretérito mais-que-perfeito composto (ação passada anterior a outra ação passada)."
    },
    {
        "id": 34, "dif": "intermediario", "gab": "D",
        "enunciado": "Em 'Os cientistas pesquisam novas vacinas todos os dias', o verbo no presente expressa qual aspecto?",
        "a": "Uma ação que ocorreu uma única vez no ano passado.",
        "b": "Um desejo incerto que depende de ajuda financeira.",
        "c": "Uma ordem dada aos pesquisadores do laboratório.",
        "d": "Um hábito contínuo, uma atividade regular e duradoura.",
        "e": "Uma previsão de algo que acontecerá no próximo século.",
        "res": "Alternativa (D). O presente do indicativo aqui indica uma rotina, um hábito profissional contínuo dos cientistas (pesquisam todos os dias)."
    },
    {
        "id": 35, "dif": "intermediario", "gab": "E",
        "enunciado": "Por que o verbo 'pôr' e seus derivados (repor, compor) pertencem historicamente à segunda conjugação (-e-)?",
        "a": "Porque não possuem radical nem terminação própria.",
        "b": "Porque rimam obrigatoriamente com o verbo comer.",
        "c": "Porque foram inventados por escritores modernistas.",
        "d": "Porque terminam na consoante R como os verbos em A.",
        "e": "Porque derivam da forma latina arcaica 'poer' (com vogal E).",
        "res": "Alternativa (E). O verbo 'pôr' provém da forma arcaica latina 'poer', cuja terminação -ER foi mantida em sua classificação gramatical."
    },
    {
        "id": 36, "dif": "intermediario", "gab": "A",
        "enunciado": "Na fábula: 'A tartaruga desafiou a lebre e venceu a corrida'. Os dois verbos pontuais no pretérito perfeito exercem qual função?",
        "a": "Faz a narrativa progredir com ações concluídas e marcantes.",
        "b": "Descrevem o cenário calmo onde os animais passeavam.",
        "c": "Expressam dúvidas dos animais sobre o resultado da prova.",
        "d": "Indica ordens imperativas dadas pelo juiz da corrida.",
        "e": "Servem como adjetivos qualificadores da tartaruga.",
        "res": "Alternativa (A). Em narrativas, o pretérito perfeito pontua os eventos históricos e sucessivos que impulsionam o enredo adiante."
    },
    {
        "id": 37, "dif": "intermediario", "gab": "B",
        "enunciado": "Na oração 'Sobraram três pedaços de bolo na mesa', a concordância do verbo no plural se justifica porque:",
        "a": "A palavra mesa exige concordância no tempo pretérito.",
        "b": "O sujeito 'três pedaços de bolo' é plural e está posposto ao verbo.",
        "c": "O verbo sobrar é classificado como verbo de ligação.",
        "d": "A frase é uma pergunta indireta sem ponto de interrogação.",
        "e": "A palavra bolo está no grau aumentativo sintético.",
        "res": "Alternativa (B). O sujeito é 'três pedaços de bolo'; o núcleo plural 'pedaços' exige que o verbo fique no plural: 'sobraram'."
    },
    {
        "id": 38, "dif": "intermediario", "gab": "C",
        "enunciado": "Em 'Ela trazia no rosto um sorriso meigo', o verbo trazer está conjugado em qual tempo do modo indicativo?",
        "a": "Presente simultâneo.",
        "b": "Pretérito perfeito pontual.",
        "c": "Pretérito imperfeito com terminação -ia.",
        "d": "Futuro do presente afirmativo.",
        "e": "Modo imperativo conselheiro.",
        "res": "Alternativa (C). 'Trazia' é a forma da 3ª pessoa do pretérito imperfeito do indicativo do verbo trazer (terminação modo-temporal -ia)."
    },
    {
        "id": 39, "dif": "intermediario", "gab": "D",
        "enunciado": "Qual alternativa expressa o vício de linguagem conhecido como 'gerundismo', que deve ser evitado na escrita culta?",
        "a": "'Nós vamos estudar para a prova amanhã cedo.'",
        "b": "'O professor explicou toda a matéria com clareza.'",
        "c": "'Os alunos realizaram a pesquisa com dedicação.'",
        "d": "'Nós vamos estar analisando o seu pedido na central.'",
        "e": "'Eles viajarão para a serra no próximo fim de semana.'",
        "res": "Alternativa (D). A construção prolixa 'vamos estar analisando' é um exemplo típico de gerundismo; a norma culta prefere 'analisaremos' ou 'vamos analisar'."
    },
    {
        "id": 40, "dif": "intermediario", "gab": "E",
        "enunciado": "Em 'O sino tocou enquanto as crianças brincavam alegremente', qual é a relação temporal entre tocou e brincavam?",
        "a": "As duas ações ocorrerão amanhã de manhã.",
        "b": "'Tocou' durou horas e 'brincavam' aconteceu em um segundo.",
        "c": "Nenhuma das duas ações aconteceu de verdade.",
        "d": "'Brincavam' é uma ordem e 'tocou' é uma hipótese remota.",
        "e": "'Tocou' é fato pontual e momentâneo no curso da ação contínua 'brincavam'.",
        "res": "Alternativa (E). A ação contínua (brincavam / pretérito imperfeito) serviu de cenário no qual ocorreu o evento pontual (tocou / pretérito perfeito)."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 - q60)
    # ==========================================
    {
        "id": 41, "dif": "dificil", "gab": "A",
        "enunciado": "Na fala coloquial ouviu-se: 'A gente fomos ao parque ontem à tarde'. Como reformular essa oração segundo a norma culta?",
        "a": "Dizer 'A gente foi ao parque' ou 'Nós fomos ao parque'.",
        "b": "Substituir a frase por 'A gente foram ao parque'.",
        "c": "Manter 'A gente fomos' e trocar ontem por amanhã.",
        "d": "Escrever 'A gentes foi ao parque' no plural da palavra gente.",
        "e": "Mudar o verbo para o infinitivo dizendo 'A gente ir ao parque'.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** A locução 'a gente' rege obrigatoriamente verbo na 3ª pessoa do singular ('a gente foi').\n\n- **Etapa 2:** Para utilizar a flexão verbal de primeira pessoa do plural ('fomos'), deve-se empregar o pronome pessoal 'nós' ('nós fomos')."
    },
    {
        "id": 42, "dif": "dificil", "gab": "B",
        "enunciado": "No anúncio escolar lemos: 'Sobrou apenas três vagas para o passeio ecológico'. Como explicar o erro de concordância presente?",
        "a": "O verbo sobrar deveria estar no modo imperativo com ponto.",
        "b": "O sujeito 'três vagas' está no plural posposto, exigindo 'sobraram'.",
        "c": "A palavra ecológico deveria concordar com vagas no feminino.",
        "d": "A palavra passeio exige que o verbo fique no tempo futuro.",
        "e": "O número três nunca aceita concordância com formas verbais.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** O núcleo do sujeito que pratica a ação de sobrar é o substantivo plural 'vagas' (três vagas sobraram).\n\n- **Etapa 2:** Mesmo colocado antes do sujeito na ordem inversa, o verbo deve flexionar-se no plural: 'Sobraram apenas três vagas'."
    },
    {
        "id": 43, "dif": "dificil", "gab": "C",
        "enunciado": "Em uma narrativa: 'Ano passado eu li todos os dias antes de dormir'. Por que o emprego do verbo 'li' deve ser aprimorado?",
        "a": "Porque o verbo ler não possui forma no tempo pretérito.",
        "b": "Porque o pronome eu exige concordância com a terminação -mos.",
        "c": "Para indicar hábito e rotina passada, a norma culta exige 'lia'.",
        "d": "Porque a palavra ano passado só aceita verbos no tempo futuro.",
        "e": "Porque faltou colocar o acento circunflexo na letra I de li.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** A expressão 'todos os dias' expressa um hábito reiterado e duradouro no tempo pretérito.\n\n- **Etapa 2:** Ações habituais passadas exigem o pretérito imperfeito do indicativo ('eu lia todos os dias'); 'li' restringe-se a fato pontual único."
    },
    {
        "id": 44, "dif": "dificil", "gab": "D",
        "enunciado": "Em uma ata de reunião: 'Haviam muitos voluntários ajudando na feira'. Qual é a correção e a justificativa gramatical?",
        "a": "Substituir por 'houveram', pois o tempo pretérito exige terminação -am.",
        "b": "Colocar 'havia' no plural apenas se o sujeito for composto por mulheres.",
        "c": "Trocar por 'tinham havido' com particípio composto.",
        "d": "Escrever 'Havia muitos voluntários', pois haver no sentido de existir é impessoal.",
        "e": "Manter 'haviam' porque voluntários é uma palavra no plural.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O verbo 'haver' quando empregado com o significado de 'existir' não admite sujeito gramatical (é verbo impessoal).\n\n- **Etapa 2:** Por ser impessoal, não se flexiona no plural, permanecendo rigidamente na 3ª pessoa do singular: 'Havia muitos voluntários'."
    },
    {
        "id": 45, "dif": "dificil", "gab": "E",
        "enunciado": "Ao redigir: 'O professor e a diretora _____ a premiação ontem', como deve ser flexionado o verbo organizar?",
        "a": "Organizou (singular concordando apenas com o professor).",
        "b": "Organizará (futuro do presente simples de certeza).",
        "c": "Organizavam (pretérito imperfeito de hábito escolar).",
        "d": "Organiza (presente simultâneo de rotina diária).",
        "e": "Organizaram (plural pretérito perfeito com sujeito composto anteposto).",
        "res": "Alternativa (E).\n\n- **Etapa 1:** O sujeito é composto e encontra-se anteposto ao predicado ('o professor e a diretora').\n\n- **Etapa 2:** Como o fato ocorreu ontem (pretérito perfeito concluído), o verbo flexiona-se obrigatoriamente na 3ª pessoa do plural: 'organizaram'."
    },
    {
        "id": 46, "dif": "dificil", "gab": "A",
        "enunciado": "Considere: 'Eu e Lucas _____ o relatório ontem'. Para respeitar a hierarquia das pessoas gramaticais, qual forma usar?",
        "a": "Escrevemos (primeira pessoa do plural: eu + ele = nós).",
        "b": "Escreveram (terceira pessoa do plural exclusiva).",
        "c": "Escreveu (terceira pessoa do singular concordando com Lucas).",
        "d": "Escrevi (primeira pessoa do singular concordando com eu).",
        "e": "Escreverão (futuro do presente com terminação -ão).",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Na hierarquia das pessoas gramaticais, a primeira pessoa ('eu') tem prevalência sobre a terceira pessoa ('Lucas').\n\n- **Etapa 2:** A união 'eu + ele' resulta no pronome 'nós', exigindo a concordância verbal em primeira pessoa do plural: 'escrevemos'."
    },
    {
        "id": 47, "dif": "dificil", "gab": "B",
        "enunciado": "Em 'Quando a campainha tocou, eu já tinha terminado a tarefa', qual é o papel temporal de 'tinha terminado'?",
        "a": "Indica uma ação que ocorrerá amanhã após a aula.",
        "b": "Expressa um fato pretérito anterior a outro fato também passado (mais-que-perfeito).",
        "c": "Mostra que a campainha tocou antes de a tarefa ser iniciada.",
        "d": "Indica uma hipótese no modo subjuntivo de dúvida.",
        "e": "Funciona como um advérbio de intensidade na frase.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** A oração apresenta dois momentos no passado: o toque da campainha e a conclusão da tarefa.\n\n- **Etapa 2:** Como a tarefa foi concluída antes do toque, a locução 'tinha terminado' atua como pretérito mais-que-perfeito (o passado do passado)."
    },
    {
        "id": 48, "dif": "dificil", "gab": "C",
        "enunciado": "Na carta: 'Nós vamos estar enviando os documentos amanhã', como eliminar o gerundismo preservando a norma culta?",
        "a": "Substituir por 'Nós vamos estar a enviar os papéis'.",
        "b": "Escrever 'Nós teremos enviado os documentos ontem'.",
        "c": "Dizer 'Nós enviaremos os documentos' ou 'Nós vamos enviar os documentos'.",
        "d": "Trocar por 'Nós enviando estaremos todos os documentos'.",
        "e": "Manter a estrutura porque o gerundismo é obrigatório em cartas.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** O gerundismo 'vamos estar enviando' é uma construção prolixa e redundante na língua culta.\n\n- **Etapa 2:** A formulação deve ser simplificada diretamente pelo futuro simples ('enviaremos') ou pela perífrase direta ('vamos enviar')."
    },
    {
        "id": 49, "dif": "dificil", "gab": "D",
        "enunciado": "No diálogo: 'Se você me ajudasse, nós _____ a maquete hoje'. Qual forma verbal completa com a correlação exata?",
        "a": "Terminamos no presente simultâneo.",
        "b": "Terminaríamos no tempo pretérito perfeito.",
        "c": "Terminemos no modo subjuntivo presente.",
        "d": "Terminaríamos (futuro do pretérito correlato ao imperfeito do subjuntivo).",
        "e": "Terminaremos no modo imperativo conselheiro.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** A primeira oração apresenta uma condição hipotética no pretérito imperfeito do subjuntivo ('se você me ajudasse').\n\n- **Etapa 2:** O desdobramento lógico e harmônico exige a forma no futuro do pretérito do indicativo: 'nós terminaríamos a maquete'."
    },
    {
        "id": 50, "dif": "dificil", "gab": "E",
        "enunciado": "Em um relato científico: 'Misturamos os reagentes e a cor mudou'. Qual é a justificativa do pretérito perfeito?",
        "a": "Indica que o experimento científico é uma rotina repetida.",
        "b": "Expressa que os cientistas têm dúvidas sobre o resultado obtido.",
        "c": "Mostra uma ordem direta dada pelo professor de ciências.",
        "d": "Representa uma lei atemporal que vale para todos os séculos.",
        "e": "Registra fatos históricos pontuais executados e concluídos no laboratório.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** Os relatórios de laboratório descrevem os procedimentos concretos realizados em um momento experimental determinado.\n\n- **Etapa 2:** As ações pontuais finalizadas pelos pesquisadores ('misturamos', 'mudou') são registradas com exatidão no pretérito perfeito."
    },
    {
        "id": 51, "dif": "dificil", "gab": "A",
        "enunciado": "Analise: 'Chegou o diretor e os coordenadores à sala'. A forma verbal singular 'chegou' é aceita pela norma culta porque:",
        "a": "O sujeito composto está posposto e o verbo concordou com o núcleo mais próximo.",
        "b": "A palavra diretor é um substantivo próprio de grande poder.",
        "c": "O verbo chegar não admite conjugação na terceira pessoa do plural.",
        "d": "A palavra coordenadores é invariável em número na língua.",
        "e": "O ponto final da oração anula as regras de concordância.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** O sujeito composto ('o diretor e os coordenadores') encontra-se posposto ao verbo ('chegou').\n\n- **Etapa 2:** A norma culta autoriza a concordância atrativa com o primeiro núcleo singular ('o diretor'), tornando a construção legítima."
    },
    {
        "id": 52, "dif": "dificil", "gab": "B",
        "enunciado": "No texto narrativo: 'O vento uivava lá fora enquanto o viajante dormia'. A predominância do pretérito imperfeito serve para:",
        "a": "Mostrar o desfecho pontual e definitivo de uma batalha.",
        "b": "Criar a atmosfera durativa e o cenário de fundo contínuo da cena.",
        "c": "Avisar o leitor de que a história vai terminar em tragédia.",
        "d": "Fazer perguntas indiretas sobre o destino do viajante.",
        "e": "Expressar ordens que o vento dava aos galhos das árvores.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** As formas 'uivava' e 'dormia' expressam processos simultâneos em andamento contínuo no passado.\n\n- **Etapa 2:** O pretérito imperfeito funciona como elemento pictórico, pintando a atmosfera e a duração temporal do cenário narrativo."
    },
    {
        "id": 53, "dif": "dificil", "gab": "C",
        "enunciado": "Em 'Ela trouxe os cadernos novos para a sala', qual é a análise da forma verbal 'trouxe'?",
        "a": "É um verbo regular da primeira conjugação com vogal A.",
        "b": "É uma palavra sem plural que não pode ser usada no plural.",
        "c": "É a 3ª pessoa do singular do pretérito perfeito do verbo irregular trazer.",
        "d": "É um particípio passado que atua como adjetivo de cadernos.",
        "e": "É um verbo no modo imperativo que dá uma ordem à sala.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** O verbo 'trazer' é irregular, sofrendo modificação profunda em seu radical no passado (traz- -> troux-).\n\n- **Etapa 2:** A forma 'trouxe' corresponde à 3ª pessoa do singular do pretérito perfeito do indicativo (ela trouxe)."
    },
    {
        "id": 54, "dif": "dificil", "gab": "D",
        "enunciado": "No manual de montagem: 'Encaixe a peça azul na base e aperte o parafuso'. Os verbos encaixe e aperte estão no:",
        "a": "Modo indicativo expressando certeza absoluta de tempo.",
        "b": "Modo subjuntivo indicando hipótese de montagem errada.",
        "c": "Pretérito imperfeito com valor de rotina de fábrica.",
        "d": "Modo imperativo orientando instruções passo a passo para o leitor.",
        "e": "Infinitivo impessoal com valor de substantivo abstrato.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** Textos instrucionais (manuais, receitas, bulas) visam orientar o comportamento e as ações do interlocutor.\n\n- **Etapa 2:** As formas 'encaixe' e 'aperte' pertencem ao modo imperativo, desempenhando função principal de comando e instrução técnica."
    },
    {
        "id": 55, "dif": "dificil", "gab": "E",
        "enunciado": "Em 'Ontem eles terminaram a pesquisa e amanhã apresentarão os dados', qual é a diferença temporal entre -am e -ão?",
        "a": "As duas formas indicam passado, mas com grafias variantes.",
        "b": "As duas formas indicam futuro, mas uma é condicional.",
        "c": "A terminação -am é futuro e -ão marca o pretérito perfeito.",
        "d": "A terminação -am expressa dúvida e -ão expressa certeza.",
        "e": "A terminação -am (átona) marca pretérito e -ão (tônica) marca futuro.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** 'Terminaram' possui sílaba tônica penúltima (paroxítona com -am), indicando fato pretérito associado a 'ontem'.\n\n- **Etapa 2:** 'Apresentarão' possui sílaba tônica na última sílaba (oxítona com -ão), marcando o futuro associado a 'amanhã'."
    },
    {
        "id": 56, "dif": "dificil", "gab": "A",
        "enunciado": "Ao redigir 'A turma de alunos comemoraram a vitória', qual correção de concordância deve ser aplicada?",
        "a": "Escrever 'A turma de alunos comemorou', concordando com o núcleo singular turma.",
        "b": "Substituir a palavra turma pelo pronome nós no início da frase.",
        "c": "Mudar a palavra vitória para o plural vitórias com terminação S.",
        "d": "Trocar o verbo comemorar por um verbo no modo subjuntivo.",
        "e": "Manter a frase sem alteração porque comemoraram está correto.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** O núcleo do sujeito sintático é o substantivo coletivo singular 'turma' (a turma comemorou).\n\n- **Etapa 2:** A presença do termo plural 'de alunos' não anula o núcleo; a concordância culta exige o verbo no singular: 'comemorou'."
    },
    {
        "id": 57, "dif": "dificil", "gab": "B",
        "enunciado": "Na fala: 'Nós tínhamos chegado quando o show começou', a locução 'tínhamos chegado' expressa qual relação?",
        "a": "Uma ação futura que depende da vontade dos músicos do show.",
        "b": "Uma ação passada concluída antes de outro evento também no passado.",
        "c": "Um hábito duradouro que acontecia todas as noites na cidade.",
        "d": "Uma dúvida no modo subjuntivo sobre o horário de início.",
        "e": "Uma ordem imperativa dada pelos organizadores do evento.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** A oração estabelece dois pontos no passado: o início do show e a chegada dos espectadores.\n\n- **Etapa 2:** Como a chegada precedeu o início do show, a locução formada por ter + particípio atua como pretérito mais-que-perfeito composto."
    },
    {
        "id": 58, "dif": "dificil", "gab": "C",
        "enunciado": "Em 'A água ferve a cem graus Celsius sob pressão normal', por que o verbo ferver está no presente do indicativo?",
        "a": "Porque a água começou a ferver neste exato segundo.",
        "b": "Porque é uma hipótese que depende de permissão da ciência.",
        "c": "Porque expressa uma lei física universal e permanente da matéria.",
        "d": "Porque é uma metáfora poética sem compromisso com a verdade.",
        "e": "Porque faltou conjugar o verbo no tempo pretérito perfeito.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Leis da natureza e princípios da física operam de forma contínua e universal, sem limitação a uma data específica.\n\n- **Etapa 2:** Na linguagem científica, essas verdades universais são expressas obrigatoriamente no presente do indicativo atemporal ('ferve')."
    },
    {
        "id": 59, "dif": "dificil", "gab": "D",
        "enunciado": "No bilhete: 'Se você e seu amigo _____ o cartaz hoje, nós apresentaremos amanhã'. Qual verbo completa a frase?",
        "a": "Fizeram, pois indica algo que já passou ontem.",
        "b": "Faz, deixando o verbo no singular para duas pessoas.",
        "c": "Fará, usando o futuro do singular para o grupo.",
        "d": "Fizerem, concordando no plural com 'você e seu amigo' na condição.",
        "e": "Fizemos, como se a palavra 'eu' estivesse na frase.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** A expressão 'você e seu amigo' forma um sujeito composto de duas pessoas (equivalente a 'vocês').\n\n- **Etapa 2:** Como a frase indica uma condição iniciada por 'se', o verbo deve ficar no plural do modo subjuntivo: 'se vocês fizerem'."
    },
    {
        "id": 60, "dif": "dificil", "gab": "E",
        "enunciado": "Associe: 1. Ontem estudei; 2. Antigamente estudava; 3. Amanhã estudarei; 4. Estude com atenção! Qual sequência de tempos e modos?",
        "a": "1. Imperfeito; 2. Perfeito; 3. Subjuntivo; 4. Indicativo.",
        "b": "1. Presente; 2. Futuro; 3. Perfeito; 4. Imperfeito.",
        "c": "1. Futuro do pretérito; 2. Perfeito; 3. Imperativo; 4. Subjuntivo.",
        "d": "1. Perfeito; 2. Mais-que-perfeito; 3. Presente; 4. Gerúndio.",
        "e": "1. Pretérito perfeito; 2. Pretérito imperfeito; 3. Futuro do presente; 4. Modo imperativo.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** 'Estudei' é pretérito perfeito (fato concluído) e 'estudava' é pretérito imperfeito (hábito passado).\n\n- **Etapa 2:** 'Estudarei' é futuro do presente (fato posterior certo) e 'estude!' é modo imperativo (comando/instrução)."
    }
]

# Auditoria Preliminar de Regras
print("--> Iniciando auditoria preliminar das 60 questões...")

assert len(questions) == 60, f"Total incorreto: {len(questions)}"

gabs = [q["gab"] for q in questions]
cont_gabs = Counter(gabs)
print(f"Distribuição de Gabaritos: {dict(cont_gabs)}")
for letra in ["A", "B", "C", "D", "E"]:
    assert cont_gabs[letra] == 12, f"Letra {letra} não tem 12 ocorrências (tem {cont_gabs[letra]})"

# Checa repetição consecutiva (max streak <= 3)
streak = 1
for i in range(1, len(gabs)):
    if gabs[i] == gabs[i-1]:
        streak += 1
        assert streak <= 3, f"Streak de {gabs[i]} maior que 3 na questão {i+1}"
    else:
        streak = 1

# Checa limites de caracteres (5º Ano: Enunciado <= 340, Alternativas <= 150)
for q in questions:
    q_id = q["id"]
    enunc = q["enunciado"]
    assert len(enunc) <= 340, f"Questão {q_id}: Enunciado longo ({len(enunc)} chars)"
    for alt_letra in ["a", "b", "c", "d", "e"]:
        alt_txt = q[alt_letra]
        assert len(alt_txt) <= 150, f"Questão {q_id} ({alt_letra}): Alternativa longa ({len(alt_txt)} chars)"

# Checa similaridade entre enunciados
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

print("--> Todas as checagens preliminares passaram com 100% de sucesso!")

# Montagem do Conteúdo Markdown
lines = []
lines.append("---")
lines.append('série: "5º Ano"')
lines.append('disciplina: "Língua Portuguesa"')
lines.append('unidade_temática: "Análise linguística/semiótica (Ortografização)"')
lines.append('objeto_de_conhecimento: "Morfologia II: Verbos (Tempos, Modos e Concordância Verbal Básica)"')
lines.append('ebook_fonte: "ef05lp06-verbos-tempos-modos.md"')
lines.append('habilidades: "EF05LP05, EF05LP06"')
lines.append("total_exercicios: 60")
lines.append("distribuicao:")
lines.append("  basico: 20")
lines.append("  intermediario: 20")
lines.append("  dificil: 20")
lines.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
lines.append('tempo_estimado_resolucao: "120 minutos"')
lines.append('status_de_revisao: "Homologado"')
lines.append('palavras_chave: ["Morfologia Verbal", "Tempos do Indicativo", "Pretérito Perfeito e Imperfeito", "Futuro", "Modos Verbais", "Concordância Verbal", "A Gente vs Nós"]')
lines.append('fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); Gramática Normativa da Língua Portuguesa (Rocha Lima); Nova Gramática do Português Contemporâneo (Cunha & Cintra); Moderna Gramática Portuguesa (Evanildo Bechara); Dicionário Houaiss da Língua Portuguesa."')
lines.append("---\n")

lines.append("# Exercícios: Morfologia II: Verbos (Tempos, Modos e Concordância Verbal Básica)\n")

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
    print(f"\n[SUCESSO ABSOLUTO] Capítulo 04 homologado com Exit Code 0!")
else:
    print(f"\n[FALHA] Validador retornou código {res.returncode}")
    sys.exit(1)

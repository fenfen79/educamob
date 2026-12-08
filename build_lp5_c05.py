# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação Automática - Língua Portuguesa (5º Ano)
Capítulo 05: Morfologia III: Pronomes Pessoais, Possessivos, Demonstrativos e Advérbios
60 Questões no Padrão-Ouro (20 Básicas, 20 Intermediárias, 20 Difíceis)
"""

import os, sys, subprocess, re, difflib
from collections import Counter

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
VALIDATOR = os.path.join(BASE_DIR, "validador_educamob.py")
DEST_DIR = os.path.join(BASE_DIR, r"content\fundamental-1\5-ano\lingua-portuguesa\cap-05-pronomes-adverbios-interjeicoes\ebooks")
DEST_FILE = os.path.join(DEST_DIR, "ef05lp07-ef05lp08-pronomes-adverbios-exercicios.md")
TEMP_FILE = os.path.join(BASE_DIR, "temp_draft.md")

OBJETO_SLUG = "morfologia-pronomes-adverbios-coesao-referencial"
HAB = "EF05LP07"

questions = [
    # ==========================================
    # NÍVEL BÁSICO (q01 - q20)
    # ==========================================
    {
        "id": 1, "dif": "basico", "gab": "A",
        "enunciado": "A classe de palavras variável que acompanha ou substitui o substantivo para indicar as pessoas do discurso é o:",
        "a": "Pronome.",
        "b": "Artigo definido.",
        "c": "Verbo no infinitivo.",
        "d": "Ponto de exclamação.",
        "e": "Substantivo próprio.",
        "res": "Alternativa (A). O pronome relaciona-se diretamente com o substantivo, substituindo-o ou determinando-o com base nas pessoas do discurso."
    },
    {
        "id": 2, "dif": "basico", "gab": "B",
        "enunciado": "Em 'A médica examinou o paciente e ela explicou o tratamento', a palavra destacada 'ela' classifica-se como:",
        "a": "Pronome adjetivo possessivo.",
        "b": "Pronome substantivo pessoal.",
        "c": "Advérbio de modo.",
        "d": "Locução adverbial de tempo.",
        "e": "Numeral multiplicativo.",
        "res": "Alternativa (B). O pronome 'ela' substitui integralmente o substantivo 'médica', atuando como pronome substantivo."
    },
    {
        "id": 3, "dif": "basico", "gab": "C",
        "enunciado": "Na teoria gramatical, a 1ª pessoa do discurso representa o participante da comunicação que corresponde ao:",
        "a": "Assunto sobre o qual se conversa.",
        "b": "Receptor com quem se dialoga.",
        "c": "Emissor ou locutor que fala a mensagem.",
        "d": "Lugar distante onde o fato ocorreu.",
        "e": "Tempo verbal em que a ação termina.",
        "res": "Alternativa (C). A primeira pessoa gramatical (eu, nós) identifica quem emite a mensagem, ou seja, o locutor da fala."
    },
    {
        "id": 4, "dif": "basico", "gab": "D",
        "enunciado": "Qual dos seguintes termos representa a 2ª pessoa do discurso, identificando com quem estamos conversando?",
        "a": "Eles.",
        "b": "Aquele.",
        "c": "Nós.",
        "d": "Tu.",
        "e": "Ela.",
        "res": "Alternativa (D). A segunda pessoa gramatical (tu, vós, você) representa o interlocutor, isto é, aquele com quem se fala."
    },
    {
        "id": 5, "dif": "basico", "gab": "E",
        "enunciado": "Identifique a opção que reúne pronomes pessoais que apontam para a 3ª pessoa do discurso (de quem se fala):",
        "a": "Eu e nós.",
        "b": "Tu e vós.",
        "c": "Comigo e conosco.",
        "d": "Meu e teu.",
        "e": "Ele e elas.",
        "res": "Alternativa (E). Os pronomes 'ele' e 'elas' indicam a terceira pessoa gramatical, que representa o assunto ou de quem se fala."
    },
    {
        "id": 6, "dif": "basico", "gab": "A",
        "enunciado": "Os pronomes pessoais do caso reto têm como função sintática primordial na oração desempenhar o papel de:",
        "a": "Sujeito da oração.",
        "b": "Complemento de tempo.",
        "c": "Adjunto adverbial de modo.",
        "d": "Palavra de tempo passado.",
        "e": "Conectivo de ligação.",
        "res": "Alternativa (A). Os pronomes pessoais do caso reto (eu, tu, ele, nós, vós, eles) exercem fundamentalmente a função de sujeito."
    },
    {
        "id": 7, "dif": "basico", "gab": "B",
        "enunciado": "Os pronomes pessoais oblíquos (como me, te, o, a, nos, lhes) desempenham na oração a função de:",
        "a": "Núcleo do sujeito da frase.",
        "b": "Complemento verbal ou nominal.",
        "c": "Advérbio de negação.",
        "d": "Verbo auxiliar de tempo.",
        "e": "Sinal gráfico de pontuação.",
        "res": "Alternativa (B). Os pronomes oblíquos atuam na sintaxe da língua como complementos verbais (objetos diretos e indiretos)."
    },
    {
        "id": 8, "dif": "basico", "gab": "C",
        "enunciado": "Assinale a alternativa que apresenta exclusivamente pronomes pessoais oblíquos átonos na norma culta:",
        "a": "Eu, tu e ele.",
        "b": "Meu, seu e nosso.",
        "c": "Me, te e nos.",
        "d": "Este, esse e aquele.",
        "e": "Ontem, hoje e amanhã.",
        "res": "Alternativa (C). As formas 'me', 'te' e 'nos' são pronomes pessoais oblíquos átonos, pronunciados sem preposição."
    },
    {
        "id": 9, "dif": "basico", "gab": "D",
        "enunciado": "A classe dos pronomes possessivos tem como objetivo principal na estrutura do texto indicar uma relação de:",
        "a": "Causa física e efeito biológico.",
        "b": "Ação futura no tempo verbal.",
        "c": "Circunstância de lugar distante.",
        "d": "Posse ou vínculo com uma pessoa do discurso.",
        "e": "Dúvida sobre o fato enunciado.",
        "res": "Alternativa (D). Os pronomes possessivos indicam que determinado ser ou objeto pertence a uma das pessoas gramaticais."
    },
    {
        "id": 10, "dif": "basico", "gab": "E",
        "enunciado": "Na oração 'Nós arrumamos a nossa sala de aula', a palavra 'nossa' classifica-se gramaticalmente como:",
        "a": "Advérbio de modo invariável.",
        "b": "Pronome pessoal oblíquo tônico.",
        "c": "Pronome demonstrativo espacial.",
        "d": "Artigo indefinido coletivo.",
        "e": "Pronome possessivo de 1ª pessoa do plural.",
        "res": "Alternativa (E). A palavra 'nossa' é um pronome possessivo feminino singular referente à 1ª pessoa do plural (nós)."
    },
    {
        "id": 11, "dif": "basico", "gab": "A",
        "enunciado": "Os pronomes demonstrativos exercem a função comunicativa de situar seres e objetos em relação ao:",
        "a": "Espaço, ao tempo e ao próprio texto.",
        "b": "Modo de conjugar verbos irregulares.",
        "c": "Gênero e grau dos adjetivos.",
        "d": "Número de sílabas poéticas.",
        "e": "Dicionário de rimas sonoras.",
        "res": "Alternativa (A). Os pronomes demonstrativos situam elementos em três dimensões basilares: espaço físico, tempo e coesão textual."
    },
    {
        "id": 12, "dif": "basico", "gab": "B",
        "enunciado": "Quando um objeto está fisicamente próximo da pessoa que fala (emissor), qual pronome demonstrativo deve ser usado?",
        "a": "Aquele relógio antigo.",
        "b": "Este caderno aqui na minha mão.",
        "c": "Esse sapato no seu pé.",
        "d": "Aquela casa distante.",
        "e": "Isso que você guarda aí.",
        "res": "Alternativa (B). O pronome 'este' (ou esta, isto) refere-se ao que está próximo de quem fala (1ª pessoa do discurso)."
    },
    {
        "id": 13, "dif": "basico", "gab": "C",
        "enunciado": "Ao apontar para uma caneta que está na mão do seu amigo que escuta a conversa, o falante deve dizer:",
        "a": "Esta caneta aqui comigo.",
        "b": "Aquela caneta no horizonte.",
        "c": "Essa caneta na sua mão.",
        "d": "Isto que levo no bolso.",
        "e": "Aquilo que comprei ontem.",
        "res": "Alternativa (C). O demonstrativo 'esse' (ou essa, isso) indica aquilo que está próximo do interlocutor / ouvinte (2ª pessoa)."
    },
    {
        "id": 14, "dif": "basico", "gab": "D",
        "enunciado": "Se um elemento visual encontra-se afastado tanto do emissor quanto do interlocutor no horizonte, emprega-se a expressão:",
        "a": "Este carro na garagem.",
        "b": "Essa mochila ao seu lado.",
        "c": "Isto que seguro agora.",
        "d": "Aquele pássaro na árvore distante.",
        "e": "Esta régua que uso aqui.",
        "res": "Alternativa (D). Os demonstrativos 'aquele', 'aquela' e 'aquilo' localizam elementos distantes de ambos os interlocutores."
    },
    {
        "id": 15, "dif": "basico", "gab": "E",
        "enunciado": "Como se chama a classe gramatical invariável responsável por atribuir circunstâncias de tempo, lugar ou modo a verbos e adjetivos?",
        "a": "Substantivo comum.",
        "b": "Artigo definido.",
        "c": "Pronome reto.",
        "d": "Adjetivo pátrio.",
        "e": "Advérbio.",
        "res": "Alternativa (E). O advérbio é invariável e exprime circunstâncias (tempo, lugar, modo etc.) ligadas a verbo, adjetivo ou advérbio."
    },
    {
        "id": 16, "dif": "basico", "gab": "A",
        "enunciado": "Na frase 'Ontem os estudantes participaram da gincana escolar', a palavra 'ontem' expressa circunstância de:",
        "a": "Tempo.",
        "b": "Lugar.",
        "c": "Modo.",
        "d": "Intensidade.",
        "e": "Negação.",
        "res": "Alternativa (A). 'Ontem' situa a ação verbal em um momento determinado do passado, funcionando como advérbio de tempo."
    },
    {
        "id": 17, "dif": "basico", "gab": "B",
        "enunciado": "Em 'As crianças brincavam alegremente no parque', o termo 'alegremente' acrescenta ao verbo a circunstância de:",
        "a": "Tempo cronológico.",
        "b": "Modo da ação.",
        "c": "Dúvida do evento.",
        "d": "Afirmação categórica.",
        "e": "Negação absoluta.",
        "res": "Alternativa (B). O sufixo '-mente' formou o advérbio 'alegremente', que descreve a maneira ou modo como as crianças brincavam."
    },
    {
        "id": 18, "dif": "basico", "gab": "C",
        "enunciado": "Qual das palavras destacadas abaixo funciona como um advérbio de lugar na oração?",
        "a": "Eles chegaram 'cedo'.",
        "b": "A aluna leu 'bastante'.",
        "c": "Os livros ficaram 'aqui'.",
        "d": "Nós 'não' saímos hoje.",
        "e": "Ele falou 'calmamente'.",
        "res": "Alternativa (C). O vocábulo 'aqui' indica a posição espacial onde os livros ficaram, caracterizando-se como advérbio de lugar."
    },
    {
        "id": 19, "dif": "basico", "gab": "D",
        "enunciado": "A expressão formada por duas ou mais palavras que exerce em conjunto o papel de advérbio recebe o nome de:",
        "a": "Verbo transitivo direto.",
        "b": "Pronome adjetivo composto.",
        "c": "Substantivo sobrecomum.",
        "d": "Locução adverbial.",
        "e": "Adjetivo explicativo.",
        "res": "Alternativa (D). A reunião de palavras com função adverbial unitária (ex: às pressas, com certeza) denomina-se locução adverbial."
    },
    {
        "id": 20, "dif": "basico", "gab": "E",
        "enunciado": "Em 'Aquele desafio matemático era muito difícil', a palavra 'muito' atua como advérbio modificando um:",
        "a": "Substantivo próprio.",
        "b": "Verbo no pretérito.",
        "c": "Pronome possessivo.",
        "d": "Artigo indefinido.",
        "e": "Adjetivo qualificativo.",
        "res": "Alternativa (E). O advérbio de intensidade 'muito' está intensificando o adjetivo 'difícil', demonstrando sua capacidade modificadora."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 - q40)
    # ==========================================
    {
        "id": 21, "dif": "intermediario", "gab": "A",
        "enunciado": "Na fala coloquial ouve-se 'Eu vi ele na feira'. Qual é a forma recomendada pela norma culta para essa oração?",
        "a": "'Eu o vi na feira', com pronome oblíquo como complemento do verbo.",
        "b": "'Eu vi nós na feira', aplicando pronome de primeira pessoa.",
        "c": "'Eu vi eles na feira', mantendo pronome reto no singular.",
        "d": "'Eu lhe vi na feira', com pronome inadequado para o verbo ver.",
        "e": "'Eu vi si na feira', usando o pronome reflexivo tônico.",
        "res": "Alternativa (A). Pronomes retos não exercem papel de complemento do verbo no padrão culto; usa-se o oblíquo correspondente: 'eu o vi'."
    },
    {
        "id": 22, "dif": "intermediario", "gab": "B",
        "enunciado": "Ao unir o verbo no infinitivo 'encontrar' com o pronome oblíquo 'a', como fica a escrita correta dessa união?",
        "a": "A forma torna-se 'encontrara' sem hífen.",
        "b": "A consoante final cai e o pronome vira 'encontrá-la'.",
        "c": "O verbo transforma-se na forma 'encontrarna'.",
        "d": "Mantém-se a consoante ficando 'encontrar-a'.",
        "e": "Adiciona-se a letra D gerando 'encontrárda'.",
        "res": "Alternativa (B). Verbos terminados em -r, -s ou -z perdem a consoante final diante de o/a, assumindo as formas -lo, -la: 'encontrá-la'."
    },
    {
        "id": 23, "dif": "intermediario", "gab": "C",
        "enunciado": "Em 'Os vizinhos viram o cachorro e chamaram os donos', a união do verbo 'viram' com o pronome 'o' resulta em:",
        "a": "Viram-lo com consoante lateral L.",
        "b": "Vira-o com corte da letra nasal M.",
        "c": "Viram-no com acréscimo da consoante nasal N.",
        "d": "Viram-lhe com troca de pronome de objeto.",
        "e": "Virão-lo com flexão de tempo no futuro.",
        "res": "Alternativa (C). Diante de terminações verbais nasais (-m, -ão, -õe), os pronomes o/a assumem a variante nasal: 'viram-no'."
    },
    {
        "id": 24, "dif": "intermediario", "gab": "D",
        "enunciado": "Observe: 'Entreguei o livro ao professor'. Substituindo o termo 'ao professor' por um pronome oblíquo, obtém-se:",
        "a": "Entreguei-o o livro ontem.",
        "b": "Entreguei-a o livro à tarde.",
        "c": "Entreguei-no o livro cedo.",
        "d": "Entreguei-lhe o livro com respeito.",
        "e": "Entreguei-los o livro na escola.",
        "res": "Alternativa (D). O termo 'ao professor' é complemento acompanhado da preposição 'a'; o pronome oblíquo correspondente é 'lhe'."
    },
    {
        "id": 25, "dif": "intermediario", "gab": "E",
        "enunciado": "Considere: 'A professora trouxe este gibi para _____ ler durante o intervalo'. Qual forma preenche a lacuna?",
        "a": "Mim, porque vem depois da preposição para.",
        "b": "Consigo, indicando reflexão do sujeito.",
        "c": "Ti, estabelecendo concordância de segunda pessoa.",
        "d": "Nosso, atuando como pronome adjetivo de posse.",
        "e": "Eu, porque o pronome exercerá o papel de sujeito de ler.",
        "res": "Alternativa (E). Antes de verbo no infinitivo usa-se o pronome reto 'eu', que atua como sujeito da ação: 'para eu ler'."
    },
    {
        "id": 26, "dif": "intermediario", "gab": "A",
        "enunciado": "Na sentença 'A encomenda dos livros da biblioteca foi entregue para _____', o preenchimento culto correto da lacuna é:",
        "a": "Mim, pois o termo atua como complemento preposicionado final.",
        "b": "Eu, porque a preposição para sempre exige pronome reto.",
        "c": "Se, com função de pronome recíproco oblíquo.",
        "d": "Tu, concordando diretamente com o sujeito da oração.",
        "e": "Nós outros, com valor arcaico de primeira pessoa.",
        "res": "Alternativa (A). Em posição de complemento terminal sem verbo no infinitivo posterior, emprega-se o pronome oblíquo tônico 'mim'."
    },
    {
        "id": 27, "dif": "intermediario", "gab": "B",
        "enunciado": "Em 'O diretor chamou o professor em sua sala', há duplo sentido. Para deixar claro que a sala era do professor, escreve-se:",
        "a": "O diretor chamou o professor em minha sala.",
        "b": "O diretor chamou o professor na sala deste.",
        "c": "O diretor chamou o professor em vossa sala.",
        "d": "O diretor chamou o professor na sala nossa.",
        "e": "O diretor chamou o professor em certa sala.",
        "res": "Alternativa (B). Para eliminar a ambiguidade do possessivo 'sua', usa-se 'sala deste' (referindo-se ao último citado, o professor)."
    },
    {
        "id": 28, "dif": "intermediario", "gab": "C",
        "enunciado": "Para referir-se ao ano que está em curso no momento atual da comunicação, o pronome demonstrativo correto é:",
        "a": "Aquele ano letivo.",
        "b": "Esse ano presente.",
        "c": "Este ano letivo.",
        "d": "Aquilo de ano.",
        "e": "Cujo ano letivo.",
        "res": "Alternativa (C). Na dimensão temporal, 'este' (esta, isto) marca o tempo presente ou atual em relação ao ato da fala."
    },
    {
        "id": 29, "dif": "intermediario", "gab": "D",
        "enunciado": "Ao comentar sobre o fim de semana que acabou de passar há poucos dias, o falante deve utilizar a construção demonstrativa:",
        "a": "Aquele fim de semana remoto de dez anos atrás.",
        "b": "Isto que aconteceu agora mesmo.",
        "c": "Este fim de semana que estamos vivendo hoje.",
        "d": "Esse fim de semana que passou recentemente.",
        "e": "Aquela semana esquecida no tempo passado.",
        "res": "Alternativa (D). O pronome demonstrativo 'esse' (ou essa) é empregado para indicar um passado recente ou futuro próximo."
    },
    {
        "id": 30, "dif": "intermediario", "gab": "E",
        "enunciado": "No relato de acontecimentos de um passado remoto, como o século XIX, a forma demonstrativa recomendada pela gramática é:",
        "a": "Este século em que nós habitamos.",
        "b": "Esse século de onde viemos ontem.",
        "c": "Isto que ocorreu no século passado.",
        "d": "Esta época recente da nossa vida.",
        "e": "Aquele século marcado por transformações.",
        "res": "Alternativa (E). Os demonstrativos 'aquele', 'aquela' e 'aquilo' são usados para situar fatos em um tempo passado distante."
    },
    {
        "id": 31, "dif": "intermediario", "gab": "A",
        "enunciado": "Em 'A reciclagem do lixo é urgente. Essa atitude protege o meio ambiente', a palavra 'essa' exerce função textual:",
        "a": "Retomada de uma ideia que já foi dita antes para não repetir palavras.",
        "b": "Apresentação adiantada de uma ideia que só aparecerá no final.",
        "c": "Temporal futura, adiando a conclusão da oração.",
        "d": "Explicativa de modo, atuando como advérbio.",
        "e": "Espacial de primeira pessoa, apontando para o emissor.",
        "res": "Alternativa (A). O pronome 'essa' serve para retomar no texto o conceito já citado de 'reciclagem do lixo'."
    },
    {
        "id": 32, "dif": "intermediario", "gab": "B",
        "enunciado": "Na passagem 'O nosso objetivo principal será este: plantar cinquenta mudas', o termo 'este' exerce função textual de:",
        "a": "Retomada de um nome que ficou lá no começo da história.",
        "b": "Anúncio de uma informação que vai ser explicada logo a seguir.",
        "c": "Advérbio de negação do objetivo da turma.",
        "d": "Pronome possessivo de segunda pessoa.",
        "e": "Locução adverbial modal de dúvida.",
        "res": "Alternativa (B). O pronome 'este' serve para anunciar adiante a revelação do objetivo ('plantar cinquenta mudas')."
    },
    {
        "id": 33, "dif": "intermediario", "gab": "C",
        "enunciado": "Ao distribuir dois termos citados: 'Lucas e Sofia estudaram; _____ fez Biologia e _____ Medicina'. Quais completam, na ordem?",
        "a": "Esse e este.",
        "b": "Aquele e isso.",
        "c": "Esta e aquele.",
        "d": "Isto e aquilo.",
        "e": "Esses e estas.",
        "res": "Alternativa (C). Na coesão distributiva, 'esta' retoma o termo mais próximo (Sofia) e 'aquele' retoma o termo mais distante (Lucas)."
    },
    {
        "id": 34, "dif": "intermediario", "gab": "D",
        "enunciado": "Na sentença 'A professora falava bastante calmamente com os alunos', a palavra 'bastante' atua sintaticamente como:",
        "a": "Adjetivo caracterizador de alunos.",
        "b": "Pronome indefinido substantivo.",
        "c": "Substantivo comum com valor abstrato.",
        "d": "Advérbio de intensidade modificando outro advérbio.",
        "e": "Locução prepositiva de tempo.",
        "res": "Alternativa (D). A palavra 'bastante' está intensificando o sentido do advérbio de modo 'calmamente', atuando como advérbio."
    },
    {
        "id": 35, "dif": "intermediario", "gab": "E",
        "enunciado": "Em 'Eles acordaram muito cedo para a excursão', o termo 'muito' está modificando diretamente o sentido de:",
        "a": "Eles (pronome reto sujeito).",
        "b": "Acordaram (forma verbal no pretérito).",
        "c": "Para (preposição simples).",
        "d": "Excursão (substantivo feminino).",
        "e": "Cedo (advérbio de tempo).",
        "res": "Alternativa (E). O advérbio 'muito' intensifica o advérbio 'cedo', que exprime a circunstância temporal do evento."
    },
    {
        "id": 36, "dif": "intermediario", "gab": "A",
        "enunciado": "Analise a frase: 'Após a caminhada, a atleta sentia-se _____ cansada'. De acordo com a norma culta, deve-se escrever:",
        "a": "Meio, pois funciona como advérbio de intensidade invariável.",
        "b": "Meia, porque concorda com o substantivo atleta.",
        "c": "Meias, flexionando no plural com o adjetivo cansada.",
        "d": "Meios, concordando com o gênero masculino do verbo.",
        "e": "Meiamente, sufixando a palavra com valor temporal.",
        "res": "Alternativa (A). Com valor de 'um pouco', 'meio' é advérbio de intensidade e permanece invariável: 'meio cansada'."
    },
    {
        "id": 37, "dif": "intermediario", "gab": "B",
        "enunciado": "Identifique a frase em que o termo 'meia' foi empregado corretamente como numeral fracionário variável:",
        "a": "A aluna ficou meia chateada com a nota baixa.",
        "b": "Lucas comeu meia maçã antes do treino de natação.",
        "c": "As janelas ficaram meias abertas durante a chuva.",
        "d": "A cozinheira estava meia apressada no almoço.",
        "e": "Elas pareciam meias preocupadas com a prova.",
        "res": "Alternativa (B). Como numeral que indica a metade de uma unidade inteira, 'meia' concorda com o substantivo feminino 'maçã'."
    },
    {
        "id": 38, "dif": "intermediario", "gab": "C",
        "enunciado": "Sobre o vocábulo 'menos' na Língua Portuguesa, qual afirmativa representa o padrão culto oficial da gramática?",
        "a": "Flexiona-se no feminino diante de substantivos femininos plurais.",
        "b": "Pode ser usado como 'menas' quando concordar com mulheres.",
        "c": "É uma palavra invariável, não admitindo a forma 'menas'.",
        "d": "Muda para o plural 'menoses' ao qualificar muitas coisas.",
        "e": "Transforma-se em adjetivo variável se vier antes de verbo.",
        "res": "Alternativa (C). A palavra 'menos' é estritamente invariável; a forma 'menas' inexiste no padrão culto da língua."
    },
    {
        "id": 39, "dif": "intermediario", "gab": "D",
        "enunciado": "Assinale a opção em que todas as locuções adverbiais estão grafadas de forma correta e separada na norma culta:",
        "a": "Derrepente e comcerteza.",
        "b": "Asvezes e porsorte.",
        "c": "Semduvida e empouco.",
        "d": "De repente e com certeza.",
        "e": "Passoapasso e àtoento.",
        "res": "Alternativa (D). Locuções adverbiais são formadas por termos autônomos separados por espaço: 'de repente' e 'com certeza'."
    },
    {
        "id": 40, "dif": "intermediario", "gab": "E",
        "enunciado": "Em 'Talvez a equipe consiga finalizar o experimento antes da chuva', a palavra destacada 'talvez' indica circunstância de:",
        "a": "Certeza absoluta.",
        "b": "Negação categórica.",
        "c": "Tempo passado.",
        "d": "Lugar específico.",
        "e": "Dúvida.",
        "res": "Alternativa (E). O termo 'talvez' expressa incerteza, possibilidade ou hipótese, classificando-se como advérbio de dúvida."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 - q60)
    # ==========================================
    {
        "id": 41, "dif": "dificil", "gab": "A",
        "enunciado": "Reescreva com coesão: 'Marina encontrou Pedro. Marina entregou a pasta a Pedro'. Qual alternativa elimina repetições?",
        "a": "'Marina encontrou Pedro e entregou-lhe a pasta', aplicando o pronome oblíquo 'lhe'.",
        "b": "'Marina encontrou Pedro e entregou ela a pasta a ele', repetindo pronomes retos.",
        "c": "'Marina encontrou Pedro e entregou a pasta para ele mesmo', mantendo prolixidade.",
        "d": "'Marina encontrou Pedro e entregou-o a pasta ontem', usando dois complementos repetidos.",
        "e": "'Marina encontrou Pedro e entregou a ele a pasta dele', gerando confusão de sentido.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** A repetição do sujeito 'Marina' é sanada ao não repetir o nome na segunda parte da frase.\n\n- **Etapa 2:** O complemento indireto 'a Pedro' é perfeitamente substituído pelo pronome oblíquo átono 'lhe' ('entregou-lhe')."
    },
    {
        "id": 42, "dif": "dificil", "gab": "B",
        "enunciado": "Observe os verbos: 'fazer o cartaz' e 'leram o bilhete'. Substituindo os substantivos por pronomes, obtém-se corretamente:",
        "a": "Fazer-o e leram-lo com preservação das letras finais.",
        "b": "Fazê-lo e leram-no, adaptando a escrita do pronome após o verbo.",
        "c": "Fazer-lhe e leram-lhe, usando pronomes indiretos em ambos.",
        "d": "Fazê-no e leram-lo, invertendo as regras fonéticas da terminação.",
        "e": "Fazê-la e leram-na, alterando o gênero gramatical dos termos.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** 'Fazer' termina em -r, perdendo a terminação e recebendo a forma adaptada -lo com acento circunflexo ('fazê-lo').\n\n- **Etapa 2:** 'Leram' apresenta terminação nasal em -m, exigindo a variante nasal do pronome oblíquo ('leram-no')."
    },
    {
        "id": 43, "dif": "dificil", "gab": "C",
        "enunciado": "Considere: 1. 'Não há segredos entre você e _____'; 2. 'Dê espaço para _____ organizar os materiais'. Quais pronomes usar?",
        "a": "1. Eu; 2. Mim.",
        "b": "1. Mim; 2. Mim.",
        "c": "1. Mim; 2. Eu.",
        "d": "1. Eu; 2. Eu.",
        "e": "1. Si; 2. Consigo.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Na frase 1, após a preposição 'entre', emprega-se o pronome oblíquo tônico 'mim' como complemento preposicionado.\n\n- **Etapa 2:** Na frase 2, o pronome atua como sujeito do verbo no infinitivo 'organizar', exigindo obrigatoriamente o pronome reto 'eu'."
    },
    {
        "id": 44, "dif": "dificil", "gab": "D",
        "enunciado": "No texto: 'A coordenadora conversou com a professora sobre seu projeto'. Para apontar com clareza o projeto da professora:",
        "a": "A coordenadora conversou com a professora sobre o projeto dela mesma coordenadora.",
        "b": "A coordenadora conversou com a professora sobre nosso projeto comum de ciências.",
        "c": "A coordenadora conversou com a professora sobre aquele projeto esquecido.",
        "d": "A coordenadora conversou com a professora sobre o projeto desta educadora.",
        "e": "A coordenadora conversou com a professora sobre um certo projeto qualquer.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O possessivo 'seu' gera ambiguidade entre quem fala, quem ouve ou o sujeito da oração.\n\n- **Etapa 2:** O pronome demonstrativo 'desta' recupera com exatidão o termo mais próximo citado na frase, que é a professora."
    },
    {
        "id": 45, "dif": "dificil", "gab": "E",
        "enunciado": "Em 'Carlos e Bianca são cientistas: _____ pesquisa o clima espacial e _____ estuda fósseis'. Quais demonstrativos usar?",
        "a": "Esse e este.",
        "b": "Aquele e este.",
        "c": "Isto e aquilo.",
        "d": "Esta e essa.",
        "e": "Esta e aquele.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** O primeiro espaço refere-se a Bianca, elemento imediatamente antecedente e mais próximo no texto ('esta').\n\n- **Etapa 2:** O segundo espaço refere-se a Carlos, elemento citado em primeiro lugar e mais distante no texto ('aquele')."
    },
    {
        "id": 46, "dif": "dificil", "gab": "A",
        "enunciado": "Avalie o uso de 'meio/meia': 1. 'As alunas estavam _____ inseguras'; 2. 'Ela comprou _____ melancia'. Qual opção preenche?",
        "a": "1. Meio; 2. Meia.",
        "b": "1. Meia; 2. Meio.",
        "c": "1. Meias; 2. Meia.",
        "d": "1. Meio; 2. Meio.",
        "e": "1. Meias; 2. Meias.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Na frase 1, 'meio' equivale a 'um pouco' e modifica o adjetivo 'inseguras', permanecendo invariável como advérbio.\n\n- **Etapa 2:** Na frase 2, 'meia' é numeral fracionário e deve flexionar em gênero para concordar com o substantivo 'melancia'."
    },
    {
        "id": 47, "dif": "dificil", "gab": "B",
        "enunciado": "No trecho 'Os alunos saíram às pressas da sala e caminharam até a quadra', a expressão 'às pressas' indica:",
        "a": "Tempo cronológico da saída.",
        "b": "Modo como a ação de sair ocorreu.",
        "c": "Lugar em que a turma se reuniu.",
        "d": "Intensidade do barulho escolar.",
        "e": "Dúvida sobre o destino dos alunos.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** A locução adverbial 'às pressas' qualifica o verbo 'saíram', indicando a forma ou maneira precipitada do ato.\n\n- **Etapa 2:** Expressões que respondem à pergunta 'como a ação foi praticada?' classificam-se como locuções de modo."
    },
    {
        "id": 48, "dif": "dificil", "gab": "C",
        "enunciado": "Ao redigir 'Vossa Excelência _____ assinar o documento da reunião', qual conjugação verbal respeita o pronome de tratamento?",
        "a": "Deveis, concordando com a segunda pessoa do plural vós.",
        "b": "Deves, concordando com a segunda pessoa do singular tu.",
        "c": "Deve, concordando gramaticalmente com a terceira pessoa do singular.",
        "d": "Devemos, estabelecendo concordância de primeira pessoa.",
        "e": "Devem, usando obrigatoriamente a terceira pessoa do plural.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** Pronomes de tratamento dirigem-se à 2ª pessoa do discurso (com quem se fala), mas operam sintaxe especial.\n\n- **Etapa 2:** A concordância verbal e pronominal com pronomes de tratamento faz-se invariavelmente na 3ª pessoa gramatical ('deve')."
    },
    {
        "id": 49, "dif": "dificil", "gab": "D",
        "enunciado": "No estudo ambiental: 'Neste ponto da margem o rio está limpo; _____ serra ao longe preserva a mata'. Qual pronome usar?",
        "a": "Essa serra próxima de quem escuta.",
        "b": "Esta serra aqui ao lado do pesquisador.",
        "c": "Isto serra no mapa hidrográfico.",
        "d": "Aquela serra distante dos interlocutores.",
        "e": "Cujo serra localizada no terreno.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** A descrição indica um elemento geográfico situado 'ao longe', afastado tanto do emissor quanto do receptor.\n\n- **Etapa 2:** O pronome demonstrativo espacial para referências longínquas em relação a ambos os falantes é 'aquela'."
    },
    {
        "id": 50, "dif": "dificil", "gab": "E",
        "enunciado": "No relatório científico: 'O reagente foi aquecido gradualmente durante dez minutos'. O termo 'gradualmente' expressa:",
        "a": "Negação do processo químico observado.",
        "b": "Lugar exato onde o tubo estava apoiado.",
        "c": "Dúvida sobre a reação dos elementos.",
        "d": "Intensidade máxima da chama do bico.",
        "e": "Modo com que o procedimento foi realizado.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** O sufixo derivacional '-mente' indica a maneira como o fenômeno de aquecimento se desenvolveu passo a passo.\n\n- **Etapa 2:** Trata-se de um advérbio de modo, essencial na metodologia científica para garantir a reprodutibilidade experimental."
    },
    {
        "id": 51, "dif": "dificil", "gab": "A",
        "enunciado": "Corrija: 'O pai comprou o livro para mim ler e eu vi ele na estante'. Qual reescrita atende integralmente à norma culta?",
        "a": "'O pai comprou o livro para eu ler e eu o vi na estante', corrigindo o uso de 'para eu' e 'o vi'.",
        "b": "'O pai comprou o livro para mim ler e eu vi-o na estante', mantendo mim antes de verbo.",
        "c": "'O pai comprou o livro para eu ler e eu vi ele na estante', conservando pronome reto no fim.",
        "d": "'O pai comprou o livro para si ler e eu lhe vi na estante', aplicando pronomes inadequados.",
        "e": "'O pai comprou o livro para mim lendo e eu o vi na estante', alterando o modo verbal sem motivo.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Antes do verbo 'ler', exige-se o pronome reto 'eu' com função de sujeito da ação de ler.\n\n- **Etapa 2:** Como complemento do verbo 'ver', substitui-se o coloquial 'vi ele' pelo pronome oblíquo átono correto 'o vi' (ou 'vi-o')."
    },
    {
        "id": 52, "dif": "dificil", "gab": "B",
        "enunciado": "Na oração 'A diretora entregou a medalha à aluna vencedora', a troca correta do termo 'à aluna vencedora' pelo pronome correspondente é:",
        "a": "A diretora entregou-a a medalha.",
        "b": "A diretora entregou-lhe a medalha.",
        "c": "A diretora entregou-na a medalha.",
        "d": "A diretora entregou-la a medalha.",
        "e": "A diretora entregou-se a medalha.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** 'A medalha' liga-se direto ao verbo, enquanto 'à aluna vencedora' é um complemento introduzido pela preposição 'a'.\n\n- **Etapa 2:** O pronome oblíquo de 3ª pessoa do singular que desempenha a função de substituir 'a alguém' é 'lhe' ('entregou-lhe')."
    },
    {
        "id": 53, "dif": "dificil", "gab": "C",
        "enunciado": "Na regra do laboratório: 'A primeira norma é _____: use óculos de proteção'. Qual pronome demonstrativo preenche a lacuna?",
        "a": "Essa, retomando o aviso dito antes.",
        "b": "Aquela, apontando para o teto da sala.",
        "c": "Esta, anunciando a regra que vem logo depois dos dois-pontos.",
        "d": "Isso, resumindo um termo do passado.",
        "e": "Aqueloutra, indicando distância remota.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** O pronome localiza-se antes de dois-pontos e tem a função textual de introduzir uma proposição ainda desconhecida.\n\n- **Etapa 2:** A regra de coesão do texto pede o uso de 'esta' (ou este, isto) para anunciar termos que virão adiante no texto."
    },
    {
        "id": 54, "dif": "dificil", "gab": "D",
        "enunciado": "Sobre o pronome 'consigo', assinale a frase que respeita rigorosamente o seu emprego reflexivo na norma culta:",
        "a": "A professora quer conversar consigo sobre a feira de ciências.",
        "b": "Eu levarei estes cadernos consigo para corrigir em casa.",
        "c": "Nós iremos ao cinema consigo no final da tarde.",
        "d": "O pesquisador trouxe todos os relatórios científicos consigo.",
        "e": "Tu deves levar este mapa consigo durante a caminhada.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** O pronome oblíquo 'consigo' é estritamente reflexivo de 3ª pessoa, referindo-se ao próprio sujeito da oração.\n\n- **Etapa 2:** Na frase 'O pesquisador trouxe... consigo', a ação recai sobre o próprio pesquisador (ele trouxe com ele mesmo)."
    },
    {
        "id": 55, "dif": "dificil", "gab": "E",
        "enunciado": "No diálogo 'Guarde o seu lápis, pois eu já guardei o meu', os pronomes destacados 'seu' e 'meu' classificam-se como:",
        "a": "Ambos são pronomes substantivos pessoais retos.",
        "b": "Ambos são advérbios modificadores de verbo.",
        "c": "Pronome substantivo e pronome adjetivo, respectivamente.",
        "d": "Ambos são pronomes demonstrativos de lugar.",
        "e": "Pronome adjetivo possessivo e pronome substantivo possessivo.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** 'Seu' acompanha e determina o substantivo 'lápis', qualificando-se como pronome adjetivo possessivo.\n\n- **Etapa 2:** 'Meu' substitui integralmente a expressão 'meu lápis' para evitar repetição, atuando como pronome substantivo possessivo."
    },
    {
        "id": 56, "dif": "dificil", "gab": "A",
        "enunciado": "Quando trocamos as palavras destacadas em 'vou abrir o presente' e 'vou guardar a mochila' pelos pronomes o e a, escrevemos:",
        "a": "Vou abri-lo e vou guardá-la, tirando a letra R final e usando -lo e -la.",
        "b": "Vou abrir-o e vou guardar-a, mantendo a letra R antes do hífen.",
        "c": "Vou abrir-lo e vou guardar-la, juntando as duas consoantes no meio.",
        "d": "Vou abri-no e vou guardá-na, como se o verbo tivesse som nasal.",
        "e": "Vou abrir-ele e vou guardar-ela, usando pronomes retos depois de hífen.",
        "res": "Alternativa (A).\n\n- **Etapa 1:** Quando o verbo termina com a letra -r ('abrir' e 'guardar'), essa consoante final desaparece antes dos pronomes o e a.\n\n- **Etapa 2:** Para facilitar a pronúncia, os pronomes ganham a letra L, formando 'abri-lo' e 'guardá-la' (com acento agudo no A)."
    },
    {
        "id": 57, "dif": "dificil", "gab": "B",
        "enunciado": "Em 'Sim, nós com certeza venceremos o torneio se treinarmos com afinco', os termos destacados indicam, na ordem:",
        "a": "Negação categórica e dúvida.",
        "b": "Afirmação, afirmação (locução) e modo (locução).",
        "c": "Tempo cronológico e lugar espacial.",
        "d": "Intensidade máxima e concessão.",
        "e": "Dúvida provável e condição.",
        "res": "Alternativa (B).\n\n- **Etapa 1:** 'Sim' é advérbio de afirmação e 'com certeza' é locução adverbial que reforça categoricamente a mesma circunstância.\n\n- **Etapa 2:** 'Com afinco' expressa a maneira ou o modo dedicado com que o treino deve ser praticado (locução adverbial de modo)."
    },
    {
        "id": 58, "dif": "dificil", "gab": "C",
        "enunciado": "Reorganize com coesão: 'Os cientistas foram ao campo. Os cientistas coletaram plantas no campo'. Qual versão é ideal?",
        "a": "'Os cientistas foram ao campo e os cientistas coletaram plantas no campo lá'.",
        "b": "'Os cientistas foram ao campo e eles coletaram plantas no campo citado'.",
        "c": "'Os cientistas foram ao campo e lá coletaram plantas com rigor'.",
        "d": "'Eles foram ao campo e os mesmos coletaram plantas naquele campo'.",
        "e": "'Os cientistas foram ao campo onde os cientistas acharam plantas'.",
        "res": "Alternativa (C).\n\n- **Etapa 1:** O sujeito 'os cientistas' é elidido na segunda parte da frase, evitando repetição cansativa do nome.\n\n- **Etapa 2:** A repetição do adjunto 'ao campo' é perfeitamente substituída pelo advérbio de lugar 'lá'."
    },
    {
        "id": 59, "dif": "dificil", "gab": "D",
        "enunciado": "Na observação 'O metal esfriou muito rapidamente após o banho de gelo', o termo 'muito' exerce a função sintática de:",
        "a": "Pronome indefinido modificador do substantivo metal.",
        "b": "Advérbio de modo indicando o tipo de resfriamento térmico.",
        "c": "Adjetivo descritivo da qualidade física do metal frio.",
        "d": "Advérbio de intensidade que intensifica o advérbio de modo rapidamente.",
        "e": "Locução adverbial de tempo associada ao gelo.",
        "res": "Alternativa (D).\n\n- **Etapa 1:** 'Rapidamente' é um advérbio de modo que caracteriza como o verbo 'esfriou' aconteceu.\n\n- **Etapa 2:** A palavra 'muito' incide diretamente sobre 'rapidamente', intensificando o seu grau circunstancial (advérbio sobre advérbio)."
    },
    {
        "id": 60, "dif": "dificil", "gab": "E",
        "enunciado": "Associe os pares: 1. Eu/nós; 2. O/a/os/as; 3. Este/isto; 4. Ontem/cedo. A sequência correta de conceitos gramaticais é:",
        "a": "1. Terceira pessoa; 2. Pronomes retos; 3. Tempo; 4. Modo.",
        "b": "1. Segunda pessoa; 2. Possessivos; 3. Advérbios; 4. Espaço.",
        "c": "1. Oblíquos; 2. Retos; 3. Demonstrativo distante; 4. Intensidade.",
        "d": "1. Pronomes retos; 2. Oblíquos tônicos; 3. Pronome indefinido; 4. Lugar.",
        "e": "1. 1ª pessoa reta; 2. Oblíquos átonos; 3. Demonstrativo de 1ª pessoa; 4. Advérbios de tempo.",
        "res": "Alternativa (E).\n\n- **Etapa 1:** 'Eu/nós' indicam os emissores do discurso (1ª pessoa reta) e 'o/a/os/as' funcionam como pronomes pessoais oblíquos átonos.\n\n- **Etapa 2:** 'Este/isto' marcam proximidade com o emissor (1ª pessoa) e 'ontem/cedo' expressam circunstâncias temporais (advérbios de tempo)."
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
    assert len(enunc) <= 340, f"Questão {q_id}: Enunciado longo ({len(enunc)} chars): {enunc}"
    for alt_letra in ["a", "b", "c", "d", "e"]:
        alt_txt = q[alt_letra]
        assert len(alt_txt) <= 150, f"Questão {q_id} ({alt_letra}): Alternativa longa ({len(alt_txt)} chars): {alt_txt}"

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

# Checa prefixos (max 6 repetições das 3 primeiras palavras)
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

# Montagem do Conteúdo Markdown
lines = []
lines.append("---")
lines.append('série: "5º Ano"')
lines.append('disciplina: "Língua Portuguesa"')
lines.append('unidade_temática: "Análise linguística/semiótica (Ortografização)"')
lines.append('objeto_de_conhecimento: "Morfologia III: Pronomes Pessoais, Possessivos, Demonstrativos e Advérbios"')
lines.append('ebook_fonte: "ef05lp07-ef05lp08-pronomes-adverbios.md"')
lines.append('habilidades: "EF05LP07, EF05LP08, EF35LP14"')
lines.append("total_exercicios: 60")
lines.append("distribuicao:")
lines.append("  basico: 20")
lines.append("  intermediario: 20")
lines.append("  dificil: 20")
lines.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
lines.append('tempo_estimado_resolucao: "120 minutos"')
lines.append('status_de_revisao: "Homologado"')
lines.append('palavras_chave: ["Morfologia", "Pronomes Pessoais", "Caso Reto e Oblíquo", "Pronomes Possessivos", "Pronomes Demonstrativos", "Advérbios", "Locuções Adverbiais", "Coesão Referencial"]')
lines.append('fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); Gramática Normativa da Língua Portuguesa (Rocha Lima); Nova Gramática do Português Contemporâneo (Cunha & Cintra); Moderna Gramática Portuguesa (Evanildo Bechara); Dicionário Houaiss da Língua Portuguesa."')
lines.append("---\n")

lines.append("# Exercícios: Morfologia III: Pronomes Pessoais, Possessivos, Demonstrativos e Advérbios\n")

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
    print(f"\n[SUCESSO ABSOLUTO] Capítulo 05 homologado com Exit Code 0!")
else:
    print(f"\n[FALHA] Validador retornou código {res.returncode}")
    sys.exit(1)

# -*- coding: utf-8 -*-
with open("build_lp7_c04.py", "r", encoding="utf-8") as f:
    text = f.read()

# Replace forbidden term 'oração reduzida'
text = text.replace("oração reduzida de infinitivo", "estrutura iniciada por verbo no infinitivo")
text = text.replace("oração reduzida", "construção no infinitivo")

# Fix Q06
text = text.replace(
    '"Qual das frases abaixo apresenta um Adjunto Adverbial de intensidade modificando um adjetivo?",',
    '"Em qual exemplo encontramos um advérbio que intensifica o sentido de um adjetivo?",'
)

# Fix Q10
text = text.replace(
    '"Identifique a oração que contém um Adjunto Adverbial de negação:",',
    '"Localize a frase que expressa uma circunstância adverbial de recusa ou negação:",'
)

# Fix Q14
text = text.replace(
    '"Assinale o enunciado que contém um Adjunto Adverbial de tempo:",',
    '"Dentre as opções a seguir, aponte a oração marcada por indicação temporal precisa:",'
)

# Fix Q27
text = text.replace(
    '"Em qual das frases abaixo o termo destacado é uma locução adverbial de meio de transporte?",',
    '"Aponte a alternativa na qual a locução em destaque expressa meio de locomoção utilizado:",'
)

# Fix Q29
text = text.replace(
    '"Qual das seguintes frases apresenta um Adjunto Adverbial modificando outro advérbio?",',
    '"Indique o caso em que um advérbio de intensidade modula outro advérbio vizinho:",'
)

# Fix Q30
text = text.replace(
    '"Assinale a oração na qual a expressão preposicionada funciona como Adjunto Adverbial de instrumento:",',
    '"Descubra a oração na qual a expressão preposicionada indica a ferramenta empregada na tarefa:"'
)

# Fix Q34
text = text.replace(
    '"Qual das frases abaixo apresenta pontuação inadequada segundo as normas do Adjunto Adverbial na ordem direta?",',
    '"Qual das alternativas transgride as convenções gramaticais de pontuação na ordem direta da frase?",'
)

# Fix Q56
text = text.replace(
    '"Observe: \'Ele saiu às pressas de casa para não perder o transporte\'. Quantos adjuntos adverbiais compõem essa oração?",',
    '"Quantas circunstâncias adverbiais distintas identificamos no trecho: \'Ele saiu às pressas de casa para não perder o transporte\'?",'
)

with open("build_lp7_c04.py", "w", encoding="utf-8") as f:
    f.write(text)

print("build_lp7_c04.py corrigido com sucesso!")

# -*- coding: utf-8 -*-
with open("build_lp7_c07.py", "r", encoding="utf-8") as f:
    text = f.read()

# Fix Q10
text = text.replace(
    '"Assinale a alternativa que preenche a lacuna de acordo com a norma culta: \'_____ noites muito frias no mês de julho\'.",',
    '"Qual forma do verbo haver preenche a lacuna com adequação gramatical: \'_____ noites muito frias no mês de julho\'?",'
)

# Fix Q19
text = text.replace(
    '"Em \'Mais de um atleta quebrou o recorde\', por que o verbo \'quebrar\' permaneceu no singular?",',
    '"Por que o verbo \'quebrar\' foi flexionado no singular na sentença \'Mais de um atleta quebrou o recorde\'?",'
)

# Fix Q40
text = text.replace(
    '"Em \'Naquela reunião, só _____ notícias desanimadoras\', o verbo haver deve ser grafado como:",',
    '"De acordo com a norma culta, como devemos flexionar o verbo haver no período: \'Naquela reunião, só _____ notícias desanimadoras\'?",'
)

# Fix Q38
text = text.replace(
    '"Por outro lado, em \'Quais de nós _____ a coragem de assumir o desafio?\', quais formas são legítimas?",',
    '"Na pergunta \'Quais de nós _____ a iniciativa de falar?\', quais terminações verbais a gramática normativa acolhe?",'
)

# Fix Q55
text = text.replace(
    '"Considere: \'Fui eu quem _____ o relatório e fomos nós que o _____ para a diretoria\'. As formas corretas são:",',
    '"Examine a concordância no período: \'Fui eu quem _____ o relatório e fomos nós que o _____ para a diretoria\'. Preenchem as lacunas:",'
)

# Also adjust Q12 vs Q25
text = text.replace(
    '"Considere: \'Foste tu que _____ o primeiro prêmio\'. Qual forma verbal preenche a lacuna com rigor gramatical?",',
    '"No período \'Foste tu que _____ o primeiro prêmio\', qual conjugação atende estritamente à regência do pronome relativo?",'
)

with open("build_lp7_c07.py", "w", encoding="utf-8") as f:
    f.write(text)

print("build_lp7_c07.py atualizado com sucesso!")

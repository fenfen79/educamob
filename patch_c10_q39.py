# -*- coding: utf-8 -*-
with open("build_lp7_c10.py", "r", encoding="utf-8") as f:
    text = f.read()

# Fix Q39
text = text.replace(
    '"Num desenho satírico sobre o trânsito, pedestres aparecem com cascos de tartaruga nas costas. Esse recurso imagético expressa:",',
    '"Na charge que retrata o tráfego das metrópoles, pedestres carregam cascos de tartaruga nas costas. O que essa imagem busca simbolizar?",'
)

# Fix Q36
text = text.replace(
    '"Considere: Em uma tira, uma personagem diz \'O ar da cidade é puro!\' enquanto tosse sufocada pela fumaça preta. Ocorre aí:",',
    '"No quadrinho sobre meio ambiente, o pedestre exclama \'O ar da serra é puro!\' em meio a uma nuvem escura de escapamentos. O que temos nesse trecho?",'
)

with open("build_lp7_c10.py", "w", encoding="utf-8") as f:
    f.write(text)

print("build_lp7_c10.py atualizado com sucesso!")

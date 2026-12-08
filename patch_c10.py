# -*- coding: utf-8 -*-
with open("build_lp7_c10.py", "r", encoding="utf-8") as f:
    text = f.read()

# 1. Replace prescinde
text = text.replace("prescinde de palavras", "não depende de palavras")
text = text.replace("prescinde", "dispensa")

# 2. Replace inexorável
text = text.replace("inexorável", "inevitável")

# 3. Replace efêmera
text = text.replace("efêmera", "passageira")
text = text.replace("efêmero", "passageiro")

# 4. Fix prefix 'Em um cartum'
text = text.replace(
    '"Em um cartum sobre o consumismo, as pessoas aparecem acorrentadas a carrinhos de compras. O recurso é:",',
    '"Num desenho crítico sobre o consumismo, as pessoas aparecem acorrentadas a carrinhos de compras. O recurso é:",'
)
text = text.replace(
    '"Em um cartum, árvores aparecem segurando cartazes em uma manifestação contra motosserras. Que figura de linguagem estrutura o desenho?",',
    '"Numa cena de humor gráfico, árvores aparecem segurando cartazes em uma manifestação contra motosserras. Que figura de linguagem estrutura o desenho?",'
)

# 5. Fix prefix 'Em uma charge'
text = text.replace(
    '"Em uma charge sobre o trânsito, pedestres aparecem com cascos de tartaruga nas costas. Esse recurso imagético expressa:",',
    '"Num desenho satírico sobre o trânsito, pedestres aparecem com cascos de tartaruga nas costas. Esse recurso imagético expressa:",'
)
text = text.replace(
    '"Em uma charge, a estátua do Cristo Redentor aparece com máscara de mergulho diante do mar subindo na orla carioca. O recurso alerta para:",',
    '"Numa ilustração editorial, a estátua do Cristo Redentor aparece com máscara de mergulho diante do mar subindo na orla carioca. O recurso alerta para:",'
)

with open("build_lp7_c10.py", "w", encoding="utf-8") as f:
    f.write(text)

print("build_lp7_c10.py atualizado com sucesso!")

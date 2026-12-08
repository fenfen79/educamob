import re

with open('build_lp7_c03.py', 'r', encoding='utf-8') as f:
    c = f.read()

# Let's inspect old Q06 and replace
old_q06 = "Na oração 'O jovem pesquisador descobriu uma nova vacina', quais palavras atuam como artigos adjuntos adnominais?"
new_q06 = "Identifique na frase 'O jovem pesquisador descobriu uma nova vacina' as palavras que desempenham a função de artigos determinantes:"

old_q10 = "Em 'Três atletas conquistaram o primeiro lugar no torneio', quais palavras atuam como numerais adjuntos adnominais?"
new_q10 = "No exemplo 'Três atletas conquistaram o primeiro lugar no torneio', quais termos funcionam como numerais quantificadores e ordenadores junto aos nomes?"

old_q15 = "Qual das opções abaixo diferencia formalmente o Adjunto Adnominal do Predicativo?"
new_q15 = "De que maneira prática podemos distinguir a função de um Adjunto Adnominal da função de um Predicativo?"

old_q26 = "Qual das opções abaixo diferencia um Adjunto Adnominal preposicionado de um Adjunto Adverbial?"
new_q26 = "Para não confundir termos preposicionados, como diferenciar o Adjunto Adnominal de um Adjunto Adverbial?"

for old, new in [(old_q06, new_q06), (old_q10, new_q10), (old_q15, new_q15), (old_q26, new_q26)]:
    if old in c:
        c = c.replace(old, new)
        print(f"Replaced: {old[:30]}...")
    else:
        print(f"NOT FOUND: {old[:30]}...")

c = c.replace(r'$\rightarrow$', '-->')

with open('build_lp7_c03.py', 'w', encoding='utf-8') as f:
    f.write(c)

print("Patching complete.")

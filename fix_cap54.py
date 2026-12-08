# -*- coding: utf-8 -*-
with open("gerar_bio_em_cap54.py", "r", encoding="utf-8") as f:
    text = f.read()

# 1. Q17 Jean-Baptiste
text = text.replace('"Jean-Baptiste Lamarck e Louis Pasteur em pesquisas microbiológicas."',
                    '"Pesquisadores contemporâneos através de modelos de bioinformática pura."')

# 2. Q60 modelo de Bernstein
text = text.replace("no modelo de Bernstein", "no sistema de herança com alelos múltiplos")

# 3. Q11 rewrite
old_q11 = '"Qual das seguintes situações representa uma força evolutiva que desvia uma população real do Equilíbrio de Hardy-Weinberg?"'
new_q11 = '"Fatores evolutivos que modificam o fundo gênico quebram a estabilidade do modelo nulo. Dentre os fenômenos biológicos a seguir, qual atua diretamente afastando uma população do Equilíbrio de Hardy-Weinberg?"'
text = text.replace(old_q11, new_q11)

# 4. Q38 rewrite
old_q38 = '"Qual dos seguintes modelos matemáticos representa a frequência de indivíduos de fenótipo dominante em uma população dialélica em Equilíbrio de Hardy-Weinberg?"'
new_q38 = '"Considerando um loco com dominância completa em estabilidade gênica, a proporção esperada de organismos exibindo o fenótipo dominante pode ser algebricamente calculada por:"'
text = text.replace(old_q38, new_q38)

with open("gerar_bio_em_cap54.py", "w", encoding="utf-8") as f:
    f.write(text)

print("Ajustes aplicados em gerar_bio_em_cap54.py")

# -*- coding: utf-8 -*-
with open("build_lp7_c09.py", "r", encoding="utf-8") as f:
    text = f.read()

# Replace consubstancia
text = text.replace("consubstancia o contraditório", "garante na prática o contraditório")
text = text.replace("consubstancia", "concretiza")

# Replace prerrogativa
text = text.replace("Essa prerrogativa legal protege", "Essa garantia legal protege")
text = text.replace("prerrogativa", "direito garantido")

with open("build_lp7_c09.py", "w", encoding="utf-8") as f:
    f.write(text)

print("build_lp7_c09.py atualizado com sucesso!")

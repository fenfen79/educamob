# -*- coding: utf-8 -*-
with open("build_lp7_c07.py", "r", encoding="utf-8") as f:
    text = f.read()

# Change Q38 question and alternatives
old_q38 = '''    # Q38 (B)
    (
        "Na pergunta 'Quais de nós _____ a iniciativa de falar?', quais terminações verbais a gramática normativa acolhe?",
        [
            "Apenas terá no singular.",
            "teremos (concordando com 'nós') ou terão (concordando com 'Quais').",
            "Apenas teríeis na segunda pessoa.",
            "Apenas tinha no pretérito imperfeito.",
            "Apenas tiveram no modo subjuntivo."
        ],
        "Estando o pronome no plural ('Quais de nós'), o verbo pode concordar com o pronome 'quais' (3ª plural) ou com 'nós' (1ª plural)."
    ),'''

new_q38 = '''    # Q38 (B)
    (
        "Diante do enunciado 'Muitos de nós _____ o projeto comunitário', quais flexões do verbo apoiar a norma autoriza?",
        [
            "Apenas apoiava no singular imperfeito.",
            "apoiamos (concordando com 'nós') ou apoiaram (concordando com o pronome 'Muitos').",
            "Apenas apoiaste na segunda pessoa singular.",
            "Apenas apoiassem no pretérito do subjuntivo.",
            "Apenas apoiarás no tempo futuro simples."
        ],
        "Com pronome indefinido no plural ('Muitos de nós'), o verbo pode ir para a 1ª pessoa ('apoiamos') ou para a 3ª do plural ('apoiaram')."
    ),'''

if old_q38 in text:
    text = text.replace(old_q38, new_q38)
    print("Q38 replaced successfully!")
else:
    print("WARNING: old_q38 not found!")

with open("build_lp7_c07.py", "w", encoding="utf-8") as f:
    f.write(text)

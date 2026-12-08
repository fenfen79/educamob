# -*- coding: utf-8 -*-
with open("gerar_bio_em_cap56.py", "r", encoding="utf-8") as f:
    text = f.read()

# 1. Q23 res
text = text.replace("sem violação do princípio de Gause.", "evitando a competição por sobreposição excessiva de nichos.")

# 2. Q24 substituição completa
old_q24 = '''    {
        "enunciado": "O Princípio da Exclusão Competitiva formulado por G. F. Gause (1934) postula que duas espécies que ocupam rigorosamente o mesmo nicho ecológico em um mesmo hábitat estável:",
        "correta": "Não podem coexistir indefinidamente, pois a espécie com maior eficiência ecológica levará a outra à extinção local ou à mudança de nicho.",
        "distratores": [
            "Fundem-se instantaneamente em uma única espécie híbrida diploide perfeitamente fértil.",
            "Multiplicam sua taxa reprodutiva por dez vezes para superar a escassez alimentar.",
            "Abandonam compulsoriamente a respiração celular mitocondrial tornando-se anaeróbicas.",
            "Eliminam os predadores carnívoros por meio de ataques cooperativos sincronizados."
        ],
        "res": "O princípio de Gause demonstra que se duas espécies competem pelo mesmo recurso limitante no mesmo nicho, uma invariavelmente superará a outra, impedindo a coexistência estável."
    },'''

new_q24 = '''    {
        "enunciado": "Em ecologia de comunidades, a fração restrita do nicho fundamental que uma espécie biológica efetivamente consegue ocupar em um ecossistema real na presença de competidores e predadores é denominada:",
        "correta": "Nicho realizado (ou nicho efetivo).",
        "distratores": [
            "Nicho fundamental irrestrito.",
            "Hábitat geográfico macroscópico.",
            "Biótopo mineral inorgânico.",
            "Nível trófico produtor primário."
        ],
        "res": "O nicho realizado (efetivo) compreende o conjunto real de condições e recursos explorados pela espécie sob as restrições impostas por competidores e predadores na comunidade."
    },'''

assert old_q24 in text, "old_q24 not found"
text = text.replace(old_q24, new_q24)

with open("gerar_bio_em_cap56.py", "w", encoding="utf-8") as f:
    f.write(text)

print("Ajuste concluído em gerar_bio_em_cap56.py")

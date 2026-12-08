# -*- coding: utf-8 -*-
with open("gerar_bio_em_cap57.py", "r", encoding="utf-8") as f:
    text = f.read()

# 1. Q48 High-Nutrient, Low-Chlorophyll
text = text.replace("(zonas HNLC - High-Nutrient, Low-Chlorophyll)", "(zonas marinhas com alto teor de nutrientes e baixa taxa de clorofila)")
text = text.replace("zonas HNLC", "essas regiões oceânicas abertas")

# 2. Q56 ciclo de Kok
text = text.replace("(ciclo de Kok de S0 a S4)", "(transições sucessivas de estados de oxidação)")

# 3. Q12 reescrita
old_q12 = '''    {
        "enunciado": "A etapa inicial do ciclo do nitrogênio, na qual o N2 atmosférico é convertido em amônia (NH3/NH4+), é denominada:",
        "correta": "Fixação biológica de nitrogênio.",
        "distratores": [
            "Desnitrificação anaeróbica.",
            "Nitratação bacteriana.",
            "Amilólise vegetal.",
            "Fotólise fotoquímica."
        ],
        "res": "A fixação biológica converte N2 inerte em amônia utilizável, realizada por cianobactérias e bactérias de vida livre ou simbióticas."
    },'''

new_q12 = '''    {
        "enunciado": "A transformação química do N2 atmosférico inerte em compostos amoniacais assimiláveis (NH3/NH4+) realizada por microrganismos dotados da enzima nitrogenase corresponde ao processo de:",
        "correta": "Fixação biológica de nitrogênio.",
        "distratores": [
            "Desnitrificação anaeróbica.",
            "Nitratação bacteriana.",
            "Amilólise vegetal.",
            "Fotólise fotoquímica."
        ],
        "res": "A fixação biológica converte N2 inerte em amônia utilizável, realizada por cianobactérias e bactérias de vida livre ou simbióticas."
    },'''

assert old_q12 in text, "old_q12 not found"
text = text.replace(old_q12, new_q12)

# 4. Q16 reescrita
old_q16 = '''    {
        "enunciado": "A etapa do ciclo do nitrogênio na qual o nitrato do solo é convertido de volta em gás nitrogênio (N2) livre para a atmosfera denomina-se:",
        "correta": "Desnitrificação.",
        "distratores": [
            "Amonificação.",
            "Nitrosação.",
            "Fixação simbiótica.",
            "Assimilação radicular."
        ],
        "res": "A desnitrificação fecha o ciclo: bactérias desnitrificantes usam nitrato como aceptor de elétrons em solos anóxicos e regeneram N2 para o ar."
    },'''

new_q16 = '''    {
        "enunciado": "Bactérias anaeróbicas que utilizam nitrato do solo como aceptor final de elétrons regeneram gás N2 para a atmosfera, fechando o ciclo planetário na etapa conhecida como:",
        "correta": "Desnitrificação.",
        "distratores": [
            "Amonificação.",
            "Nitrosação.",
            "Fixação simbiótica.",
            "Assimilação radicular."
        ],
        "res": "A desnitrificação fecha o ciclo: bactérias desnitrificantes usam nitrato como aceptor de elétrons em solos anóxicos e regeneram N2 para o ar."
    },'''

assert old_q16 in text, "old_q16 not found"
text = text.replace(old_q16, new_q16)

with open("gerar_bio_em_cap57.py", "w", encoding="utf-8") as f:
    f.write(text)

print("Ajustes concluídos em gerar_bio_em_cap57.py")

with open('gerar_cap15_qui3.py', 'r', encoding='utf-8') as f:
    text = f.read()

replacements = [
    ('\"enunciado\": \"A reação de Esterificação de Fischer consiste', '\"enunciado\": \"O processo clássico de esterificação de Fischer consiste'),
    ('\"enunciado\": \"A reação de saponificação consiste', '\"enunciado\": \"A hidrólise alcalina de ésteres graxos, historicamente denominada saponificação, consiste'),
    ('\"enunciado\": \"A reação de acoplamento de Charles Adolphe Wurtz consiste', '\"enunciado\": \"Desenvolvido em meados do século XIX, o acoplamento de Wurtz consiste'),
    ('\"enunciado\": \"A reação de Wurtz-Fittig é uma variação útil', '\"enunciado\": \"O método sintético de Wurtz-Fittig constitui uma importante extensão'),
    ('\"enunciado\": \"A reação de Diels-Alder (laureada com o Prêmio Nobel de Química em 1950) consiste', '\"enunciado\": \"Descoberta em 1928 e laureada com o Nobel em 1950, a cicloadição de Diels-Alder consiste'),
    ('\"enunciado\": \"A reação de Sandmeyer consiste no tratamento', '\"enunciado\": \"A transformação de Sandmeyer fundamenta-se no tratamento'),
    ('\"enunciado\": \"A reação de copulação azoica consiste no tratamento', '\"enunciado\": \"O processo de copulação azoica envolve o tratamento'),
    ('\"enunciado\": \"A reação de acoplamento cruzado de Suzuki-Miyaura (Prêmio Nobel de Química em 2010) é', '\"enunciado\": \"Contemplado com o Prêmio Nobel em 2010, o acoplamento cruzado de Suzuki-Miyaura é'),
    ('\"enunciado\": \"A reação de Hetero-Diels-Alder (HDA) ocorre', '\"enunciado\": \"A cicloadição de Hetero-Diels-Alder (HDA) ocorre'),
    ('\"enunciado\": \"A reação de Mitsunobu converte um álcool', '\"enunciado\": \"Na síntese orgânica fina, o método de Mitsunobu converte um álcool'),
    ('\"enunciado\": \"A reação de Diels-Alder de Demanda Eletrônica Inversa (IEDDA)', '\"enunciado\": \"A cicloadição de Diels-Alder de Demanda Eletrônica Inversa (IEDDA)')
]

for old, new in replacements:
    if old in text:
        text = text.replace(old, new)
        print(f"Substituído: {old[:40]}...")
    else:
        print(f"NÃO encontrado: {old[:40]}...")

with open('gerar_cap15_qui3.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Substituições salvas com sucesso.")

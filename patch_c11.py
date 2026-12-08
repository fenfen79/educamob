# -*- coding: utf-8 -*-
with open("build_lp7_c11.py", "r", encoding="utf-8") as f:
    text = f.read()

# 1. Replace dicotomia
text = text.replace("recusa a dicotomia simplista", "recusa a oposição simplista")
text = text.replace("dicotomia", "oposição rígida")

# 2. Replace macroeconômico
text = text.replace("diagnóstico macroeconômico de escassez", "cenário amplo de escassez orçamentária")
text = text.replace("macroeconômico", "econômico geral")

# 3. Rewrite Q13
text = text.replace(
    '"O que caracteriza uma \'coletiva de imprensa\'?",',
    '"Como se define a dinâmica de uma \'coletiva de imprensa\' em termos de participantes e objetivos?",'
)

# 4. Vary prefix 'Em uma entrevista' (currently 9x)
text = text.replace(
    '"Em uma entrevista impressa, a presença de \'(risos)\' ou \'(pausa)\' entre parênteses cumpre a função de:",',
    '"Numa publicação jornalística impressa, a presença de \'(risos)\' ou \'(pausa)\' entre parênteses cumpre a função de:",'
)
text = text.replace(
    '"Em uma entrevista, o que significa a expressão \'em off\' (ou off the record)?",',
    '"No jargão da reportagem, o que significa a expressão \'em off\' (ou off the record)?",'
)
text = text.replace(
    '"Em uma entrevista sobre desigualdade, a líder comunitária afirma: \'Aqui, nós sobrevivemos da solidariedade mútua\'. A frase revela:",',
    '"Num diálogo publicado sobre desigualdade, a líder comunitária afirma: \'Aqui, nós sobrevivemos da solidariedade mútua\'. A frase revela:",'
)
text = text.replace(
    '"Em uma entrevista em vídeo para canais digitais, o que diferencia a versão em vídeo da versão transposta para texto?",',
    '"Em gravações audiovisuais para canais digitais, o que diferencia a versão em vídeo da versão transposta para texto?",'
)
text = text.replace(
    '"Em uma entrevista impressa, o uso de \'olhos\' (frases destacadas em letras garrafais no meio do texto) cumpre a função de:",',
    '"Na diagramação de uma matéria impressa, o uso de \'olhos\' (frases destacadas em letras garrafais no meio do texto) cumpre a função de:",'
)

with open("build_lp7_c11.py", "w", encoding="utf-8") as f:
    f.write(text)

print("build_lp7_c11.py atualizado com sucesso!")

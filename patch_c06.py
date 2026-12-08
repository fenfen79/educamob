# -*- coding: utf-8 -*-
with open("build_lp7_c06.py", "r", encoding="utf-8") as f:
    text = f.read()

# Fix Q15
text = text.replace(
    '"Assinale a alternativa que preenche corretamente a lacuna: \'Os garotos disseram muito _____ ao motorista\'.",',
    '"Ao agradecerem ao motorista da van escolar, qual termo os garotos devem empregar: \'Os garotos disseram muito _____ ao motorista\'?",'
)

# Fix Q17
text = text.replace(
    '"Por outro lado, em \'Os atletas treinaram bastante para a competição\', a palavra \'bastante\' não varia porque:",',
    '"Na sentença \'Os atletas treinaram bastante para a competição\', qual justificativa explica a forma invariável de \'bastante\'?",'
)

# Fix Q32
text = text.replace(
    '"Em \'Os alunos viajaram sós durante as férias escolares\', a palavra \'sós\' foi ao plural porque:",',
    '"Na frase \'Os alunos viajaram sós durante as férias\', por qual razão gramatical o vocábulo \'sós\' recebeu a desinência de plural?",'
)

# Fix Q39
text = text.replace(
    '"Qual das frases abaixo exemplifica a concordância nominal adequada com \'é proibido\'?",',
    '"Identifique a opção que aplica com total correção gramatical a expressão regulamentar \'é proibido/proibida\':",'
)

# Fix Q57
text = text.replace(
    '"Observe: \'Encontramos rasgados o bilhete e a correspondência oficial\'. Por que o adjetivo anteposto está no plural?",',
    '"No período \'Encontramos rasgados o bilhete e a correspondência oficial\', o que autoriza o adjetivo predicativo a assumir o plural masculino?",'
)

# Also check Q11 vs Q17 / Q33
text = text.replace(
    '"Por outro lado, em \'Eles só desejavam um pouco de silêncio para estudar\', a palavra \'só\' é invariável porque:",',
    '"Já no exemplo \'Eles só desejavam um pouco de silêncio para estudar\', por que a palavra \'só\' não sofre flexão de número?",'
)

with open("build_lp7_c06.py", "w", encoding="utf-8") as f:
    f.write(text)

print("build_lp7_c06.py atualizado com sucesso!")

# -*- coding: utf-8 -*-
with open("gerar_bio_em_cap55.py", "r", encoding="utf-8") as f:
    text = f.read()

import re

# 1. Substituir termos proibidos
text = text.replace("corroboram", "confirmam")
text = text.replace("intrínseca", "interna")

# 2. Mundo Fechado Q26 e Q42
text = text.replace("O equilíbrio estrito de Hardy-Weinberg que impede qualquer modificação alélica.",
                    "O equilíbrio gênico estático que impede qualquer modificação alélica.")

text = text.replace("Considere o modelo de especiação de Dobzhansky-Muller: uma linhagem ancestral tem genótipo AABB.",
                    "Considere um modelo genético de incompatibilidade pós-zigótica: uma linhagem ancestral tem genótipo AABB.")

# 3. Encurtar Q44
old_q44 = '''Duas espécies de insetos herbívoros crípticos coabitam uma mesma floresta tropical e exibem anatomia morfológica idêntica. Testes de laboratório mostram que eles produzem híbridos viáveis e férteis quando forçados a copular em câmara escura. Contudo, em condições naturais de mata aberta iluminada, machos de uma espécie exibem reflexos esmeralda nas asas e cortejam fêmeas apenas ao meio-dia na copa das árvores, enquanto a outra corteja ao crepúsculo no solo com emissão de feromônio específico. Conclui-se que:'''

new_q44 = '''Duas espécies de insetos crípticos habitam a mesma mata e exibem anatomia idêntica. Em laboratório, produzem híbridos férteis em câmara escura. Contudo, na natureza, machos de uma espécie exibem reflexos esmeralda e cortejam fêmeas ao meio-dia na copa das árvores, enquanto a outra corteja ao crepúsculo no solo com feromônio específico. Sob a taxonomia evolutiva, conclui-se que:'''

assert old_q44 in text, "old_q44 not found"
text = text.replace(old_q44, new_q44)

# 4. Encurtar Q48
old_q48 = '''Em uma zona híbrida estreita entre duas espécies de grilos, observa-se que indivíduos puros das duas espécies habitam os extremos geográficos e que na faixa de contato surgem híbridos. Testes ecológicos revelam que os híbridos apresentam menor fertilidade e são desvantajosos em ambos os habitats parentais. Ao longo de 50 gerações, verificou-se que os machos da espécie A desenvolveram cantos nupciais com frequência de pulsos radicalmente diferente dos machos da espécie B apenas na zona de contato, enquanto fora da zona os cantos são muito semelhantes. Esse fenômeno é diagnótico de:'''

new_q48 = '''Em uma faixa de contato entre duas espécies de grilos, surgem híbridos com baixa fertilidade. Ao longo de 50 gerações, machos da espécie A desenvolveram cantos nupciais com frequência de pulsos contrastante em relação à espécie B apenas na zona de contato, evitando acasalamentos errôneos, enquanto em áreas alopátricas os cantos permaneceram semelhantes. Esse fenômeno evolutivo constitui:'''

assert old_q48 in text, "old_q48 not found"
text = text.replace(old_q48, new_q48)

# 5. Encurtar Q51
old_q51 = '''Uma população de borboletas da espécie Heliconius exibe especiação simpátrica associada a padrões de asas miméticas aversivas contra predadores pássaros. Machos com asas listradas evitam copular com fêmeas de asas pontilhadas e vice-versa. Cruzamentos em laboratório revelam que o gene de padrão de cor das asas (alelo optix) é o mesmo loco que determina a preferência de cortejo visual dos machos. Na genética evolutiva, um gene único que controla tanto a adaptação ecológica quanto a escolha do parceiro nupcial é denominado:'''

new_q51 = '''Borboletas da espécie Heliconius exibem especiação simpátrica: machos com asas listradas evitam copular com fêmeas pontilhadas e vice-versa. Cruzamentos revelam que o gene do padrão alar (optix) é o mesmo que determina a preferência de cortejo visual dos machos. Na genética evolutiva, um gene único que controla tanto a adaptação ecológica quanto o reconhecimento nupcial é denominado:'''

assert old_q51 in text, "old_q51 not found"
text = text.replace(old_q51, new_q51)

# 6. Encurtar Q54
old_q54 = '''Em um experimento de especiação ecológica com peixes marinhos, duas populações de uma mesma espécie foram criadas durante 30 gerações em dois tanques com fundos de colorações distintas: fundo arenoso claro e fundo rochoso escuro. Ao final do experimento, peixes de fundo claro cruzavam preferencialmente com parceiros de fundo claro, e peixes de fundo escuro com parceiros de fundo escuro. Quando a iluminação era ajustada para luz vermelha monocromática (que apaga a percepção de contraste visual), os peixes acasalavam-se totalmente ao acaso. Conclui-se que:'''

new_q54 = '''Peixes de uma espécie foram criados por 30 gerações em dois tanques (fundo arenoso claro e fundo rochoso escuro). Ao final, indivíduos de fundo claro cruzavam preferencialmente entre si, e peixes de fundo escuro faziam o mesmo. Sob iluminação vermelha monocromática (que anula o contraste visual), o acasalamento ocorria totalmente ao acaso. Conclui-se que:'''

assert old_q54 in text, "old_q54 not found"
text = text.replace(old_q54, new_q54)

with open("gerar_bio_em_cap55.py", "w", encoding="utf-8") as f:
    f.write(text)

print("Ajustes concluídos em gerar_bio_em_cap55.py")

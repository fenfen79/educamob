# -*- coding: utf-8 -*-
with open("build_lp7_c05.py", "r", encoding="utf-8") as f:
    text = f.read()

# Replace Q21
text = text.replace(
    '"Qual é a transposição correta para a voz passiva analítica de: \'O comitê aprovará o novo regulamento\'?",',
    '"Indique a forma passiva analítica exata que corresponde ao enunciado: \'O comitê aprovará o novo regulamento\':",'
)

# Replace Q28
text = text.replace(
    '"Qual das frases abaixo admite transposição para a voz passiva analítica regular?",',
    '"Aponte o período que pode ser convertido normalmente para a voz passiva por conter verbo transitivo direto:",'
)

# Replace Q47
text = text.replace(
    '"Qual é a transposição correta para a voz ativa da frase: \'O livro havia sido publicado pelo jovem editor no ano passado\'?",',
    '"Ao converter para a voz ativa a sentença \'O livro havia sido publicado pelo jovem editor no ano passado\', obtemos:",'
)

# Replace Q53
text = text.replace(
    '"Considere: \'Muitos voluntários se candidataram às vagas comunitárias\'. A partícula \'se\' classifica-se como:",',
    '"No trecho \'Diversos jovens se candidataram aos postos voluntários\', a palavra \'se\' atua como:",'
)

# Replace Q50
text = text.replace(
    '"Qual é a transposição adequada de \'Os alunos lerão as obras clássicas\' para a voz passiva sintética?",',
    '"Passando para a modalidade passiva pronominal (sintética) a oração \'Os alunos lerão as obras clássicas\', temos:",'
)

# Replace Q59
text = text.replace(
    '"Qual é a transposição correta de: \'O comitê organizador cancelou as atividades ao ar livre\' para a voz passiva analítica?",',
    '"Como fica a conversão de \'O comitê organizador cancelou as atividades ao ar livre\' na voz passiva analítica:",'
)

# Also check Q18
text = text.replace(
    '"Qual das frases abaixo apresenta voz ativa com sujeito composto?",',
    '"Em qual das alternativas encontramos uma oração ativa cujo sujeito é composto?",'
)

# Also check Q36
text = text.replace(
    '"Assinale a alternativa em que a transposição para a voz passiva analítica foi realizada de forma INCORRETA:",',
    '"Identifique a opção em que a passagem para a passiva analítica cometeu um equívoco de tempo verbal:",'
)

with open("build_lp7_c05.py", "w", encoding="utf-8") as f:
    f.write(text)

print("build_lp7_c05.py atualizado com sucesso!")

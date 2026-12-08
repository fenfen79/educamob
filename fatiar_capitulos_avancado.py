import os

input_file = r"C:\Users\nepov\Documents\Pessoal\Antigravity\Referências\Emnuel SESI\Quimica, A Ciência Central_ Brown_convertido.md"
output_dir = r"C:\Users\nepov\Documents\Pessoal\Antigravity\Referências\Emnuel SESI\Capitulos"

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

with open(input_file, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Como já mapeamos exatamente as linhas (0-indexed) onde cada capítulo começa
# graças ao diagnóstico do OCR, podemos usar esses índices exatos para um corte perfeito:
chapter_start_lines = [
    457,   # Cap 1
    1715,  # Cap 2
    3258,  # Cap 3
    4912,  # Cap 4
    6645,  # Cap 5
    8582,  # Cap 6
    10028, # Cap 7
    11523, # Cap 8
    13139, # Cap 9
    14855, # Cap 10
    16683, # Cap 11
    18235, # Cap 12
    19374, # Cap 13
    20918, # Cap 14
    24558, # Cap 15
    26762, # Cap 16
    28474, # Cap 17
    29634, # Cap 18
    31374, # Cap 19
    33692, # Cap 20
    35179, # Cap 21
    37338, # Cap 22
    38457, # Cap 23
    39726  # Cap 24 (O último bloco contém o Cap 25)
]

print("Fatiando o arquivo pelas quebras matemáticas de página...")

# Salva o Prefácio e Sumário
out_path = os.path.join(output_dir, "00_Prefacio_e_Sumario.md")
with open(out_path, 'w', encoding='utf-8') as out_f:
    out_f.writelines(lines[:chapter_start_lines[0]])

# Salva do Capítulo 1 até o 24
for i in range(len(chapter_start_lines) - 1):
    start = chapter_start_lines[i]
    end = chapter_start_lines[i+1]
    chapter_num = i + 1
    out_path = os.path.join(output_dir, f"Capitulo_{chapter_num:02d}.md")
    with open(out_path, 'w', encoding='utf-8') as out_f:
        out_f.writelines(lines[start:end])

# Salva o Capítulo 25 (da última linha marcada até o final do arquivo)
start = chapter_start_lines[-1]
out_path = os.path.join(output_dir, "Capitulo_25.md")
with open(out_path, 'w', encoding='utf-8') as out_f:
    out_f.writelines(lines[start:])

print("Pronto! O livro foi cirurgicamente fatiado nos 25 capítulos.")

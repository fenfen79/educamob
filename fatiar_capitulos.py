import os
import re

input_file = r"C:\Users\nepov\Documents\Pessoal\Antigravity\Referências\Emnuel SESI\Quimica, A Ciência Central_ Brown_convertido.md"
output_dir = r"C:\Users\nepov\Documents\Pessoal\Antigravity\Referências\Emnuel SESI\Capitulos"

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

with open(input_file, 'r', encoding='utf-8') as f:
    lines = f.readlines()

chapter_count = 0
buffer = []

print("Lendo o arquivo principal e localizando os capítulos...")

for line in lines:
    # A marcação padrão de início de capítulo identificada no arquivo
    if "###### **Capítulo**" in line:
        # Se já temos conteúdo no buffer, salvamos no arquivo do capítulo anterior
        if chapter_count > 0 and buffer:
            out_path = os.path.join(output_dir, f"Capitulo_{chapter_count:02d}.md")
            with open(out_path, 'w', encoding='utf-8') as out_f:
                out_f.writelines(buffer)
        elif chapter_count == 0 and buffer:
            # Todo o conteúdo antes do Capítulo 1 (Prefácio, Sumário, etc)
            out_path = os.path.join(output_dir, "00_Prefacio_e_Sumario.md")
            with open(out_path, 'w', encoding='utf-8') as out_f:
                out_f.writelines(buffer)
                
        chapter_count += 1
        buffer = [] # Zera o buffer para o novo capítulo
    
    buffer.append(line)

# Salvar o último capítulo lido (ou o arquivo inteiro se não achou nenhum capítulo)
if buffer:
    if chapter_count > 0:
        out_path = os.path.join(output_dir, f"Capitulo_{chapter_count:02d}.md")
    else:
        out_path = os.path.join(output_dir, "00_Prefacio_e_Sumario.md")
        
    with open(out_path, 'w', encoding='utf-8') as out_f:
        out_f.writelines(buffer)

print(f"Pronto! O arquivo foi dividido em {chapter_count} capítulos menores.")
print(f"Eles foram salvos na pasta: {output_dir}")

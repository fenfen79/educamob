import os
import subprocess
import glob
import shutil
import sys

if len(sys.argv) > 1:
    base_dir = sys.argv[1]
else:
    base_dir = os.path.join(os.getcwd(), "content", "fundamental-2", "6-ano", "matematica")
md_files = glob.glob(os.path.join(base_dir, "**", "*.md"), recursive=True)

errors = []
success = 0

for file_path in md_files:
    if not file_path.endswith('.md'): continue
    
    temp_path = "temp_test_validation.md"
    shutil.copy2(file_path, temp_path)
    
    cmd = ["python", "validador_educamob.py", temp_path, file_path]
    result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
    
    if result.returncode != 0:
        errors.append((file_path, result.stdout + result.stderr))
    else:
        success += 1
        
if os.path.exists("temp_test_validation.md"):
    os.remove("temp_test_validation.md")

with open("report_erros.txt", "w", encoding="utf-8") as f:
    f.write(f"Total validados com sucesso: {success}\n")
    if errors:
        f.write(f"Erros encontrados em {len(errors)} arquivos:\n")
        for file, err in errors:
            f.write(f"--- {os.path.basename(file)} ---\n")
            f.write(err.strip() + "\n\n")

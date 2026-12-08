import os
import glob
import subprocess
import re

# Caminho base do 8º ano
base_dir = "content/fundamental-2/8-ano/matematica"
validator_script = "validador_educamob.py"

# Encontrar todos os e-books gerados
ebooks = glob.glob(f"{base_dir}/**/ebooks/*.md", recursive=True)

report = []
report.append(f"Total de E-books encontrados: {len(ebooks)}")
report.append("-" * 60)

required_sections = [
    "## Conceitos",
    "## Exemplos (Na Prática)",
    "## Erros Comuns",
    "## Conexões Interdisciplinares",
    "## Resumo para Revisão",
    "## Referências"
]

for filepath in sorted(ebooks):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    
    # 1. Checar tamanho (Palavras)
    # Contar palavras descontando YAML e formatação, mas uma aproximação geral com split() é suficiente
    word_count = len(re.findall(r'\b\w+\b', content))
    
    # 2. Checar presença de seções
    missing_sections = []
    for section in required_sections:
        if section not in content:
            missing_sections.append(section)
            
    # 3. Rodar Validador Educamob
    cmd = ["python", validator_script, filepath, filepath] # usa o mesmo path como src e dest, pois é apenas validação
    result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8')
    
    validador_passou = "[SUCESSO]" in result.stdout
    if not validador_passou:
        validador_msg = "FALHA: " + result.stdout.strip().replace('\n', ' | ')
    else:
        validador_msg = "SUCESSO"
        
    filename = os.path.basename(filepath)
    report.append(f"Arquivo: {filename}")
    report.append(f"  - Palavras: {word_count} {'(Ideal: > 2000)' if word_count >= 2000 else '(ALERTA: < 2000)'}")
    if missing_sections:
        report.append(f"  - Seções Ausentes: {', '.join(missing_sections)}")
    else:
        report.append(f"  - Todas as seções estruturais obrigatórias presentes: Sim")
    report.append(f"  - Status no Validador Oficial: {validador_msg}")
    report.append("-" * 40)

# Imprimir o relatório
print("\n".join(report))

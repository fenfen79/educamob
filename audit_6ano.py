import os

base_6ano = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\fundamental-2\6-ano\matematica"
dirs = sorted(os.listdir(base_6ano))

print("=== LEVANTAMENTO COMPLETO DAS PASTAS DO 6º ANO ===")
for d in dirs:
    d_path = os.path.join(base_6ano, d)
    if os.path.isdir(d_path):
        all_files = []
        for r, _, fs in os.walk(d_path):
            for f in fs:
                all_files.append(os.path.relpath(os.path.join(r, f), d_path))
        print(f"[{d}] ({len(all_files)} arquivos): {', '.join(all_files) if all_files else 'VAZIA'}")
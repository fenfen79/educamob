import json, os, glob

# Find all theoretical ebooks in 7th, 8th, 9th, and medio that are Math
base_dir = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content"
queue = []

for root, dirs, files in os.walk(base_dir):
    if "matematica" not in root.lower():
        continue
    for file in files:
        if file.endswith(".md") and not file.endswith("-exercicios.md") and file != "_index.md":
            ebook_path = os.path.join(root, file)
            # Check if exercicios already exists
            exercicios_path = ebook_path.replace(".md", "-exercicios.md")
            if not os.path.exists(exercicios_path):
                # We need to extract the slug and series from the path
                # Example: ...\content\fundamental-2\7-ano\matematica\cap-02-numeros-negativos\ebooks\ef07ma02.md
                parts = ebook_path.split(os.sep)
                serie = ""
                if "7-ano" in parts: serie = "7º Ano"
                elif "8-ano" in parts: serie = "8º Ano"
                elif "9-ano" in parts: serie = "9º Ano"
                elif "1-serie" in parts: serie = "1ª Série"
                elif "2-serie" in parts: serie = "2ª Série"
                elif "3-serie" in parts: serie = "3ª Série"
                
                objeto_slug = parts[-3] if len(parts) >= 3 else "objeto"
                habilidade = file.replace(".md", "")
                
                queue.append({
                    "ebook_path": ebook_path,
                    "exercicios_path": exercicios_path,
                    "serie": serie,
                    "objeto_slug": objeto_slug,
                    "habilidade": habilidade,
                    "status": "pending"
                })

with open('estado_geracao_exercicios.json', 'w', encoding='utf-8') as f:
    json.dump(queue, f, indent=4, ensure_ascii=False)
print(f"Queue criada com {len(queue)} arquivos.")
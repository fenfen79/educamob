import json
with open('estado_geracao_exercicios.json', 'r', encoding='utf-8') as f:
    queue = json.load(f)

for item in queue:
    if item['status'] == 'processing':
        item['status'] = 'pending'

with open('estado_geracao_exercicios.json', 'w', encoding='utf-8') as f:
    json.dump(queue, f, indent=4, ensure_ascii=False)
print("Arquivos 'processing' revertidos para 'pending'.")
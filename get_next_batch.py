import json
with open('estado_geracao_exercicios.json', 'r', encoding='utf-8') as f:
    queue = json.load(f)

pending = [x for x in queue if x['status'] == 'pending']
batch = pending[:3]
for item in batch:
    item['status'] = 'processing'

with open('estado_geracao_exercicios.json', 'w', encoding='utf-8') as f:
    json.dump(queue, f, indent=4, ensure_ascii=False)

with open('current_batch.json', 'w', encoding='utf-8') as f:
    json.dump(batch, f, indent=4, ensure_ascii=False)
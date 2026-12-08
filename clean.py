import re
path = r"C:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_cap10.md"
with open(path, "r", encoding="utf-8") as f:
    text = f.read()

# Replace consecutive duplicate words
text = re.sub(r'\b(inegável)(?:\s+\1\b)+', r'\1', text, flags=re.IGNORECASE)
text = re.sub(r'\b(\w+)(?:\s+\1\b)+', r'\1', text, flags=re.IGNORECASE)

with open(path, "w", encoding="utf-8") as f:
    f.write(text)

print("Done")

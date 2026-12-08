import os, hashlib

def hash_file(path):
    if not os.path.exists(path): return None
    with open(path, 'rb') as f:
        return hashlib.md5(f.read()).hexdigest()

base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content"

pairs = [
    (r"fundamental-2\6-ano\matematica\cap-04-fracoes-parte-todo\ebooks\ef06ma07.md",
     r"fundamental-2\6-ano\matematica\cap-04-fracoes-reta-numerica\ebooks\ef06ma07.md"),
    (r"fundamental-2\6-ano\matematica\cap-13-poligonos-classificacoes\ebooks\ef06ma18.md",
     r"fundamental-2\6-ano\matematica\cap-13-construcao-figuras\ebooks\ef06ma18-exercicios.md"),
    (r"fundamental-2\6-ano\matematica\cap-14-figuras-semelhantes\ebooks\ef06ma21.md",
     r"fundamental-2\6-ano\matematica\cap-14-tabelas-graficos\ebooks\ef06ma21-exercicios.md"),
    (r"medio\volume-unico\matematica\cap-01-conjuntos\ebooks\conjuntos.md",
     r"medio\volume-unico\matematica\cap-01-conjuntos\ebooks\conjuntos_validado.md")
]

for p1, p2 in pairs:
    f1 = os.path.join(base, p1)
    f2 = os.path.join(base, p2)
    h1 = hash_file(f1)
    h2 = hash_file(f2)
    print(f"\nComparing:\n  {p1} ({h1})\n  {p2} ({h2})\n  Equal: {h1 == h2}")
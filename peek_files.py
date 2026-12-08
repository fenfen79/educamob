import os, yaml

base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content"
files = [
    r"fundamental-2\6-ano\matematica\cap-04-fracoes-parte-todo\ebooks\ef06ma07.md",
    r"fundamental-2\6-ano\matematica\cap-04-fracoes-reta-numerica\ebooks\ef06ma07.md",
    r"fundamental-2\6-ano\matematica\cap-13-poligonos-classificacoes\ebooks\ef06ma18.md",
    r"fundamental-2\6-ano\matematica\cap-13-construcao-figuras\ebooks\ef06ma18-exercicios.md",
    r"fundamental-2\6-ano\matematica\cap-14-figuras-semelhantes\ebooks\ef06ma21.md",
    r"fundamental-2\6-ano\matematica\cap-14-tabelas-graficos\ebooks\ef06ma21-exercicios.md",
    r"fundamental-2\6-ano\matematica\cap-21-tabelas-graficos\ebooks\ef06ma31-ma32.md",
    r"medio\volume-unico\matematica\cap-01-conjuntos\ebooks\conjuntos.md",
    r"medio\volume-unico\matematica\cap-01-conjuntos\ebooks\conjuntos_validado.md"
]

for f in files:
    full = os.path.join(base, f)
    with open(full, 'r', encoding='utf-8') as fp:
        lines = fp.readlines()[:20]
    print(f"\n--- {f} ---")
    for l in lines[:10]:
        print(l.strip())
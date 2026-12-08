import os

base_dir = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content"
targets = [
    r"fundamental-2\6-ano\matematica\cap-04-fracoes-parte-todo\ebooks",
    r"fundamental-2\6-ano\matematica\cap-04-fracoes-reta-numerica\ebooks",
    r"fundamental-2\6-ano\matematica\cap-13-poligonos-classificacoes\ebooks",
    r"fundamental-2\6-ano\matematica\cap-13-construcao-figuras\ebooks",
    r"fundamental-2\6-ano\matematica\cap-14-figuras-semelhantes\ebooks",
    r"fundamental-2\6-ano\matematica\cap-14-tabelas-graficos\ebooks",
    r"fundamental-2\6-ano\matematica\cap-16-construcoes-deslocamentos\ebooks",
    r"fundamental-2\6-ano\matematica\cap-21-tabelas-graficos\ebooks",
    r"fundamental-2\6-ano\matematica\cap-22-pesquisas-coleta-dados\ebooks",
    r"fundamental-2\6-ano\matematica\cap-23-graficos-fluxogramas\ebooks",
    r"medio\volume-unico\matematica\cap-01-conjuntos\ebooks"
]

for t in targets:
    full = os.path.join(base_dir, t)
    if os.path.exists(full):
        print(f"\nFolder: {t}")
        for f in os.listdir(full):
            print(f"  - {f}")
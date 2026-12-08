import os, shutil

base_6ano = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\fundamental-2\6-ano\matematica"
base_medio = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\matematica\cap-01-conjuntos\ebooks"

# 1. Clean Ensino Medio residual
res_medio = os.path.join(base_medio, "conjuntos_validado.md")
if os.path.exists(res_medio):
    os.remove(res_medio)
    print("Removido conjuntos_validado.md do Ensino Medio.")

# 2. Fix Cap 03 exercises from Cap 02
cap2_ex = os.path.join(base_6ano, "cap-02-operacoes-algoritmos-naturais", "ebooks", "ef06ma03-exercicios.md")
cap3_ex = os.path.join(base_6ano, "cap-03-divisibilidade-primos", "ebooks", "ef06ma04-ef06ma05-ef06ma06-exercicios.md")
if os.path.exists(cap2_ex):
    shutil.copy2(cap2_ex, cap3_ex)
    os.remove(cap2_ex)
    print("Cap 03 exercicios corrigido com sucesso e ef06ma03-exercicios.md desalocado de Cap 02.")

# 3. Unify Cap 13
c13_src = os.path.join(base_6ano, "cap-13-construcao-figuras", "ebooks", "ef06ma18-exercicios.md")
c13_dst = os.path.join(base_6ano, "cap-13-poligonos-classificacoes", "ebooks", "ef06ma18-exercicios.md")
if os.path.exists(c13_src):
    shutil.move(c13_src, c13_dst)
    print("Cap 13 exercicio movido para cap-13-poligonos-classificacoes.")

# 4. Unify Cap 14
c14_src = os.path.join(base_6ano, "cap-14-tabelas-graficos", "ebooks", "ef06ma21-exercicios.md")
c14_dst = os.path.join(base_6ano, "cap-14-figuras-semelhantes", "ebooks", "ef06ma21-exercicios.md")
if os.path.exists(c14_src):
    shutil.move(c14_src, c14_dst)
    print("Cap 14 exercicio movido para cap-14-figuras-semelhantes.")

# 5. Move Cap 21 exercise
c21_src = os.path.join(base_6ano, "cap-22-linguagem-probabilidade", "ebooks", "ef06ma31-exercicios.md")
c21_dst = os.path.join(base_6ano, "cap-21-tabelas-graficos", "ebooks", "ef06ma31-exercicios.md")
if os.path.exists(c21_src):
    shutil.move(c21_src, c21_dst)
    print("Cap 21 ef06ma31-exercicios.md movido para cap-21-tabelas-graficos.")

# 6. List of obsolete / duplicate / empty folders to remove safely
folders_to_remove = [
    "cap-04-fracoes-parte-todo",
    "cap-11-plano-cartesiano",
    "cap-12-a-14-poligonos-triangulos-quadrilateros",
    "cap-12-solidos-geometricos-poligonos",
    "cap-13-construcao-figuras",
    "cap-13-triangulos",
    "cap-14-quadrilateros",
    "cap-14-tabelas-graficos",
    "cap-15-figuras-semelhantes",
    "cap-16-construcoes-deslocamentos",
    "cap-17-medidas-cotidiano",
    "cap-18-mundo-angulos",
    "cap-19-representacao-espacial",
    "cap-20-perimetros-areas",
    "cap-21-explorando-possibilidades",
    "cap-21-probabilidade",
    "cap-22-graficos-tabelas",
    "cap-22-linguagem-probabilidade",
    "cap-23-pesquisas-fluxogramas"
]

for f in folders_to_remove:
    fp = os.path.join(base_6ano, f)
    if os.path.exists(fp):
        shutil.rmtree(fp)
        print(f"Pasta removida: {f}")

print("\nLimpeza concluida com sucesso!")
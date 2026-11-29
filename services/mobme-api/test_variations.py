import sys, os
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
from curriculum_matcher import curriculum_matcher

queries = [
    "funcao 1o grau",
    "funções do 1 grau",
    "funcao afim",
    "funcao do primeiro grau",
    "funcao quadratica",
    "funcao 2o grau",
    "equacoes do 2 grau",
    "segunda lei da termodinamica",
    "reproducao humana",
    "fotossintese",
    "guerra fria",
    "crise de 1929",
    "era vargas"
]

print("=== Testando Variações e Resiliência em Todo o Acervo ===")
for q in queries:
    res = curriculum_matcher.match(q)
    print(f"'{q}' -> [{res.discipline}] {res.canonical_topic} (Score: {res.score:.1f}, Broad: {res.is_broad})")
    assert res.is_match, f"Falha ao casar '{q}'"

print("\n✅ Todas as 13 variações casaram perfeitamente no catálogo!")

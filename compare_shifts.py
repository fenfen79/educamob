import os, hashlib

def get_hashes(d):
    h = {}
    for r, _, fs in os.walk(d):
        for f in fs:
            fp = os.path.join(r, f)
            with open(fp, 'rb') as f_obj:
                h[f] = hashlib.md5(f_obj.read()).hexdigest()
    return h

base = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\fundamental-2\6-ano\matematica"

pairs = [
    ("cap-16-medidas-cotidiano", "cap-17-medidas-cotidiano"),
    ("cap-17-mundo-dos-angulos", "cap-18-mundo-angulos"),
    ("cap-18-representacao-espacial", "cap-19-representacao-espacial"),
    ("cap-19-perimetros-areas", "cap-20-perimetros-areas"),
    ("cap-20-explorando-probabilidade", "cap-21-probabilidade")
]

for d1, d2 in pairs:
    p1 = os.path.join(base, d1)
    p2 = os.path.join(base, d2)
    h1 = get_hashes(p1)
    h2 = get_hashes(p2)
    print(f"\n{d1} vs {d2}:")
    for fname in set(h1.keys()) | set(h2.keys()):
        print(f"  {fname}: in d1={fname in h1}, in d2={fname in h2}, same_hash={h1.get(fname)==h2.get(fname)}")
import hashlib

def md5(p):
    with open(p, 'rb') as f: return hashlib.md5(f.read()).hexdigest()

p1 = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\fundamental-2\6-ano\matematica\cap-02-operacoes-algoritmos-naturais\ebooks\ef06ma03-exercicios.md"
p2 = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\fundamental-2\6-ano\matematica\cap-03-divisibilidade-primos\ebooks\ef06ma04-ef06ma05-ef06ma06-exercicios.md"

h1 = md5(p1)
h2 = md5(p2)
print("Hash p1:", h1)
print("Hash p2:", h2)
print("Identical:", h1 == h2)
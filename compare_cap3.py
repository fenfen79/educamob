import hashlib
p1 = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\fundamental-2\6-ano\matematica\cap-03-divisibilidade-primos\ebooks\ef06ma04-ef06ma05-ef06ma06.md"
p2 = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\fundamental-2\6-ano\matematica\cap-03-divisibilidade-primos\ebooks\ef06ma04-ef06ma05-ef06ma06-exercicios.md"
h1 = hashlib.md5(open(p1, 'rb').read()).hexdigest()
h2 = hashlib.md5(open(p2, 'rb').read()).hexdigest()
print("h1:", h1)
print("h2:", h2)
print("Equal:", h1 == h2)
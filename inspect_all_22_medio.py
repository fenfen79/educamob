# -*- coding: utf-8 -*-
import subprocess, re

files = [
    r'content\medio\volume-unico\matematica\cap-01-conjuntos\ebooks\conjuntos-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-02-logica\ebooks\logica-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-05-sequencias-numericas\ebooks\sequencias-numericas-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-06-representacao-e-calculo-numerico\ebooks\representacao-e-calculo-numerico-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-07-expressoes-equacoes-inequacoes\ebooks\expressoes-equacoes-inequacoes-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-09-razoes-e-proporcoes\ebooks\razoes-e-proporcoes-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-10-equacoes-quadraticas\ebooks\equacoes-quadraticas-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-11-o-conceito-de-funcao\ebooks\o-conceito-de-funcao-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-15-funcao-modular\ebooks\funcao-modular-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-16-funcao-exponencial\ebooks\funcao-exponencial-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-19-sistemas-lineares-e-programacao-linear\ebooks\sistemas-lineares-e-programacao-linear-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-20-educacao-financeira-i-porcentagem\ebooks\educacao-financeira-i-porcentagem-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-21-educacao-financeira-ii-juros-e-acrescimos\ebooks\educacao-financeira-ii-juros-e-acrescimos-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-22-educacao-financeira-iii-vida-real\ebooks\educacao-financeira-iii-vida-real-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-24-estatistica\ebooks\estatistica-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-26-area-e-perimetro\ebooks\area-e-perimetro-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-27-triangulos-e-congruencia\ebooks\triangulos-e-congruencia-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-28-geometria-espacial\ebooks\geometria-espacial-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-32-trigonometria-nos-triangulos\ebooks\trigonometria-nos-triangulos-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-34-teoria-dos-grafos\ebooks\teoria-dos-grafos-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-36-matrizes-e-determinantes\ebooks\matrizes-e-determinantes-exercicios.md',
    r'content\medio\volume-unico\matematica\cap-37-geometria-analitica\ebooks\geometria-analitica-exercicios.md',
]

error_types = set()
for f in files:
    res = subprocess.run(['python', '-X', 'utf8', 'validador_educamob.py', f, f], capture_output=True, text=True)
    errs = [l.strip() for l in res.stdout.splitlines() if re.match(r'^\s*\d+\.\s*', l)]
    print(f"[{f.split(chr(92))[-1]}] {len(errs)} erros:")
    for e in errs:
        # get error title
        m_t = re.match(r'^\s*\d+\.\s*([^:]+):', e)
        if m_t:
            error_types.add(m_t.group(1).strip())
        print("  ", e[:80])

print("\nError types found across the 22 files:")
for et in error_types:
    print(f" - {et}")

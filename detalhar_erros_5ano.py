import glob, os, re, subprocess, sys
from solve_5ano_batch import update_ebook_fonte, add_etapas_to_diff, refs

targets = [
    'ef05ma09-exercicios.md',
    'ef05ma10-ma11-exercicios.md',
    'ef05ma12-ma13-exercicios.md',
    'ef05ma14-ma15-exercicios.md',
    'ef05ma16-exercicios.md',
    'ef05ma17-exercicios.md',
    'ef05ma18-exercicios.md',
    'ef05ma19-exercicios.md',
    'ef05ma20-exercicios.md',
    'ef05ma21-exercicios.md',
    'ef05ma22-exercicios.md',
    'ef05ma23-exercicios.md',
    'ef05ma24-ma25-exercicios.md'
]

all_files = sorted(glob.glob('content/fundamental-1/5-ano/matematica/**/ebooks/*exercicios.md', recursive=True))

for t in targets:
    m = [f for f in all_files if os.path.basename(f) == t]
    if not m:
        continue
    fpath = m[0]
    fname = t
    fdir = os.path.dirname(fpath)
    
    with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
        c = f.read()

    # Limpeza básica
    c = c.lstrip('\ufeff\ufffd \t\r\n')
    c = c.replace('sÃ©rie:', 'série:').replace('disciplina:', 'disciplina:').replace('MatemÃ¡tica', 'Matemática')
    c = c.replace('N\xadvel', 'Nível').replace('Dif\xadcil', 'Difícil').replace('B\xadsico', 'Básico')
    c = c.replace('NÃ­vel', 'Nível').replace('BÃ¡sico', 'Básico').replace('IntermediÃ¡rio', 'Intermediário').replace('DifÃ­cil', 'Difícil')
    c = re.sub(r'^[^\w\-]*---', '---', c.strip())
    c = re.sub(r'## N[ií\xadÃ­]+vel B[aá\xadÃ¡]+sico.*', '## Nível Básico (Questões 1-20)', c)
    c = re.sub(r'## N[ií\xadÃ­]+vel Intermedi[aá\xadÃ¡]+rio.*', '## Nível Intermediário (Questões 21-40)', c)
    c = re.sub(r'## N[ií\xadÃ­]+vel Dif[ií\xadÃ­]+cil.*', '## Nível Difícil (Questões 41-60)', c)
    
    c = update_ebook_fonte(c, fdir)
    c = add_etapas_to_diff(c)
    if '## Referências' not in c:
        c += refs

    with open('temp_draft.md', 'w', encoding='utf-8') as f:
        f.write(c)

    res = subprocess.run([sys.executable, '-X', 'utf8', 'validador_educamob.py', 'temp_draft.md', fpath],
                         capture_output=True, text=True, encoding='utf-8')
    print(f"\n==================== {fname} ====================")
    if res.returncode == 0:
        print("PASSOU DIRETO! ✅")
    else:
        # Imprime os erros
        lines = res.stdout.splitlines()
        for l in lines:
            if 'BLOQUEIO SISTÊMICO' in l or re.match(r'^\s*\d+\.', l) or 'AVISO' in l or 'ERRO' in l:
                print(l)

"""
Corrige cifrões desemparelhados em arquivos de exercícios Markdown.
Estratégia: localiza blocos de questões com contagem ímpar de $ e adiciona
o $ faltante no lugar mais provável (final de expressão não fechada).
"""
import re
import sys
import os

sys.stdout.reconfigure(encoding='utf-8')

def fix_latex(caminho):
    with open(caminho, 'r', encoding='utf-8') as f:
        linhas = f.readlines()
    
    total_cifroes = sum(len(re.findall(r'(?<!\\)\$', l)) for l in linhas)
    if total_cifroes % 2 == 0:
        print(f"  ✓ {os.path.basename(caminho)}: {total_cifroes} cifrões — PAR. Nenhuma correção necessária.")
        return False
    
    print(f"  ✗ {os.path.basename(caminho)}: {total_cifroes} cifrões — ÍMPAR. Corrigindo...")
    
    # Rastreia estado de abertura/fechamento linha por linha
    dentro_math = False
    linha_problema = -1
    
    for i, linha in enumerate(linhas):
        cifroes = re.findall(r'(?<!\\)\$', linha)
        for c in cifroes:
            dentro_math = not dentro_math
        
        # Se ao final da linha estamos "dentro" de math e a próxima linha
        # não continua com math (é uma linha em branco ou de alternativa),
        # isso indica que falta um $ no final desta linha
        if dentro_math and i + 1 < len(linhas):
            proxima = linhas[i + 1].strip()
            if proxima == '' or proxima.startswith('a)') or proxima.startswith('b)') or proxima.startswith('**Gabarito') or proxima.startswith('###') or proxima.startswith('<!--'):
                # Adiciona $ no final da linha (antes do \n)
                linhas[i] = linhas[i].rstrip('\n').rstrip('\r') + '$\n'
                dentro_math = False
                linha_problema = i + 1
                print(f"    → Adicionado '$' faltante no final da linha {linha_problema}: '{linhas[i].strip()[:100]}...'")
                break
    
    if linha_problema == -1:
        # Fallback: procura a primeira linha com contagem ímpar de $
        acum = 0
        for i, linha in enumerate(linhas):
            cifroes = len(re.findall(r'(?<!\\)\$', linha))
            acum += cifroes
            if cifroes > 0 and cifroes % 2 != 0:
                # Esta linha tem contagem ímpar - provavelmente aqui está o problema
                # Tenta adicionar $ antes do último \n
                linhas[i] = linhas[i].rstrip('\n').rstrip('\r') + '$\n'
                linha_problema = i + 1
                print(f"    → Fallback: Adicionado '$' na linha {linha_problema}: '{linhas[i].strip()[:100]}...'")
                break
    
    with open(caminho, 'w', encoding='utf-8') as f:
        f.writelines(linhas)
    
    # Verificação pós-correção
    with open(caminho, 'r', encoding='utf-8') as f:
        conteudo = f.read()
    novo_total = len(re.findall(r'(?<!\\)\$', conteudo))
    if novo_total % 2 == 0:
        print(f"    ✓ Correção aplicada. Novo total: {novo_total} cifrões (PAR).")
        return True
    else:
        print(f"    ✗ Ainda ímpar ({novo_total}). Pode precisar de correção manual.")
        return False

base = r"C:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\fundamental-2\6-ano\matematica"

arquivos = [
    os.path.join(base, "cap-02-operacoes-algoritmos-naturais", "ebooks", "ef06ma03-exercicios.md"),
    os.path.join(base, "cap-03-divisibilidade-primos", "ebooks", "ef06ma04-ef06ma05-ef06ma06-exercicios.md"),
    os.path.join(base, "cap-12-prismas-piramides-relacoes", "ebooks", "ef06ma17-exercicios.md"),
]

print("=== Correção Automática de LaTeX ===\n")
for arq in arquivos:
    if os.path.exists(arq):
        fix_latex(arq)
    else:
        print(f"  ✗ Arquivo não encontrado: {arq}")
    print()

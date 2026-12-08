"""
Diagnóstico de LaTeX: encontra cifrões ($) desemparelhados em arquivos Markdown.
Relata a linha exata e contexto onde o desemparelhamento ocorre.
"""
import re
import sys
import os

sys.stdout.reconfigure(encoding='utf-8')

def diagnosticar_latex(caminho):
    with open(caminho, 'r', encoding='utf-8') as f:
        conteudo = f.read()
    
    linhas = conteudo.split('\n')
    dentro_math = False
    linha_abertura = -1
    problemas = []
    
    for num_linha, linha in enumerate(linhas, 1):
        # Ignora linhas de comentário HTML
        if linha.strip().startswith('<!--'):
            continue
            
        # Processa caractere por caractere
        i = 0
        while i < len(linha):
            # Pula cifrões escapados
            if i > 0 and linha[i-1] == '\\':
                i += 1
                continue
            
            if linha[i] == '$':
                # Verifica se é $$ (display math)
                if i + 1 < len(linha) and linha[i+1] == '$':
                    if dentro_math:
                        dentro_math = False
                    else:
                        dentro_math = True
                        linha_abertura = num_linha
                    i += 2
                    continue
                else:
                    # Inline math $...$
                    if dentro_math:
                        dentro_math = False
                    else:
                        dentro_math = True
                        linha_abertura = num_linha
            i += 1
        
        # Se no final da linha estamos dentro de math inline, pode ser problema
        # Mas math pode se estender por múltiplas linhas em display mode
    
    # Abordagem alternativa: contar cifrões por "bloco de questão"
    # Mais útil para encontrar o cifrão órfão
    blocos = re.split(r'(### Questão \d+)', conteudo)
    
    print(f"\n=== {os.path.basename(caminho)} ===")
    total_cifroes = len(re.findall(r'(?<!\\)\$', conteudo))
    print(f"Total de cifrões (não-escapados): {total_cifroes} ({'PAR ✓' if total_cifroes % 2 == 0 else 'ÍMPAR ✗'})")
    
    if total_cifroes % 2 != 0:
        # Encontrar em qual questão o problema ocorre
        acumulado = 0
        for i in range(0, len(blocos)):
            cifroes_bloco = len(re.findall(r'(?<!\\)\$', blocos[i]))
            acumulado += cifroes_bloco
            if acumulado % 2 != 0 and cifroes_bloco > 0:
                # Esse bloco tem um cifrão ímpar
                preview = blocos[i][:200].replace('\n', ' ')
                print(f"  → Cifrão ímpar detectado no bloco: '{preview}...'")
                print(f"    Cifrões neste bloco: {cifroes_bloco}")
                
                # Encontra a linha exata dentro do bloco
                linhas_bloco = blocos[i].split('\n')
                acum_linhas = 0
                for j, lb in enumerate(linhas_bloco):
                    cifroes_linha = len(re.findall(r'(?<!\\)\$', lb))
                    acum_linhas += cifroes_linha
                    if acum_linhas % 2 != 0 and cifroes_linha > 0:
                        print(f"    Linha suspeita no bloco (offset {j}): '{lb.strip()[:150]}'")
                        break
                break

# Arquivos para diagnosticar
base = r"C:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\fundamental-2\6-ano\matematica"
arquivos = [
    os.path.join(base, "cap-03-divisibilidade-primos", "ebooks", "ef06ma03-exercicios.md"),
    os.path.join(base, "cap-04-fracoes-parte-todo", "ebooks", "ef06ma04-ef06ma05-ef06ma06-exercicios.md"),
    os.path.join(base, "cap-12-prismas-piramides-relacoes", "ebooks", "ef06ma17-exercicios.md"),
]

for arq in arquivos:
    if os.path.exists(arq):
        diagnosticar_latex(arq)
    else:
        print(f"Arquivo não encontrado: {arq}")

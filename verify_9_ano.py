import os
import glob
import re

def count_words(text):
    return len(re.findall(r'\w+', text))

def check_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    errors = []
    
    # 1. Regras do script validador
    if "Teste seus conhecimentos" in content:
        errors.append("Contém seção de testes")
    if "Gabarito:" in content:
        errors.append("Contém gabarito")
    if "R$" in content:
        errors.append("Contém símbolo R$")
    if "<!-- tipo:" in content:
        errors.append("Contém comentários do gerador de exercícios")

    secoes_obrigatorias = [
        "## Conceitos",
        "## Exemplos",
        "## Erros Comuns",
        "## Conexões Interdisciplinares",
        "## Resumo para Revisão"
    ]
    for secao in secoes_obrigatorias:
        if secao not in content:
            errors.append(f"Falta a seção: {secao}")
            
    # 2. Regras do frontmatter (SKILL.md)
    if not content.startswith("---"):
        errors.append("Falta YAML frontmatter")
    else:
        yaml_part = content.split("---")[1]
        required_yaml_keys = ["nível_dificuldade", "tempo_estimado_de_leitura", "status_de_revisao"]
        for key in required_yaml_keys:
            if f"{key}:" not in yaml_part:
                errors.append(f"Falta a chave YAML: {key}")
                
    # 3. Tamanho / Densidade (1500 a 3500 palavras)
    words = count_words(content)
    if words < 1000:
        errors.append(f"Muito curto: {words} palavras")
    elif words < 1500:
        errors.append(f"Aviso de densidade baixa: {words} palavras")

    return words, errors

def main():
    search_path = os.path.join("content", "fundamental-2", "9-ano", "matematica", "**", "ebooks", "*.md")
    files = glob.glob(search_path, recursive=True)
    
    if not files:
        print("Nenhum e-book encontrado.")
        return

    print(f"Total de e-books encontrados: {len(files)}\n")
    
    all_perfect = True
    total_words = 0
    
    for filepath in sorted(files):
        words, errors = check_file(filepath)
        total_words += words
        basename = os.path.basename(filepath)
        
        if errors:
            all_perfect = False
            print(f"[FALHA] {basename} ({words} palavras):")
            for e in errors:
                print(f"  - {e}")
        else:
            print(f"[OK] {basename} ({words} palavras)")
            
    print(f"\nMédia de palavras por e-book: {total_words // len(files)}")
    if all_perfect:
        print("\nTodos os e-books do 9º ano estão perfeitamente adequados ao validador e às regras da skill!")
    else:
        print("\nAlguns e-books apresentaram infrações.")

if __name__ == "__main__":
    main()

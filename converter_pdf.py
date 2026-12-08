import sys
import os

try:
    import pymupdf4llm
except ImportError:
    print("Erro: A biblioteca 'pymupdf4llm' não está instalada.")
    print("Por favor, instale usando o comando terminal: pip install pymupdf4llm")
    sys.exit(1)

def converter_pdf_para_md(caminho_pdf):
    if not os.path.exists(caminho_pdf):
        print(f"Erro: O arquivo '{caminho_pdf}' não foi encontrado.")
        return

    print(f"Iniciando a extração do arquivo: {caminho_pdf} ...")
    print("Isso pode levar alguns segundos dependendo do tamanho do PDF.")

    try:
        # A extração em markdown diretamente para LLMs
        md_text = pymupdf4llm.to_markdown(caminho_pdf)
        
        # O nome do arquivo de saída
        nome_arquivo_base = os.path.splitext(caminho_pdf)[0]
        caminho_saida_md = f"{nome_arquivo_base}_convertido.md"

        with open(caminho_saida_md, "w", encoding="utf-8") as f:
            f.write(md_text)

        print(f"\nSucesso! O arquivo Markdown foi salvo em:\n-> {caminho_saida_md}")
        
    except Exception as e:
        print(f"Ocorreu um erro durante a conversão: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("\nComo usar:")
        print("  python converter_pdf.py <caminho_do_arquivo.pdf>")
        print("\nExemplo:")
        print("  python converter_pdf.py apostila_matematica.pdf\n")
    else:
        caminho = sys.argv[1]
        converter_pdf_para_md(caminho)

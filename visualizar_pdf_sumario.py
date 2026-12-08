import fitz
import os
import sys

def extract_toc_images(pdf_path, output_dir, start_page=4, end_page=15):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    print(f"Abrindo PDF: {pdf_path}")
    doc = fitz.open(pdf_path)
    
    # Adjust for 0-indexed PyMuPDF if user provides 1-indexed page numbers (assuming the original used literal indices)
    # PyMuPDF is 0-indexed. Original script used doc[i], so it assumed 0-indexed or was just off by one. Let's keep the direct doc[i] for now.
    
    print(f"Extraindo páginas {start_page} a {end_page} como imagens...")
    
    # Evita erro caso end_page seja maior que o pdf
    if end_page >= len(doc):
        end_page = len(doc) - 1
        
    for i in range(start_page, end_page + 1):
        page = doc[i]
        pix = page.get_pixmap(dpi=150) # Resolução boa para leitura
        output_path = os.path.join(output_dir, f'pagina_{i}.png')
        pix.save(output_path)
        print(f"Salvo: {output_path}")
        
    print(f"\nConcluído! Você pode visualizar as imagens do sumário na pasta: {output_dir}")

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print("Uso: python visualizar_pdf_sumario.py <caminho_do_pdf> <pasta_de_saida> [pagina_inicial] [pagina_final]")
        print("Exemplo: python visualizar_pdf_sumario.py livro.pdf sumario_livro 4 15")
        sys.exit(1)
        
    pdf_path = sys.argv[1]
    output_dir = sys.argv[2]
    start_page = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    end_page = int(sys.argv[4]) if len(sys.argv) > 4 else 15
    
    extract_toc_images(pdf_path, output_dir, start_page, end_page)

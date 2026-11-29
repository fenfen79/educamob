import os
import glob
from dotenv import load_dotenv
from supabase.client import Client, create_client
from langchain_community.embeddings import DeepInfraEmbeddings
from langchain_community.vectorstores.supabase import SupabaseVectorStore
from langchain_core.documents import Document

# Carrega variáveis do .env do mobme-api
env_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "services", "mobme-api", ".env"))
load_dotenv(env_path)

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
DEEPINFRA_API_TOKEN = os.getenv("DEEPINFRA_API_TOKEN")

if not DEEPINFRA_API_TOKEN:
    print("ERRO: DEEPINFRA_API_TOKEN não encontrado no .env")
    exit(1)

print("Iniciando Re-Embedding Open-Source com DeepInfra (BAAI/bge-m3)...")

# 1. Configurar Supabase e Embeddings
supabase_client: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
embeddings = DeepInfraEmbeddings(
    model_id="BAAI/bge-m3",
    deepinfra_api_token=DEEPINFRA_API_TOKEN
)
vector_store = SupabaseVectorStore(
    client=supabase_client,
    embedding=embeddings,
    table_name="documents",
    query_name="match_documents"
)

from langchain_text_splitters import RecursiveCharacterTextSplitter

# 2. Ler os arquivos .md da pasta content/ (Ignorar -exercicios.md)
content_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "content"))
md_files = glob.glob(f"{content_dir}/**/*.md", recursive=True)

ebooks = [f for f in md_files if not f.endswith("-exercicios.md")]

print(f"Encontrados {len(ebooks)} arquivos de E-books atômicos.")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=4000,
    chunk_overlap=400,
    separators=["\n\n", "\n", " ", ""]
)

docs_to_insert = []
for file_path in ebooks:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    file_name = os.path.basename(file_path)
    
    # Dividir o documento em chunks menores para evitar limite de 8192 tokens
    chunks = text_splitter.split_text(content)
    
    for i, chunk in enumerate(chunks):
        doc = Document(
            page_content=chunk,
            metadata={"source": file_name, "path": file_path, "chunk": i}
        )
        docs_to_insert.append(doc)

if not docs_to_insert:
    print("Nenhum documento para processar.")
    exit(0)

print(f"Enviando {len(docs_to_insert)} documentos para a API do DeepInfra...")

# Enviar em lotes para não estourar rate limit
batch_size = 10
total_batches = (len(docs_to_insert) + batch_size - 1) // batch_size

for i in range(0, len(docs_to_insert), batch_size):
    batch = docs_to_insert[i:i+batch_size]
    print(f"Processando Lote {i//batch_size + 1}/{total_batches}...")
    vector_store.add_documents(batch)

print("=========================================")
print("RE-EMBEDDING CONCLUÍDO COM SUCESSO! 🚀")
print("=========================================")

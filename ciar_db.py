from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_chroma.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

PASTA_BASE = "base"

def criar_db():
    # 1º passo: carregar os documentos da pasta base
    documentos = carregar_documentos()

    # 2º passo: dividir os documentos em pedaços menores (chunks)
    chunks = dividir_texto(documentos)

    # 3º passo: vetorizar os pedaços (chunks) com o processo de embeddings
    # Ler os textos e transformar em vetores (numeros)
    vetorizar_chunks(chunks)

def carregar_documentos():
    carregador = PyPDFDirectoryLoader(PASTA_BASE, glob="*.pdf")
    documentos = carregador.load()
    return documentos

def dividir_texto(documentos):
    separador = RecursiveCharacterTextSplitter(
        chunk_size=2000,
        chunk_overlap=400,
        length_function=len,
        add_start_index=True,
    )
    chunks = separador.split_documents(documentos)
    print(f"Número de chunks: {len(chunks)}")
    return chunks

def vetorizar_chunks(chunks):
    db = Chroma.from_documents(chunks, OpenAIEmbeddings(), persist_directory="db")

criar_db()
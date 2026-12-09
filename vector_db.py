from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

DB_PATH = "./chroma_langchain_db"
COLLECTION_NAME = "fssai_rag"

embeddings = OllamaEmbeddings(model="nomic-embed-text")


def create_vector_store():
    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=DB_PATH
    )

vector_store = create_vector_store()

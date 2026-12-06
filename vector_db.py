
import os

from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec

from langchain_ollama import OllamaEmbeddings
from langchain_pinecone import PineconeVectorStore


load_dotenv()


# 1. Ollama Embeddings

embeddings = OllamaEmbeddings(
    model="nomic-embed-text",
    base_url="http://127.0.0.1:11434"
)


# 2. Pinecone Connection

api_key = os.getenv("PINECONE_API_KEY")

if not api_key:
    raise ValueError("PINECONE_API_KEY missing from .env")

pc = Pinecone(api_key=api_key)


# 3. Index Configuration

index_name = "developer-quickstart-py"

dimension = len(
    embeddings.embed_query("test")
)


# 4. Create Index if it doesn't exist

if not pc.has_index(index_name):

    pc.create_index(
        name=index_name,
        dimension=dimension,
        metric="cosine",
        spec=ServerlessSpec(
            cloud="aws",
            region="us-east-1"
        )
    )


# 5. Connect to Index

index = pc.Index(index_name)


# 6. Initialize Vector Store

vector_store = PineconeVectorStore(
    embedding=embeddings,
    index=index
)


print("Pinecone vector store initialized!")

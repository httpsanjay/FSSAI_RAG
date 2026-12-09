
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever
from vector_db import vector_store
from ingest import load_documents, split_documents


DENSE_K = 8
BM25_K = 8

DENSE_WEIGHT = 0.5
BM25_WEIGHT = 0.5



print("Loading documents for BM25...")

documents = load_documents("fssai_md")
chunks = split_documents(documents)

print(f"BM25 documents loaded: {len(chunks)}")



dense_retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={
        "k": DENSE_K
    }
)



bm25_retriever = BM25Retriever.from_documents(chunks)
bm25_retriever.k = BM25_K



hybrid_retriever = EnsembleRetriever(
    retrievers=[dense_retriever,bm25_retriever],
    weights=[DENSE_WEIGHT,BM25_WEIGHT]
)


def retrieve_documents(question: str):
    if not question.strip():
        return []
    results = hybrid_retriever.invoke(question)
    return results



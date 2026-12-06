import hashlib
from pathlib import Path
from utils import load_document, split_document
from vector_db import vector_store



BASE_DIR = Path(__file__).resolve().parent
docs_path = BASE_DIR / "fssai_md"

documents = load_document(str(docs_path))
print(f"Total documents loaded: {len(documents)}")


split_documents = split_document(documents,chunk_size=1000,chunk_overlap=200)
print(f"Total chunks created: {len(split_documents)}")



batch_size = 10
total_chunks = len(split_documents)


for i in range(0, total_chunks, batch_size):
    batch = split_documents[i:i + batch_size]
    ids = []

    for doc in batch:
        source = doc.metadata.get("source", "unknown")
        unique_content = f"{source}:{doc.page_content}"
        doc_id = hashlib.sha256(unique_content.encode("utf-8")).hexdigest()
        ids.append(doc_id)
    vector_store.add_documents(documents=batch,ids=ids)

    print(
        f"Indexed {min(i + batch_size, total_chunks)}"
        f"/{total_chunks}"
    )


print("\nDocument indexing completed!")

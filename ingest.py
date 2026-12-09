
from langchain_core.documents import Document
from langchain_text_splitters import MarkdownHeaderTextSplitter,RecursiveCharacterTextSplitter
from vector_db import vector_store, create_vector_store
import os
import hashlib


DOCS_PATH = "fssai_md"

CHUNK_SIZE = 10000
CHUNK_OVERLAP = 5000
BATCH_SIZE = 3

REBUILD_INDEX = False


def load_documents(path: str) -> list[Document]:

    documents = []
    for filename in sorted(os.listdir(path)):
        file_path = os.path.join(path, filename)
        if not filename.endswith(".md"):
            continue
        if not os.path.isfile(file_path):
            continue

        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read().strip()
        if not content:
            print(f"Skipping empty file: {filename}")
            continue

        documents.append(
            Document(
                page_content=content,
                metadata={
                    "source": filename,
                    "document_id": hashlib.sha256(
                        filename.encode()
                    ).hexdigest()[:16]
                }
            )
        )

    return documents



def split_documents(documents):

    header_splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=[
            ("#", "h1"),
            ("##", "h2"),
            ("###", "h3"),
            ("####", "h4"),
        ],
        strip_headers=False
    )

    recursive_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        separators=[
            "\n\n",
            "\n",
            ". ",
            " ",
            ""
        ]
    )

    final_chunks = []

    for document in documents:
        sections = header_splitter.split_text(document.page_content)

        for section in sections:
            section.metadata.update(document.metadata)
            chunks = recursive_splitter.split_documents([section])
            final_chunks.extend(chunks)

    return final_chunks


def create_chunk_id(document, index):

    raw = (
        document.metadata["source"]
        + str(index)
        + document.page_content
    )

    return hashlib.sha256(raw.encode("utf-8")).hexdigest()

def main():

    print("\nLoading documents...")
    documents = load_documents(DOCS_PATH)
    print(f"Loaded documents: {len(documents)}")
    print("\nSplitting documents...")

    chunks = split_documents(documents)
    print(f"Total chunks: {len(chunks)}")

    store = vector_store

    if REBUILD_INDEX:
        print("\nRebuilding Chroma collection...")
        store.delete_collection()
        store = create_vector_store()
    print("\nGenerating embeddings and storing...")

    for start in range(0, len(chunks), BATCH_SIZE):
        batch = chunks[start:start + BATCH_SIZE]
        ids = [
            create_chunk_id(doc, start + i)
            for i, doc in enumerate(batch)
        ]
        store.add_documents(documents=batch,ids=ids)

        print(
            f"Stored {min(start + BATCH_SIZE, len(chunks))}"
            f"/{len(chunks)}"
        )

    print("\nIngestion completed successfully!")


if __name__ == "__main__":
    main()


import os

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_document(docs_path: str) -> list[Document]:
    documents = []

    for file in os.listdir(docs_path):

        if file.lower().endswith(".md"):

            file_path = os.path.join(docs_path, file)

            with open(file_path, "r", encoding="utf-8") as md_file:

                content = md_file.read()

                documents.append(
                    Document(
                        page_content=content,
                        metadata={"source": file}
                    )
                )

    return documents


def split_document(
    documents: list[Document],
    chunk_size: int = 1000,
    chunk_overlap: int = 200
) -> list[Document]:

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    return text_splitter.split_documents(documents)


from langchain.tools import tool

from vector_db import vector_store


@tool(parse_docstring=True)
def search_documentation(query: str) -> str:
    """Search FSSAI documentation for relevant information.

    Args:
        query: Natural language question about FSSAI regulations.

    Returns:
        Relevant documentation chunks with source information.
    """

    # Search Pinecone
    retrieved_docs = vector_store.similarity_search(
        query,
        k=8
    )

    if not retrieved_docs:
        return "No relevant FSSAI documentation found."

    results = []

    for i, doc in enumerate(retrieved_docs, start=1):

        source = doc.metadata.get("source", "Unknown")

        result = f"""
        Document {i}
        Source: {source}

        Content:
        {doc.page_content}
        """

        results.append(result)

    return "\n\n".join(results)

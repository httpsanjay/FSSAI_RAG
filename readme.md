# FSSAI Food Safety Assistant

A question-answering assistant for Indian food safety regulations. Ask a question in plain English and get an answer based on a collection of FSSAI documents.

> **Status:** Working prototype. Retrieval quality and source citations are still being improved.

## What It Does

Ask questions like:

- What information must be printed on a food packet?
- What should I check before buying packaged food?
- Can I reuse cooking oil multiple times?
- What are the food safety requirements for food businesses?

The assistant searches the indexed FSSAI documents, then uses the most relevant passages to write its answer.

## How It Works

```text
FSSAI documents (Markdown)
        ↓
Split into chunks
        ↓
Embed with Nomic Embed Text (Ollama)
        ↓
Store in Pinecone
        ↓
Retrieve relevant chunks for a question
        ↓
Llama 3.1 writes the answer (LangChain + Deep Agents)
```

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Application code |
| LangChain | Retrieval and tool integration |
| Deep Agents | Agent orchestration |
| Ollama | Runs models locally |
| Llama 3.1 | Generates answers |
| Nomic Embed Text | Creates text embeddings |
| Pinecone | Vector search |

## Current Scope

- 200+ FSSAI documents in the knowledge base
- 12,000+ text chunks
- Local embeddings and local answer generation
- Command-line chat interface

*These figures describe the current project and are not performance benchmarks.*

## Getting Started

### Prerequisites

- Python 3.10 or later
- [Ollama](https://ollama.com/) installed and running
- A [Pinecone](https://www.pinecone.io/) account and API key

### Installation

```bash
git clone https://github.com/httpsanjay/FSSAI_RAG.git
cd FSSAI_RAG
python -m venv venv
```

Activate the environment:

```powershell
# Windows PowerShell
.\venv\Scripts\Activate.ps1
```

```bash
# macOS / Linux
source venv/bin/activate
```

Install dependencies and download the models:

```bash
pip install -r requirements.txt
ollama pull llama3.1
ollama pull nomic-embed-text
```

### Configuration

Create a `.env` file in the project root:

```env
PINECONE_API_KEY=your_pinecone_api_key
OPENAI_API_KEY=your_openai_api_key
```

Make sure your Pinecone index name and embedding dimension match the settings in `vector_db.py`. If you change the embedding model, re-index your documents.

### Add Documents and Run

1. Place the FSSAI Markdown files in the `fssai_md/` folder.
2. Run the ingestion script to load, chunk, embed, and store them.
3. Start the assistant:

```bash
python main.py
```

Type `exit` or `quit` to stop.

## Project Structure

```text
├── fssai_md/          # Source documents
├── utils.py           # Document loading and splitting
├── vector_db.py       # Embeddings and Pinecone setup
├── tools.py           # Retrieval tool
├── prompts.py         # Agent instructions
├── agent.py           # Agent setup and chat interface
└── test_retrival.py   # Retrieval experiments
```

## Known Limitation

A high similarity score does not always mean a chunk answers the question. For example, a question about how to file a consumer complaint returned chunks on food recalls, additives, and audits. These were related to food safety but did not explain the complaint process.

## Roadmap

- Better retrieval with MMR, hybrid search, and reranking
- Richer metadata and traceable source citations
- Clear "not enough information" responses when the documents don't cover a question
- More consumer-focused FSSAI content
- Stronger multi-agent workflows

## Disclaimer

This is an educational project and is **not** an official FSSAI service. It does not replace official regulations or professional advice. Please verify important decisions against current FSSAI publications.

## Author

**Sri Sanjay K**, B.Tech Computer Science student, CMR University

[LinkedIn](https://linkedin.com/in/srisanjayk) · [GitHub](https://github.com/httpsanjay)
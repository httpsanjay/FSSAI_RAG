# AI-Powered FSSAI Food Safety Assistant

A Retrieval-Augmented Generation (RAG) application that helps users ask
natural-language questions about food safety regulations in India and
receive answers based on an FSSAI document collection.

The project combines document processing, local embedding generation,
vector search, and a language-model-powered assistant.

> **Project status:** Working prototype under active development.
> Retrieval quality, source attribution, and answer grounding are being
> improved.

## Overview

Users can ask questions such as:

-   What information must be printed on a food packet?
-   What should I check before buying packaged food?
-   Can I reuse cooking oil multiple times?
-   What are the food safety requirements for food businesses?

The application searches the indexed FSSAI documents and uses the
retrieved content as context for generating an answer.

## Architecture

``` text
FSSAI Markdown Documents
          |
          v
  Document Loading
          |
          v
    Text Chunking
          |
          v
 Ollama Embeddings
 (Nomic Embed Text)
          |
          v
   Pinecone Vector DB
          |
          v
  Semantic Retrieval
          |
          v
 LangChain + Deep Agents
   (Ollama / Llama 3.1)
          |
          v
 Answer with source context
```

## Technology Stack

  Technology         Role
  ------------------ --------------------------------------------------
  Python             Application implementation
  LangChain          Document retrieval and tool integration
  Deep Agents        Agent orchestration and subagent experimentation
  Ollama             Local model execution
  Llama 3.1          Language generation
  Nomic Embed Text   Text embedding generation
  Pinecone           Vector storage and similarity search
  Markdown           Source-document format

## Current Implementation

The current project configuration and development results include:

-   A knowledge base containing **200+ FSSAI documents**.
-   More than **12,000 text chunks** generated from the documents.
-   Document chunking using LangChain's
    `RecursiveCharacterTextSplitter`.
-   Local embedding generation using `nomic-embed-text` through Ollama.
-   Pinecone vector storage and semantic similarity search.
-   A LangChain retrieval tool exposed to the AI agent.
-   A conversational assistant using Llama 3.1 through Ollama.
-   Experiments with Deep Agents and subagent workflows.

These figures describe the current project state supplied by the project
author; they are not independent performance benchmarks.

## Project Structure

A typical layout for the current implementation is:

``` text
RAG_Tutorial/
├── fssai_md/          # FSSAI Markdown source documents
├── venv/              # Python virtual environment
├── .env               # Pinecone API key (not committed)
├── utils.py           # Document loading and splitting
├── vector_db.py       # Embeddings and Pinecone setup
├── tools.py           # Document retrieval tool
├── prompts.py         # Agent instructions
├── agent.py           # Deep Agent setup and CLI
└── test_retrival.py   # Retrieval experiments
```

File names may differ depending on your local implementation.

## Prerequisites

-   Python installed on your system.
-   [Ollama](https://ollama.com/) installed and running.
-   A Pinecone account and API key.
-   The FSSAI Markdown documents placed in the configured source
    directory.

## Setup

### 1. Clone the repository

``` bash
git clone <YOUR_REPOSITORY_URL>
cd <YOUR_PROJECT_DIRECTORY>
```

Replace the placeholders with your repository URL and directory name.

### 2. Create and activate a virtual environment

**Windows PowerShell**

``` powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

Install the packages used by your implementation:

``` powershell
pip install langchain langchain-core langchain-text-splitters langchain-ollama langchain-pinecone pinecone python-dotenv deepagents
```

For a reproducible setup, pin and maintain the exact package versions in
a `requirements.txt` file.

### 4. Start Ollama and download the models

``` powershell
ollama pull llama3.1
ollama pull nomic-embed-text
```

Make sure the Ollama service is available at:

``` text
http://127.0.0.1:11434
```

The two models have different responsibilities:

-   `llama3.1` generates natural-language answers.
-   `nomic-embed-text` converts text into embeddings for retrieval.

### 5. Configure environment variables

Create a `.env` file in the project root:

``` env
PINECONE_API_KEY=your_pinecone_api_key
```

Do not commit your real API key. Add `.env` to `.gitignore`.

### 6. Configure the Pinecone index

Set the index name, cloud provider, region, and embedding dimension
consistently with your `vector_db.py` implementation.

The embedding model used for indexing and querying must be the same. If
you change embedding models, re-embed and re-index the collection.

### 7. Add the FSSAI documents

Place your Markdown documents in the configured directory, such as:

``` text
fssai_md/
```

Run your ingestion script to load, split, embed, and store the
documents. Use the actual ingestion entry point in your project.

### 8. Run the assistant

``` powershell
python agent.py
```

Ask a food-safety question in the terminal. Enter `exit` or `quit` to
stop the conversation.

## Retrieval and Evaluation

The retrieval tool currently uses Pinecone similarity search to find
relevant document chunks.

During testing, an important limitation was observed:

**A high similarity score does not guarantee that a retrieved chunk
answers the user's question.**

For example, a question about how a consumer can complain about unsafe
food retrieved chunks about food recalls, food additives, imports, and
food safety audits. These documents were semantically related to food
safety but did not necessarily explain the consumer complaint process.

This highlights why RAG systems need more than vector similarity search.

### Current improvement areas

-   Evaluate retrieved chunks against the user's actual intent.
-   Improve document metadata, including source, section, and chunk
    identifiers.
-   Experiment with Maximum Marginal Relevance (MMR).
-   Evaluate hybrid keyword and semantic retrieval.
-   Explore reranking to improve the order of retrieved results.
-   Add stronger evidence-grounding and insufficient-evidence handling.
-   Expand the knowledge base with relevant official consumer-facing
    FSSAI material.

These are development areas, not claims that all of these features are
already implemented.

## Responsible Use

This project is an educational prototype for exploring document-based
question answering.

-   It is not an official FSSAI service.
-   It does not replace official regulations, legal advice, or guidance
    from food safety authorities.
-   Regulations may change; users should verify important decisions
    against current official FSSAI publications.
-   The assistant should clearly indicate when the indexed documents do
    not provide enough evidence to answer a question.

## Future Work

-   Improve retrieval precision and relevance.
-   Add richer document metadata and traceable citations.
-   Evaluate MMR, hybrid search, and reranking.
-   Improve answer verification and refusal when evidence is
    insufficient.
-   Expand consumer-oriented food safety coverage.
-   Strengthen and evaluate multi-agent workflows.

## Learning Outcomes

This project provides hands-on experience with:

-   Building a document ingestion pipeline.
-   Text chunking and embedding generation.
-   Vector databases and semantic retrieval.
-   Connecting local language models to RAG applications.
-   Tool-based AI agents and agent orchestration.
-   Evaluating retrieval failures and grounding generated answers.

## Author

**Your Name**

AI / ML and Software Development Learner

Add your GitHub and LinkedIn profile links here.

------------------------------------------------------------------------

*Learning. Building. Improving.*

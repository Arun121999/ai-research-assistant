# AI Research Assistant

A local AI-powered research assistant that uses **Retrieval-Augmented Generation (RAG)** to answer questions from multiple PDF documents.

The application combines local Large Language Models (LLMs), semantic search, text embeddings and ChromaDB to retrieve relevant information and generate context-grounded answers with source and page references.

## Architecture

![AI Research Assistant - RAG Architecture](docs/images/rag-architecture.png)

**Project Status:** Core RAG pipeline implemented. API and UI enhancements planned.

## Key Features

- **PDF Processing:** Extract text and metadata from PDF documents.
- **Text Chunking:** Divide documents into smaller, meaningful sections for retrieval.
- **Embeddings:** Generate semantic embeddings using Ollama and Nomic Embed Text.
- **Vector Database:** Store and persist document embeddings using ChromaDB.
- **Semantic Search:** Retrieve relevant document chunks based on question meaning.
- **RAG Pipeline:** Generate answers using retrieved document context.
- **Source References:** Return source filenames and page numbers with answers.
- **Multi-document Support:** Ingest and search multiple PDF documents through one reusable pipeline.
- **Cross-document Question Answering:** Answer questions using information retrieved from different documents.
- **Evaluation Framework:** Evaluate retrieval, answer keyword coverage and correct abstention.

## Architecture

The project follows this RAG workflow:

```text
              PDF Documents
                    |
                    v
             Document Loader
                    |
                    v
               Text Chunking
                    |
                    v
             Embedding Model
             (Ollama / Nomic)
                    |
                    v
             ChromaDB Storage
                    |
                    |
              USER QUESTION
                    |
                    v
             Query Embedding
                    |
                    v
             Semantic Retrieval
                    |
                    v
           Relevant Document Chunks
                    |
                    v
             Context Construction
                    |
                    v
              LLM (Llama 3.2)
                    |
                    v
             Generated Answer
                    |
                    v
          Answer + Source References
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core application development |
| Ollama | Local LLM and embedding execution |
| Llama 3.2 | Answer generation |
| Nomic Embed Text | Text embeddings |
| ChromaDB | Persistent vector database |
| PyPDF | PDF text extraction |
| Requests | Ollama API communication |
| Python-dotenv | Environment configuration |
| Git & GitHub | Version control |

## Project Structure

```text
ai-research-assistant/
|
├── app/
│   ├── core/
│   │   └── config.py
│   │
│   ├── services/
│   │   ├── document_loader.py
│   │   ├── chunking.py
│   │   ├── embeddings.py
│   │   ├── vector_store.py
│   │   ├── retriever.py
│   │   ├── rag_pipeline.py
│   │   └── ingest_documents.py
│   │
│   └── evaluation/
│       ├── evaluation_dataset.py
│       ├── evaluator.py
│       └── run_evaluation.py
│
├── data/
│   └── PDF documents
│
├── chroma_db/
│   └── Persistent vector database
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

*Note: ChromaDB creates its persistent storage directory when the application runs. Test scripts are also available in the services directory.*

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Arun121999/ai-research-assistant.git

cd ai-research-assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create your local environment file:

```powershell
Copy-Item .env.example .env
```

The `.env.example` file contains the default configuration:

```env
OLLAMA_BASE_URL=http://localhost:11434

LLM_MODEL=llama3.2

EMBEDDING_MODEL=nomic-embed-text

CHROMA_PERSIST_DIRECTORY=./chroma_db

COLLECTION_NAME=research_documents
```

### 5. Install and configure Ollama

Install Ollama:

https://ollama.com/

Download the required models:

```bash
ollama pull llama3.2
ollama pull nomic-embed-text
```

Ensure the Ollama service is running before using the application.

### 6. Add PDF documents

Place your PDF files inside the `data/` directory.

The ingestion pipeline processes all PDF files in that directory.

### 7. Ingest documents

Run:

```bash
python -m app.services.ingest_documents
```

This process:

1. Loads all PDF documents.
2. Extracts text and metadata.
3. Splits documents into chunks.
4. Generates embeddings.
5. Stores chunks and embeddings in ChromaDB.
6. Displays an ingestion summary.

### 8. Generate an answer

The RAG pipeline can be called directly from Python:

```python
from app.services.rag_pipeline import generate_answer

result = generate_answer(
    "What is Retrieval-Augmented Generation?"
)

print("Answer:")
print(result["answer"])

print("\nSources:")

for source in result["sources"]:
    print(source["source"], "| Page", source["page"])
```

The pipeline retrieves relevant chunks, constructs context and sends the prompt to the local LLM.

### 9. Run RAG evaluation

Execute:

```bash
python -m app.evaluation.run_evaluation
```

The evaluation framework checks:

- Expected document source retrieval.
- Retrieval keyword coverage.
- Answer keyword coverage.
- Correct abstention when information is unavailable.

## Evaluation Results

The current evaluation dataset contains seven test questions:

- Six answerable questions.
- One unanswerable question.

Latest evaluation results:

| Metric | Result |
|---|---:|
| Total Questions | 7 |
| Average Source Retrieval Hit | 1.00 |
| Average Retrieval Keyword Coverage | 0.94 |
| Average Answer Keyword Coverage | 0.89 |
| Correct Abstentions | 1/1 |

These results are from a small, curated evaluation dataset and represent preliminary project testing, not a production-level quality benchmark.

## Current Limitations

- Documents are currently added through the local `data/` directory.
- The application does not yet have a web-based upload interface.
- No REST API is currently implemented.
- Evaluation uses keyword-based metrics and source-level retrieval checks rather than comprehensive semantic evaluation.
- The application currently runs locally using Ollama.

## Future Enhancements

- [ ] FastAPI backend and REST endpoints.
- [ ] Streamlit user interface.
- [ ] Interactive PDF document upload.
- [ ] Advanced retrieval and reranking.
- [ ] Improved semantic evaluation.
- [ ] Expanded automated test coverage.
- [ ] Docker-based deployment.
- [ ] Production-ready application monitoring.

## Learning Objectives

This project demonstrates practical AI Engineering concepts:

- Large Language Models (LLMs).
- Retrieval-Augmented Generation (RAG).
- Embeddings and semantic search.
- Vector databases.
- Document processing and chunking.
- Prompt engineering.
- Context-grounded generation.
- Multi-document retrieval.
- LLM evaluation.
- Python application architecture.
- Local AI model integration.

## Author

Developed as a hands-on AI Engineering portfolio project.

**GitHub:** https://github.com/Arun121999

---

*Built with Python, Ollama, ChromaDB and Retrieval-Augmented Generation.*
# AI Research Assistant

An AI-powered research assistant that allows users to upload PDF documents and ask questions about their content using Retrieval-Augmented Generation (RAG).

The project uses local Large Language Models (LLMs), semantic search, embeddings, and a vector database to generate context-aware answers grounded in uploaded documents.

**Project Status:** 🚧 Under Development

## Features

Planned features include:

- PDF document loading and text extraction.
- Intelligent text chunking.
- Semantic embeddings using Ollama.
- Vector storage and retrieval with ChromaDB.
- Context-aware question answering using RAG.
- Source and page references for answers.
- Support for multiple PDF documents.
- REST API using FastAPI.
- Interactive interface using Streamlit.
- Automated testing and evaluation.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Ollama | Local LLM execution |
| Llama 3.2 | Language model |
| Nomic Embed Text | Text embeddings |
| ChromaDB | Vector database |
| PyPDF | PDF text extraction |
| Requests | API communication |
| FastAPI | Backend API (planned) |
| Streamlit | User interface (planned) |
| Pytest | Automated testing (planned) |
| Git & GitHub | Version control |

## Project Structure

```text
ai-research-assistant/
│
├── app/
│   ├── core/
│   ├── services/
│   ├── utils/
│   └── __init__.py
│
├── tests/
├── data/
├── docs/
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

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

Activate on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install and configure Ollama

Install Ollama from:

https://ollama.com/

Pull the required models:

```bash
ollama pull llama3.2
ollama pull nomic-embed-text
```

### 5. Run the application

Application entry point and run instructions will be added as development progresses.

## Development Roadmap

- [x] Initialize project structure.
- [x] Configure Python virtual environment.
- [x] Install initial dependencies.
- [ ] Implement PDF document processing.
- [ ] Implement text chunking.
- [ ] Integrate Ollama embeddings.
- [ ] Implement ChromaDB vector storage.
- [ ] Build the RAG pipeline.
- [ ] Add source citations.
- [ ] Add FastAPI backend.
- [ ] Build Streamlit interface.
- [ ] Add automated tests and evaluation.
- [ ] Document architecture and deployment.

## Learning Objectives

This project demonstrates practical AI Engineering concepts:

- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)
- Embeddings and semantic search
- Vector databases
- Prompt engineering
- AI application development
- API integration
- Testing and software engineering practices

## Author

Developed as a hands-on AI Engineering portfolio project.

**GitHub:** https://github.com/Arun121999

---

*This project is actively being developed and improved as new AI Engineering capabilities are implemented.*
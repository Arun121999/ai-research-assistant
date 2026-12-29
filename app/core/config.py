import os
from pathlib import Path
from dotenv import load_dotenv

# Find the project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Load environment variables
load_dotenv(BASE_DIR / ".env")

# ollama configuration
OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)


# Model configuration
LLM_MODEL = os.getenv("LLM_MODEL", "llama3.2")


EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "nomic-embed-text"
)


# ChromaDB configuration
CHROMA_PATH = Path(
    os.getenv("CHROMA_PERSIST_DIRECTORY", "./chroma_db")
)


if not CHROMA_PATH.is_absolute():
    CHROMA_PATH = BASE_DIR / CHROMA_PATH

COLLECTION_NAME = os.getenv(
    "COLLECTION_NAME",
    "research_documents"
)

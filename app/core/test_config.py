from app.core.config import (
    BASE_DIR,
    OLLAMA_BASE_URL,
    LLM_MODEL,
    EMBEDDING_MODEL,
    CHROMA_PATH,
    COLLECTION_NAME
)


print("Project Configuration Loaded Successfully!")
print("Project Root:", BASE_DIR)
print("Ollama URL:", OLLAMA_BASE_URL)
print("LLM Model:", LLM_MODEL)
print("Embedding Model:", EMBEDDING_MODEL)
print("ChromaDB Path:", CHROMA_PATH)
print("Collection:", COLLECTION_NAME)
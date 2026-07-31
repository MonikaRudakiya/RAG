import os

# project information
PROJECT_NAME = "RAG"
VERSION = "0.0.1"

# upload folder
UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", "uploads")

# chromaDB
CHROMA_DB_PATH = os.getenv("CHROMA_DB_PATH", "chroma_db")
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "documents")

# ollama models
OLLAMA_CHAT_MODEL = os.getenv("OLLAMA_CHAT_MODEL", "gemma4:e4b")
OLLAMA_EMBEDDING_MODEL = os.getenv("OLLAMA_EMBEDDING_MODEL", "nomic-embed-text-v2-moe")

# chunking settings
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "500"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "100"))
RETRIEVAL_RESULTS = int(os.getenv("RETRIEVAL_RESULTS", "3"))

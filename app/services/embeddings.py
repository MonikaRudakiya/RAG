from langchain_ollama import OllamaEmbeddings
from app.config import settings

embedding_model = OllamaEmbeddings(
    model=settings.OLLAMA_EMBEDDING_MODEL
)


def generate_embedding(text: str):
    embedding = embedding_model.embed_query(text)
    return embedding

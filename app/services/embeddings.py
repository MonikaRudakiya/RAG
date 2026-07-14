from langchain_ollama import OllamaEmbeddings

embedding_model = OllamaEmbeddings(

    model="nomic-embed-text-v2-moe"
)
def generate_embedding(text:str):
    embedding = embedding_model.embed_query(text)
    return embedding


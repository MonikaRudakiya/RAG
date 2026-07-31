import uuid

import chromadb
from app.config import settings

client = chromadb.PersistentClient(path=settings.CHROMA_DB_PATH)

collection = client.get_or_create_collection(name=settings.COLLECTION_NAME)


# Function to store chunks in chromadb
def store_chunks(chunks, source: str):
    for i, chunk in enumerate(chunks):
        from app.services.embeddings import generate_embedding

        # generate embedding
        embedding = generate_embedding(chunk)
        collection.add(
            ids=[f"{source}-{i}-{uuid.uuid4()}"],
            documents=[chunk],
            embeddings=[embedding],
            metadatas=[{"source": source, "chunk_index": i}]
        )
    print("Chunks stored successfully")


def search_chunks(query_embedding):
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=settings.RETRIEVAL_RESULTS
    )
    return results

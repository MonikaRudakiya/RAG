import chromadb
from app.services.embeddings import generate_embedding

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(name="rag_collection")
#Function to store chunks in chromadb
def \
        store_chunks(chunks):

    for i, chunk in enumerate(chunks):

        #generate embedding
        embedding = generate_embedding(chunk)
        collection.add(
            ids = [str(i)],
            documents=[chunk],
            embeddings = [embedding]
        )
    print("Chunks stored successfully")

def search_chunks(query_embedding):
    results = collection.query(
        query_embeddings= [query_embedding],
        n_results=3
    )
    return results
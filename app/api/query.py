from fastapi import APIRouter

from app.services.embeddings import generate_embedding
from app.services.vector_store import search_chunks
from app.services.llm import generate_answer

from app.models.request import QueryRequest
from app.models.response import QueryResponse

router = APIRouter()

@router.post("/query", response_model=QueryResponse)
async def query(request: QueryRequest):

    #Generate embeddings for user question
    query_embedding = generate_embedding(request.question)
    results = search_chunks(query_embedding)
    print(results)

    # get retrieved documents
    documents = results.get("documents", [[]])[0]
    if not documents:
        return QueryResponse(
            question=request.question,
            answer="No relevant documents found. Please upload a PDF first."
        )

    # combine all documents into one context
    context = "\n\n".join(documents)

    # Generate final answer
    answer = generate_answer(context, request.question)

    return QueryResponse(
        question=request.question,
        answer=answer
    )

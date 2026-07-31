from langchain_ollama import ChatOllama
from app.config import settings

llm = ChatOllama(
    model=settings.OLLAMA_CHAT_MODEL
)


def generate_answer(context: str, question: str):
    prompt = f"""You are a helpful AI assistant.
Answer the question using only the provided context. If the answer is not present in the context, say that you do not know.
    
    Context:
    {context}
    
    Question:
    {question}
    
    Answer:
    """
    response = llm.invoke(prompt)
    return response.content




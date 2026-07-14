from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="gemma4:e4b"
)

def generate_answer(context, question):

    prompt=f"""you are a helpful AI Assistant.
    
    Context:
    {context}
    
    Question:
    {question}
    
    Answer:
    """
    response = llm.invoke(prompt)
    return response.content





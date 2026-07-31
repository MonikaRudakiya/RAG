from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.config import settings


# Function to split text into chunks
def create_chunks(text: str):
    # create text splitter object
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.CHUNK_SIZE,
        chunk_overlap=settings.CHUNK_OVERLAP
    )
    # split text into chunks
    chunks = text_splitter.split_text(text)
    return chunks

from langchain_text_splitters import RecursiveCharacterTextSplitter

#Function to split text into chunks
def create_chunks(text):

    #create text splitter object
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size= 500,
        chunk_overlap= 100
    )
    #split text into chunks
    chunks = text_splitter.split_text(text)
    return chunks
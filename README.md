# RAG PDF Question Answering API

This is a Retrieval-Augmented Generation (RAG) application built with FastAPI. It lets users upload PDF files, stores the document content in ChromaDB as embeddings, and answers questions using retrieved context from the uploaded documents.

## Features

- Upload PDF documents through a FastAPI endpoint
- Extract PDF text using `pypdf`
- Split document text into overlapping chunks using LangChain text splitters
- Generate embeddings with Ollama
- Store and search document chunks in ChromaDB
- Generate context-aware answers using ChatOllama
- Run locally with Uvicorn or through Docker Compose

## Tech Stack

- Python
- FastAPI
- LangChain
- Ollama
- ChromaDB
- pypdf
- Pydantic
- Docker

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Welcome endpoint |
| GET | `/health` | Health check endpoint |
| POST | `/upload` | Upload a PDF and store its chunks |
| POST | `/query` | Ask a question based on uploaded PDFs |

## Local Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Make sure Ollama is running and the required models are available:

```bash
ollama pull gemma4:e4b
ollama pull nomic-embed-text-v2-moe
```

4. Start the API:

```bash
uvicorn app.main:app --reload
```

The API will run at:

```text
http://127.0.0.1:8000
```

## Docker Setup

```bash
docker compose up --build
```

## Example Query Request

```json
{
  "question": "What is this document about?"
}
```

## Environment Variables

| Variable | Default |
| --- | --- |
| `UPLOAD_FOLDER` | `uploads` |
| `CHROMA_DB_PATH` | `chroma_db` |
| `COLLECTION_NAME` | `documents` |
| `OLLAMA_CHAT_MODEL` | `gemma4:e4b` |
| `OLLAMA_EMBEDDING_MODEL` | `nomic-embed-text-v2-moe` |
| `CHUNK_SIZE` | `500` |
| `CHUNK_OVERLAP` | `100` |
| `RETRIEVAL_RESULTS` | `3` |

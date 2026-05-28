# DocMind

DocMind is a lightweight document question-answering app built with FastAPI, Qdrant in-memory vector store, Sentence Transformers embeddings, and LiteLLM completion.

## What it does

- Upload PDF or TXT files via the browser UI
- Extracts text, chunks it, and stores embeddings in an in-memory Qdrant collection
- Answers questions by retrieving relevant document chunks and streaming an LLM response
- Supports querying all uploaded documents or a selected document

## Requirements

- Python 3.9+
- `pip`
- Internet access for LLM API calls and model downloads

## Installation

```bash
cd docmind
python -m pip install -r requirements.txt
```

## Environment

Create a `.env` file in the project root with the model and API key configuration.

Example:

```env
LITELLM_MODEL=groq/llama-3.1-8b-instant
GROQ_API_KEY=your_groq_api_key_here
```

If you use another provider, set the corresponding environment variables for that provider.

## Run

Start the API server from the project root:

```bash
uvicorn backend.main:app --port 8000 --host 0.0.0.0
```

Open the app in a browser:

```text
http://localhost:8000
```

## Usage

1. Upload a `.pdf` or `.txt` file using the upload area
2. Wait for indexing to finish
3. Select a document or keep `all documents`
4. Ask a question in the chat box
5. Receive a streamed answer with source citations

## Notes

- The app uses an in-memory Qdrant collection, so uploaded documents are lost when the server restarts.
- The embedding model is loaded on first use and may take a moment to download.
- The frontend is served from `frontend/index.html` by `backend.main`.
- Supported file formats: PDF and plain text.

## Project structure

- `backend/main.py` — FastAPI server and API endpoints
- `backend/ingest.py` — document extraction, chunking, and embedding
- `backend/vector_store.py` — in-memory Qdrant storage and retrieval
- `backend/rag.py` — RAG prompt building and LLM streaming
- `frontend/index.html` — web UI for upload and chat
- `requirements.txt` — Python dependencies

# DocMind — Architecture

## Project Structure
```
docmind/
├── backend/
│   ├── __init__.py
│   ├── main.py          # FastAPI app + all routes
│   ├── ingest.py        # Text extraction + chunking + embedding
│   ├── rag.py           # Retrieval + LiteLLM generation + streaming
│   └── vector_store.py  # Qdrant client wrapper
├── frontend/
│   └── index.html       # Full React UI (single file, CDN)
├── spec/                # Project documentation
├── requirements.txt
├── .env                 # Secret keys (never commit)
├── .env.example         # Safe template to commit
└── .gitignore
```

## Request Flow

### Upload Flow
```
User uploads file
    → POST /upload
    → ingest.py: extract text (PDF or TXT)
    → ingest.py: chunk into 500-word pieces (50-word overlap)
    → ingest.py: embed each chunk via sentence-transformers
    → vector_store.py: store chunks + vectors in Qdrant
    → return { doc_id, filename, chunks }
```

### Query Flow
```
User asks question
    → POST /query
    → ingest.py: embed the question
    → vector_store.py: cosine search → top 5 chunks
    → rag.py: build prompt (system + context + question)
    → LiteLLM: stream response tokens
    → SSE: tokens streamed to frontend in real time
    → append __SOURCES__ at end
```

## API Routes
| Method | Path        | Description                        |
|--------|-------------|------------------------------------|
| GET    | /           | Serve frontend (index.html)        |
| POST   | /upload     | Upload PDF/TXT → chunk → embed     |
| POST   | /query      | Question → retrieve → stream (SSE) |
| GET    | /documents  | List all uploaded documents        |
| GET    | /health     | Server + model status              |

## Embedding Model
- Model: `all-MiniLM-L6-v2` (sentence-transformers)
- Dimensions: 384
- Downloaded automatically on first run (~90MB)
- Runs fully locally, no API key needed

## Chunking Strategy
- Chunk size: 500 words
- Overlap: 50 words
- Minimum chunk length: 20 characters (filters empty chunks)
- Retrieval: top 5 chunks by cosine similarity

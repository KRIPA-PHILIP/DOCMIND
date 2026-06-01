from __future__ import annotations
import io
import uuid
from sentence_transformers import SentenceTransformer
import PyPDF2
from backend.vectorstore.qdrant_store import store_chunks

_model = None

def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model


def extract_text(filename, content):
    if filename.lower().endswith(".pdf"):
        reader = PyPDF2.PdfReader(io.BytesIO(content))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    return content.decode("utf-8", errors="ignore")


def chunk_text(text, size=500, overlap=50):
    words = text.split()
    chunks, i = [], 0
    while i < len(words):
        chunks.append(" ".join(words[i: i + size]))
        i += size - overlap
    return [c for c in chunks if len(c.strip()) > 20]


def ingest(filename, content):
    doc_id = str(uuid.uuid4())
    text = extract_text(filename, content)
    chunks = chunk_text(text)
    if not chunks:
        raise ValueError("No text found in document.")
    model = get_model()
    vectors = model.encode(chunks, show_progress_bar=False).tolist()
    payload = [{"text": c, "doc_id": doc_id, "filename": filename, "source": filename} for c in chunks]
    store_chunks(payload, vectors)
    return {"doc_id": doc_id, "filename": filename, "chunks": len(chunks)}


def embed_query(question):
    return get_model().encode([question])[0].tolist()

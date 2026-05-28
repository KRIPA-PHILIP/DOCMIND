from __future__ import annotations
import os
from litellm import completion
from backend.ingest import embed_query
from backend.vector_store import search

MODEL = os.getenv("LITELLM_MODEL", "gpt-4o-mini")

SYSTEM = """You are a helpful assistant that answers questions based on provided document context.
Answer clearly and concisely using only the context given.
If the answer isn't in the context, say so honestly."""


def build_prompt(question, chunks):
    context = "\n\n---\n\n".join(f"[{c['source']}]\n{c['text']}" for c in chunks)
    return [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
    ]


def stream_answer(question, doc_id=None):
    vec = embed_query(question)
    chunks = search(vec, doc_id=doc_id, top_k=5)
    if not chunks:
        yield "No relevant documents found. Please upload a document first."
        return
    messages = build_prompt(question, chunks)
    response = completion(model=MODEL, messages=messages, stream=True)
    for chunk in response:
        token = chunk.choices[0].delta.content
        if token:
            yield token
    sources = list({c["source"] for c in chunks})
    yield f"\n\n__SOURCES__:{','.join(sources)}"

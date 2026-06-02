from __future__ import annotations

import os
from litellm import completion

from backend.guardrails.guardrails import is_safe_query
from backend.retrieval.retriever import retrieve
from backend.compression.compressor import compress_chunks
from backend.history.chat_history import save_chat

from backend.memory.query_context import (
    save_question,
    get_history
)

from backend.memory.query_rewriter import (
    rewrite_question
)

MODEL = os.getenv(
    "LITELLM_MODEL",
    "groq/llama-3.1-8b-instant"
)

SYSTEM = """
You are a helpful assistant that answers questions based on provided document context.

Rules:
1. Use only the retrieved document context.
2. Do not make up information.
3. If the answer is not present in the context, clearly say so.
4. Answer clearly and concisely.
"""


def build_prompt(question, chunks):
    context = "\n\n---\n\n".join(
        f"[{c['source']}]\n{c['text']}"
        for c in chunks
    )

    print(f"\nPROMPT SIZE: {len(context)} characters")

    return [
        {
            "role": "system",
            "content": SYSTEM
        },
        {
            "role": "user",
            "content": (
                f"Context:\n{context}\n\n"
                f"Question: {question}"
            )
        }
    ]


def stream_answer(
    question,
    doc_id=None,
    session_id="default"
):
    # Get conversation history
    history = get_history(session_id)

    # Rewrite follow-up question
    rewritten_question = rewrite_question(
        question,
        history
    )

    print(f"\nOriginal Question: {question}")
    print(f"Rewritten Question: {rewritten_question}")

    # Save current question
    save_question(
        session_id,
        question
    )

    # Guardrail check
    if not is_safe_query(question):
        yield "I can only answer questions related to the uploaded documents."
        return

    # Retrieve chunks
    chunks = retrieve(
        rewritten_question,
        doc_id
    )

    if not chunks:
        yield "No relevant documents found. Please upload a document first."
        return

    print("\n===== BEFORE COMPRESSION =====")
    for i, chunk in enumerate(chunks, start=1):
        print(f"Chunk {i}: {len(chunk['text'])} chars")

    # Compress chunks
    chunks = compress_chunks(chunks)

    print("\n===== AFTER COMPRESSION =====")
    for i, chunk in enumerate(chunks, start=1):
        print(f"Chunk {i}: {len(chunk['text'])} chars")

    # Build prompt
    messages = build_prompt(
        rewritten_question,
        chunks
    )

    print(f"\nMODEL = {MODEL}")
    print("Calling LLM...")

    response = completion(
        model=MODEL,
        messages=messages,
        stream=True
    )

    full_answer = ""

    for chunk in response:
        token = chunk.choices[0].delta.content

        if token:
            full_answer += token
            yield token

    print("LLM Response Complete")

    # Save chat history
    save_chat(
        session_id,
        question,
        full_answer
    )

    # Send sources
    sources = list(
        {c["source"] for c in chunks}
    )

    yield f"\n\n__SOURCES__:{','.join(sources)}"
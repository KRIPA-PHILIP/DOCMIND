from backend.ingestion.ingest import embed_query
from backend.vectorstore.qdrant_store import search
from backend.retrieval.reranker import rerank


def retrieve(question, doc_id=None):

    vec = embed_query(question)

    chunks = search(
        vec,
        doc_id=doc_id,
        top_k=20
    )

    print("\n========== BEFORE RERANK ==========")

    for i, chunk in enumerate(chunks):
        print(f"{i+1}. Score={chunk.get('score', 'NA')}")
        print(chunk["text"][:150])
        print("-" * 50)

    reranked_chunks = rerank(
        question,
        chunks
    )

    print("\n========== AFTER RERANK ==========")

    for i, chunk in enumerate(reranked_chunks[:5]):
        print(f"{i+1}.")
        print(chunk["text"][:150])
        print("-" * 50)

    return reranked_chunks[:5]
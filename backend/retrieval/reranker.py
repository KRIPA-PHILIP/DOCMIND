from sentence_transformers import CrossEncoder

_reranker = None

def get_reranker():
    global _reranker

    if _reranker is None:
        _reranker = CrossEncoder(
            "cross-encoder/ms-marco-MiniLM-L-6-v2"
        )

    return _reranker

def rerank(question, chunks):

    if not chunks:
        return []

    model = get_reranker()

    pairs = [
        (question, c["text"])
        for c in chunks
    ]

    scores = model.predict(pairs)

    ranked = sorted(
        zip(chunks, scores),
        key=lambda x: x[1],
        reverse=True
    )

    print("\n===== RERANKER SCORES =====")

    for chunk, score in ranked[:10]:
        print(f"Score: {score:.4f}")
        print(chunk["text"][:120])
        print("-" * 50)

    return [c for c, _ in ranked]
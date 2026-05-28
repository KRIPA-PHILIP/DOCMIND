from typing import Optional, List
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct, Filter, FieldCondition, MatchValue
import uuid

COLLECTION = "documents"
DIM = 384

client = QdrantClient(":memory:")


def ensure_collection():
    try:
        client.get_collection(COLLECTION)
    except Exception:
        client.create_collection(
            COLLECTION,
            vectors_config=VectorParams(size=DIM, distance=Distance.COSINE),
        )


def store_chunks(chunks, vectors):
    ensure_collection()
    points = [
        PointStruct(id=uuid.uuid4(), vector=vec, payload=chunk)
        for chunk, vec in zip(chunks, vectors)
    ]
    client.upsert(COLLECTION, points)
    # Verify storage
    count = client.count(COLLECTION).count
    print(f"[vector_store] stored {len(points)} chunks, total in collection: {count}")


def search(query_vector, doc_id=None, top_k=5):
    ensure_collection()

    # Debug: check how many points exist
    count = client.count(COLLECTION).count
    print(f"[vector_store] search called, collection has {count} points, doc_id={doc_id}")

    if count == 0:
        return []

    filt = None
    if doc_id:
        filt = Filter(must=[FieldCondition(key="doc_id", match=MatchValue(value=doc_id))])

    try:
        # Try newer API first (qdrant-client v1.7+)
        results = client.query_points(
            collection_name=COLLECTION,
            query=query_vector,
            query_filter=filt,
            limit=top_k,
        ).points
    except AttributeError:
        # Fallback to older API
        results = client.search(
            collection_name=COLLECTION,
            query_vector=query_vector,
            query_filter=filt,
            limit=top_k,
        )

    print(f"[vector_store] search returned {len(results)} results")
    return [{"text": r.payload["text"], "source": r.payload.get("source", ""), "score": r.score} for r in results]


def list_docs():
    ensure_collection()
    seen, docs = set(), []
    scroll_result = client.scroll(COLLECTION, limit=1000, with_payload=True)
    points = scroll_result[0]
    for point in points:
        did = point.payload.get("doc_id")
        if did and did not in seen:
            seen.add(did)
            docs.append({"doc_id": did, "filename": point.payload.get("filename", did)})
    return docs

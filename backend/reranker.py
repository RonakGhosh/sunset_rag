from sentence_transformers import CrossEncoder


reranker_model = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)


def rerank_chunks(query, chunks, top_k=5):

    pairs = []

    for chunk in chunks:

        pairs.append(
            [query, chunk["text"]]
        )

    scores = reranker_model.predict(pairs)

    scored_chunks = []

    for chunk, score in zip(chunks, scores):

        scored_chunks.append({
            "text": chunk["text"],
            "score": float(score)
        })

    scored_chunks = sorted(
        scored_chunks,
        key=lambda x: x["score"],
        reverse=True
    )

    final_chunks = []

    for idx, chunk in enumerate(scored_chunks[:top_k]):

        final_chunks.append({
            "citation_id": idx + 1,
            "text": chunk["text"]
        })

    return final_chunks
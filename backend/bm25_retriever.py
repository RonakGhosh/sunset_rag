from rank_bm25 import BM25Okapi


bm25 = None
documents = []


def build_bm25(chunks):

    global bm25
    global documents

    documents = chunks

    tokenized_chunks = [
        chunk.lower().split()
        for chunk in chunks
    ]

    bm25 = BM25Okapi(tokenized_chunks)


def bm25_search(query, top_k=5):

    global bm25
    global documents

    tokenized_query = query.lower().split()

    scores = bm25.get_scores(tokenized_query)

    ranked_indices = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )[:top_k]

    results = []

    for idx in ranked_indices:

        results.append({
            "text": documents[idx],
            "score": scores[idx]
        })

    return results
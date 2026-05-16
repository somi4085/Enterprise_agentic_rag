from backend.retrieval.dense import dense_search
from backend.retrieval.sparse import sparse_search

def hybrid_search(query):

    dense_results = dense_search(query)

    sparse_results = sparse_search(query)

    combined = []

    for result in dense_results:

        combined.append({
            "text": result.payload["text"],
            "score": result.score
        })

    for result, score in sparse_results:

        combined.append({
            "text": result.page_content,
            "score": score
        })

    return combined
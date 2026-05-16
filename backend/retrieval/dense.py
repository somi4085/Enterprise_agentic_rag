from backend.core.vector_db import client
from backend.core.embeddings import embedding_model

COLLECTION_NAME = "enterprise_rag"

def dense_search(query, limit=10):

    query_vector = embedding_model.encode(query).tolist()

    results = client.search(
        collection_name=COLLECTION_NAME,
        query_vector=query_vector,
        limit=limit
    )

    return results
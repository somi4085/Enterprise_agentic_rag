from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams
)

client = QdrantClient(
    host="localhost",
    port=6333
)

COLLECTION_NAME = "enterprise_rag"

collections = client.get_collections().collections

existing = [
    collection.name
    for collection in collections
]

if COLLECTION_NAME not in existing:

    client.create_collection(

        collection_name=COLLECTION_NAME,

        vectors_config=VectorParams(
            size=768,
            distance=Distance.COSINE
        )
    )
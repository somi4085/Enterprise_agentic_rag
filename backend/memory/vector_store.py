from qdrant_client.models import PointStruct
import uuid

from core.vector_db import client
from ingestions.pipeline import process_pdf

COLLECTION_NAME = "enterprise_rag"

def store_embeddings(file_path):

    chunks, embeddings = process_pdf(file_path)

    points = []

    for chunk, embedding in zip(chunks, embeddings):

        point = PointStruct(
            id=str(uuid.uuid4()),
            vector=embedding.tolist(),
            payload={
                "text": chunk.page_content
            }
        )

        points.append(point)

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )
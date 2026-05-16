from backend.ingestions.parser import load_pdf
from backend.ingestions.chunker import chunk_documents

from backend.retrieval.sparse import initialize_bm25
from backend.core.embeddings import embedding_model


def process_pdf(file_path):

    documents = load_pdf(file_path)

    chunks = chunk_documents(documents)

    initialize_bm25(chunks)

    texts = [
        chunk.page_content
        for chunk in chunks
    ]

    embeddings = embedding_model.encode(texts)

    return chunks, embeddings
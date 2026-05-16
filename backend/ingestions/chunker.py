from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings


embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-base-en"
)


text_splitter = SemanticChunker(
    embeddings
)


def chunk_documents(documents):

    chunks = text_splitter.split_documents(
        documents
    )

    return chunks
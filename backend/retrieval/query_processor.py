from backend.retrieval.hybrid import hybrid_search
from backend.retrieval.reranker import rerank

from backend.generation.generator import (
    generate_response,
    stream_response
)


def retrieve(query):

    hybrid_results = hybrid_search(query)

    reranked_results = rerank(
        query,
        hybrid_results
    )

    return reranked_results


def ask(query, session_id):

    retrieved_docs = retrieve(query)

    response = generate_response(

        query=query,

        retrieved_docs=retrieved_docs,

        web_results=[],

        session_id=session_id
    )

    return {

        "answer": response,

        "documents": retrieved_docs
    }


def ask_stream(query, session_id):

    retrieved_docs = retrieve(query)

    return stream_response(

        query=query,

        retrieved_docs=retrieved_docs,

        session_id=session_id
    )
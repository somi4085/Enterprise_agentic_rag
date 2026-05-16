from rank_bm25 import BM25Okapi

documents = []
tokenized_docs = []

bm25 = None


def initialize_bm25(chunks):

    global documents
    global tokenized_docs
    global bm25

    documents = chunks

    tokenized_docs = [
        chunk.page_content.split()
        for chunk in chunks
    ]

    bm25 = BM25Okapi(tokenized_docs)


def sparse_search(query, k=10):

    tokenized_query = query.split()

    scores = bm25.get_scores(tokenized_query)

    ranked = sorted(
        zip(documents, scores),
        key=lambda x: x[1],
        reverse=True
    )

    return ranked[:k]
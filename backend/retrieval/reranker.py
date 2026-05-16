from FlagEmbedding import FlagReranker

reranker = FlagReranker(
    'BAAI/bge-reranker-large',
    use_fp16=True
)
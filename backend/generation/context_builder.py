
def build_context(
    retrieved_docs,
    web_results=None
):

    context = ""


    # RAG Docs
    for idx, (doc, score) in enumerate(retrieved_docs):

        context += f"""
Document {idx+1}:
{doc["text"]}

"""


    # Web Results
    if web_results:

        for idx, result in enumerate(web_results):

            context += f"""
Web Result {idx+1}:

Title:
{result.get("title")}

Content:
{result.get("content")}

URL:
{result.get("url")}

"""
    return context
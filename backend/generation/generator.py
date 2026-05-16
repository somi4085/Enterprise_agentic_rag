from openai import OpenAI

from backend.generation.context_builder import (
    build_context
)

from backend.generation.prompt import (
    SYSTEM_PROMPT
)

from memory.chat_history import (
    save_message,
    get_chat_history
)

client = OpenAI()


def generate_response(
    query,
    retrieved_docs,
    web_results,
    session_id
):

    context = build_context(
        retrieved_docs,
        web_results
    )

    history = get_chat_history(session_id)

    messages = [

        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    messages.extend(history)

    messages.append({

        "role": "user",

        "content": f"""
Context:
{context}

Question:
{query}
"""
    })

    response = client.chat.completions.create(

        model="gpt-4.1-mini",

        messages=messages,

        temperature=0
    )

    answer = response.choices[0].message.content

    save_message(
        session_id,
        "user",
        query
    )

    save_message(
        session_id,
        "assistant",
        answer
    )

    return answer
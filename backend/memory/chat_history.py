from memory.redis_client import redis_client
import json


def save_message(session_id, role, content):

    message = {
        "role": role,
        "content": content
    }

    redis_client.rpush(
        session_id,
        json.dumps(message)
    )


def get_chat_history(session_id):

    messages = redis_client.lrange(
        session_id,
        0,
        -1
    )

    return [
        json.loads(msg)
        for msg in messages
    ]
import streamlit as st
import requests
import websocket
import threading
import json


API_URL = "http://127.0.0.1:8000"

WS_URL = "ws://127.0.0.1:8000/ws"


# -----------------------------
# PAGE CONFIG
# -----------------------------

st.set_page_config(

    page_title="Enterprise RAG",

    page_icon="🤖",

    layout="wide"
)


# -----------------------------
# SESSION STATE
# -----------------------------

if "messages" not in st.session_state:

    st.session_state.messages = []


if "streaming_response" not in st.session_state:

    st.session_state.streaming_response = ""


# -----------------------------
# SIDEBAR
# -----------------------------

with st.sidebar:

    st.title("📄 Upload Documents")

    uploaded_file = st.file_uploader(

        "Upload PDF",

        type=["pdf"]
    )

    if uploaded_file:

        files = {

            "file": (
                uploaded_file.name,
                uploaded_file,
                "application/pdf"
            )
        }

        response = requests.post(

            f"{API_URL}/upload",

            files=files
        )

        if response.status_code == 200:

            st.success("PDF Uploaded Successfully")

        else:

            st.error("Upload Failed")


# -----------------------------
# TITLE
# -----------------------------

st.title("🤖 Enterprise RAG Assistant")


# -----------------------------
# DISPLAY CHAT
# -----------------------------

for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        st.markdown(msg["content"])


# -----------------------------
# WEBSOCKET STREAMING
# -----------------------------

def on_message(ws, message):

    st.session_state.streaming_response += message


def start_websocket(query):

    st.session_state.streaming_response = ""

    ws = websocket.WebSocketApp(

        WS_URL,

        on_message=on_message
    )

    def run():

        ws.run_forever()

    thread = threading.Thread(target=run)

    thread.start()

    import time

    time.sleep(1)

    ws.send(query)

    time.sleep(5)

    ws.close()


# -----------------------------
# USER INPUT
# -----------------------------

prompt = st.chat_input(

    "Ask anything..."
)


if prompt:

    # Save user message
    st.session_state.messages.append({

        "role": "user",

        "content": prompt
    })

    with st.chat_message("user"):

        st.markdown(prompt)


    # Assistant response container
    with st.chat_message("assistant"):

        response_placeholder = st.empty()

        start_websocket(prompt)

        response_placeholder.markdown(

            st.session_state.streaming_response
        )


    # Save assistant response
    st.session_state.messages.append({

        "role": "assistant",

        "content": st.session_state.streaming_response
    })
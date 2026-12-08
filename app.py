
import os
import requests
import streamlit as st

st.set_page_config(
    page_title="VMAX AI",
    page_icon="🤖",
    layout="wide"
)

st.title("⚡ VMAX AI")
st.caption("Your personal AI assistant")

api_url = os.getenv("VMAX_API_URL", "").rstrip("/")
api_token = os.getenv("VMAX_API_TOKEN", "")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display conversation history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
prompt = st.chat_input("Message VMAX AI...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        if not api_url or not api_token:
            response = "VMAX AI is not connected yet. Please configure its server settings."
        else:
            try:
                result = requests.post(
                    f"{api_url}/chat",
                    headers={
                        "X-VMAX-Token": api_token
                    },
                    json={
                        "messages": st.session_state.messages
                    },
                    timeout=240
                )

                result.raise_for_status()
                response = result.json()["reply"]

            except requests.RequestException:
                response = "I couldn't reach the VMAX AI brain. Please try again."

        st.write(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

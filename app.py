
import streamlit as st

st.set_page_config(
    page_title="VMAX AI",
    page_icon="🤖",
    layout="wide"
)

st.title("⚡ VMAX AI")
st.caption("Your personal AI assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Message VMAX AI...")

if prompt:
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        response = (
            "Welcome to VMAX AI! Your AI brain "
            "will be connected in our next development step."
        )
        st.write(response)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

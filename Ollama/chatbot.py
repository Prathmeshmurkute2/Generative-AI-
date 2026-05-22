import streamlit as st
import ollama

st.set_page_config(
    page_title="AI DSA Mentor",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI DSA Mentor")

with st.sidebar:
    st.header("Settings")

    model = st.selectbox(
        "Choose Model",
        [
            "phi3",
            "llama3",
            "deepseek-r1"
        ]
    )

    if st.button("Clear Chat"):
        st.session_state.messages = [
            {
                "role":"system",
                "content":"""
                     You are an expert DSA and programming mentor.
                Always answer from computer science perspective.
                Explain concepts simply with examples.
                """
            }
        ]
        st.rerun()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": """
            You are an expert DSA and programming mentor.
            Always answer from computer science perspective.
            Explain concepts simply with examples.
            """
        }
    ]

#Display previous chat
for message in st.session_state.messages:

    if message["role"] != "system":

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# User input
prompt = st.chat_input("Ask DSA or programming question")
if prompt:

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    #display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # AI response container
    with st.chat_message("assistant"):

        message_placeholder = st.empty()

        full_response = ""

        stream = ollama.chat(
            model=model,
            messages=st.session_state.messages,
            stream=True
        )

        for chunk in stream:
            content = chunk["message"]["content"]
            full_response += content

            message_placeholder.markdown(full_response)

    # Store AI response
    st.session_state.messages.append({
        "role": "assistant",
        "content": full_response
    })
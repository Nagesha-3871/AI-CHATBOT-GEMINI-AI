from dotenv import load_dotenv
load_dotenv()

from google import genai
import streamlit as st

client = genai.Client()

st.title("AI Chatbot")
st.caption("Powered by Gemini")

# Store conversation ID (server remembers the chat)
if "chat_id" not in st.session_state:
    st.session_state.chat_id = None

# Store messages for display
if "msgs" not in st.session_state:
    st.session_state.msgs = []

# Show old messages
for m in st.session_state.msgs:
    with st.chat_message(m["role"]):
        st.markdown(m["text"])

# New message input
q = st.chat_input("Ask me...")

if q:
    st.chat_message("user").markdown(q)
    st.session_state.msgs.append({"role": "user", "text": q})

    with st.chat_message("assistant"):
        kwargs = {"model": "gemini-3.5-flash-lite", "input": q, "stream": True}

        if st.session_state.chat_id:
            kwargs["previous_interaction_id"] = st.session_state.chat_id

        stream = client.interactions.create(**kwargs)

        answer = ""
        for event in stream:
            if event.event_type == "step.delta" and event.delta.type == "text":
                answer += event.delta.text
                st.write(answer)

        if hasattr(stream, "final_interaction_id"):
            st.session_state.chat_id = stream.final_interaction_id

    st.session_state.msgs.append({"role": "assistant", "text": answer})   
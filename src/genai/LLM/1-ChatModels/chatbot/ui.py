import streamlit as st
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

# Load GROQ_API_KEY from .env
load_dotenv()

# Initialize Groq's free-tier flagship model
@st.cache_resource
def get_llm():
    return init_chat_model(
        "groq:openai/gpt-oss-120b",
        temperature=0.7,
        max_retries=2,
    )


llm = get_llm()

st.set_page_config(
    page_title="Cinephile AI",
    page_icon="🎬",
    layout="centered",
)

st.title("🎬 Cinephile AI")
st.caption("Your personal movie enthusiast. Ask me anything about cinema.")

# Keep the conversation history separate for each Streamlit session.
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="You are a cinephile ai agent. Give answers as this behaviour")
    ]

# Display previous conversation (skip the system message).
for message in st.session_state.messages[1:]:
    role = "user" if isinstance(message, HumanMessage) else "assistant"
    with st.chat_message(role):
        st.markdown(message.content)

# Chat input
if prompt := st.chat_input("Ask something about movies..."):

    if prompt.strip().lower() == "exit":
        st.info("Chat ended.")
        st.stop()

    st.session_state.messages.append(HumanMessage(content=prompt))

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = llm.invoke(st.session_state.messages)
            st.markdown(response.content)

    st.session_state.messages.append(AIMessage(content=response.content))

# Optional control to start a fresh conversation.
if st.button("Clear chat"):
    st.session_state.messages = [
        SystemMessage(content="You are a cinephile ai agent. Give answers as this behaviour")
    ]
    st.rerun()

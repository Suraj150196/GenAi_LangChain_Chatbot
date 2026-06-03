import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

# Load Environment Variables
load_dotenv()

# Page Config
st.set_page_config(
    page_title="AI Personality Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    padding-top: 1rem;
}

.stChatMessage {
    border-radius: 15px;
}

.title {
    text-align:center;
    font-size:40px;
    font-weight:bold;
    color:#4CAF50;
}

.subtitle {
    text-align:center;
    color:gray;
    margin-bottom:20px;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("🎭 AI Modes")

    selected_mode = st.radio(
        "Choose Personality",
        [
            "😂 Funny AI",
            "😡 Angry AI",
            "😢 Sad AI"
        ]
    )

    st.divider()

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Mode Prompt Mapping
if selected_mode == "😂 Funny AI":
    system_prompt = (
        "You are a Funny AI Agent. "
        "Respond in a humorous, witty and funny way."
    )
    bot_title = "😂 Funny AI Assistant"

elif selected_mode == "😡 Angry AI":
    system_prompt = (
        "You are an Angry AI Agent. "
        "Respond like an irritated and angry person."
    )
    bot_title = "😡 Angry AI Assistant"

else:
    system_prompt = (
        "You are a Sad AI Agent. "
        "Respond in a sad and emotional tone."
    )
    bot_title = "😢 Sad AI Assistant"

# Main Header
st.markdown(
    f"<div class='title'>{bot_title}</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Powered by Suraj</div>",
    unsafe_allow_html=True
)

# Initialize Model
model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.9,
    max_tokens=500
)

# Initialize Session State
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content=system_prompt)
    ]

# Reset Chat When Mode Changes
if "current_mode" not in st.session_state:
    st.session_state.current_mode = selected_mode

if st.session_state.current_mode != selected_mode:
    st.session_state.current_mode = selected_mode
    st.session_state.messages = [
        SystemMessage(content=system_prompt)
    ]

# Display Chat History
for message in st.session_state.messages:
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.markdown(message.content)

    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(message.content)

# Chat Input
user_input = st.chat_input("Type your message here...")

if user_input:

    # Display User Message
    with st.chat_message("user"):
        st.markdown(user_input)

    st.session_state.messages.append(
        HumanMessage(content=user_input)
    )

    # Generate Response
    with st.spinner("Thinking..."):
        response = model.invoke(
            st.session_state.messages
        )

    # Store Response
    st.session_state.messages.append(
        AIMessage(content=response.content)
    )

    # Display Response
    with st.chat_message("assistant"):
        st.markdown(response.content)
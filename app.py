
import streamlit as st
from chatbot import FAQChatbot

# Page configuration
st.set_page_config(
    page_title="FAQ Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Initialize chatbot
@st.cache_resource
def load_chatbot():
    return FAQChatbot()

bot = load_chatbot()

# Page heading
st.title("🤖 FAQ Chatbot")
st.caption("Your Python Programming Assistant")

st.markdown(
    "Ask me anything about Python programming!"
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
user_question = st.chat_input("Ask a Python question...")

if user_question:
    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_question
    })

    with st.chat_message("user"):
        st.write(user_question)

    # Get chatbot response
    result = bot.get_response(user_question)

    answer = result["answer"]

    # Display chatbot response
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.write(answer)

        if result["matched_question"]:
            st.caption(
                f"Matched FAQ: {result['matched_question']}"
            )
            st.caption(
                f"Similarity score: {result['confidence']:.2f}"
            )

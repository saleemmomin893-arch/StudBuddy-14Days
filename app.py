
import streamlit as st
from studybuddy.chat import get_response
from studybuddy.chains import generate_response

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy AI")
st.subheader("Your Personal AI Learning Assistant")
st.write("Learn smarter with AI-powered explanations, chat, and flashcards.")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.title("🎯 Study Tools")

    topic = st.text_area(
        "Enter your study topic",
        placeholder="Example: Machine Learning"
    )

    explain_button = st.button("📖 Explain", use_container_width=True)
    flashcard_button = st.button("🗂️ Flashcards", use_container_width=True)

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.caption("StudyBuddy v0.1")


if explain_button:
    if topic.strip():
        with st.spinner("Generating explanation..."):
            try:
                result = generate_response(
                    f"Explain {topic} in simple beginner-friendly language with examples."
                )
                st.subheader("📖 Topic Explanation")
                st.markdown(result)
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter a study topic.")


if flashcard_button:
    if topic.strip():
        with st.spinner("Generating flashcards..."):
            try:
                result = generate_response(
                    f"Create 5 study flashcards about {topic}. "
                    "Format each as Question: followed by Answer:. "
                    "Use simple beginner-friendly language."
                )
                st.subheader("🗂️ Your Flashcards")
                st.markdown(result)
            except Exception as e:
                st.error(f"Flashcard Error: {e}")
    else:
        st.warning("Please enter a study topic.")


st.divider()
st.header("💬 Chat with StudyBuddy")
st.write("Ask questions and learn through conversation.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Ask anything about your studies...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("StudyBuddy is thinking..."):
            try:
                response = get_response(st.session_state.messages)

                st.markdown(response)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as e:
                st.error(f"Chat Error: {e}")
                st.session_state.messages.pop()

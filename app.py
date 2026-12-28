
import streamlit as st

from studybuddy.chat import get_response
from studybuddy.chains import study_chain, make_flashcards

st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyBuddy AI")
st.caption("Your personal AI-powered learning assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("🎯 Study Tools")

    topic = st.text_area(
        "Enter your study topic",
        placeholder="Example: Artificial Intelligence"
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
        with st.spinner("Preparing your explanation..."):
            try:
                result = study_chain.invoke({
                    "topic": topic,
                    "level": "Beginner"
                })

                st.subheader("📖 Topic Explanation")
                st.markdown(result["explanation"])

            except Exception as e:
                st.error(f"Explanation error: {e}")
    else:
        st.warning("Please enter a topic first.")


if flashcard_button:
    if topic.strip():
        with st.spinner("Generating flashcards..."):
            try:
                result = make_flashcards(topic)

                st.subheader("🗂️ Your Flashcards")

                for index, card in enumerate(result.flashcards, 1):
                    with st.expander(f"Flashcard {index}"):
                        st.markdown(f"**Question:** {card.question}")
                        st.markdown(f"**Answer:** {card.answer}")

            except Exception as e:
                st.error(f"Flashcard error: {e}")
    else:
        st.warning("Please enter a topic first.")


st.divider()
st.subheader("💬 Chat with StudyBuddy")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Ask StudyBuddy anything...")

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
                st.error(f"Chat error: {e}")
                st.session_state.messages.pop()
